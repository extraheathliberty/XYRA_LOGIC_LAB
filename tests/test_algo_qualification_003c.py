"""Synthetic offline 003C engineering tests. No live AGCOM or real issuers."""
import hashlib
import json
import sqlite3
import tempfile
import unittest
from datetime import datetime, timezone, timedelta
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch
from xyra_logic.formal_core import Var, Not, Imp, And, Or
from xyra_logic.proof_certificate import encode_formula
from xyra_logic.estate_assurance import SCHEMA, assess_estate_request
from xyra_logic.evidence_envelope import sign_evidence
from xyra_logic.replay_guard import sign_request
from xyra_logic.verified_adapter import bound_request_digest
from xyra_logic.durable_replay import DurableReplayGuard
from xyra_logic.durable_audit import DurableAudit
from xyra_logic.issuer_trust import IssuerPolicy, IssuerTrustRegistry
from xyra_logic.policy_attestation import attest_policy, AttestedIssuerTrustRegistry
from xyra_logic.algo_qualification import canonical, qualify, replay, parse_request, QualificationRejected, CONSUMER

NOW = datetime(2026,12,12,8,tzinfo=timezone.utc)
STAMP = "2026-12-12T08:00:00Z"
KEYS = {"test-caller": b"c"*32, "test-evidence": b"e"*32}
ATTESTORS = {"fixture-a": b"a"*32, "fixture-b": b"b"*32}
P,Q = Var("P"),Var("Q")
class Test003C(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.guard=DurableReplayGuard(str(Path(self.tmp.name)/"replay.sqlite"))
        self.audit=DurableAudit(str(Path(self.tmp.name)/"audit.sqlite"))
        self.registry=self.make_registry()
    def make_registry(self, revoked=False):
        policies=[IssuerPolicy(issuer, frozenset({CONSUMER}), NOW-timedelta(days=1),
                   NOW+timedelta(days=1), revoked=revoked, authority_reference="SYNTHETIC-FIXTURE-NOT-HC")
                   for issuer in KEYS]
        attest={p.issuer:[attest_policy(p,a,k) for a,k in ATTESTORS.items()] for p in policies}
        return AttestedIssuerTrustRegistry(policies,attest,ATTESTORS)
    def fixture(self,premises=(P,),conclusion=P,nonce="fixture-1"):
        ids=["e"+str(i) for i in range(len(premises))]
        src=[("synthetic evidence "+i).encode() for i in ids]
        env=[sign_evidence(i,"test-evidence",p,hashlib.sha256(s).hexdigest(),STAMP,KEYS["test-evidence"])
             for i,p,s in zip(ids,premises,src)]
        raw=canonical({"schema":SCHEMA,"consumer":CONSUMER,"premises":[encode_formula(p) for p in premises],
                       "proposition":encode_formula(conclusion),"evidence_ids":ids})
        a=assess_estate_request(CONSUMER,premises,conclusion,ids)
        signed=sign_request("test-caller",nonce,STAMP,bound_request_digest(a.request_digest,env),KEYS["test-caller"])
        return dict(raw=raw,envelopes=env,sources=src,signed=signed,correlation=nonce,
                    keyring=KEYS,guard=self.guard,registry=self.registry,audit=self.audit,now=NOW)
    def run_fixture(self,**kwargs):
        f=self.fixture()
        f.update(kwargs)
        return qualify(**f)
    def reject(self,**kwargs):
        with self.assertRaises(QualificationRejected):
            self.run_fixture(**kwargs)
        self.assertEqual(self.audit.checkpoint()["count"],0)
    def test_registration_advisory_only(self):
        r=json.loads(self.run_fixture())
        self.assertEqual(r["status"],"ADVISORY_ONLY")
        self.assertFalse(r["action_authorized"])
        self.assertFalse(r["assurance"]["action_authorized"])
        self.assertFalse(r["assurance"]["authenticated"])
        self.assertIn("premise_truth_not_verified",r["assurance"]["limitations"])
    def test_exact_retention_roundtrip(self):
        f=self.fixture()
        actual=qualify(**f)
        with sqlite3.connect(self.audit.path) as db:
            record=json.loads(db.execute("SELECT subject FROM audit").fetchone()[0])
        self.assertEqual(record["result"].encode(),actual)
        self.assertEqual(record["result_sha256"],hashlib.sha256(actual).hexdigest())
        self.assertEqual(record["request"].encode(),f["raw"])
        self.assertEqual(record["correlation"],f["correlation"])
        self.assertEqual(record["evidence"][0]["source_digest"],hashlib.sha256(f["sources"][0]).hexdigest())
        self.assertTrue(DurableAudit(self.audit.path).verify_checkpoint(self.audit.checkpoint()))
    def test_replay_restart(self):
        self.run_fixture()
        with self.assertRaises(QualificationRejected):
            self.run_fixture(guard=DurableReplayGuard(self.guard.path))
        self.assertEqual(self.audit.checkpoint()["count"],1)
    def test_wrong_correlation(self): self.reject(correlation="other")
    def test_wrong_key(self): self.reject(keyring={"test-caller":b"x"*32,"test-evidence":KEYS["test-evidence"]})
    def test_revoked(self): self.reject(registry=self.make_registry(revoked=True))
    def test_unattested_registry(self): self.reject(registry=IssuerTrustRegistry())
    def test_expired_request(self): self.reject(now=NOW+timedelta(hours=1))
    def test_source_tamper(self): self.reject(sources=[b"changed"])
    def test_missing_source(self): self.reject(sources=[])
    def test_missing_audit(self): self.reject(audit=None)
    def test_audit_failure(self):
        with patch.object(self.audit,"append",side_effect=OSError("synthetic failure")):
            self.reject()
        with self.assertRaises(QualificationRejected): self.run_fixture()
    def test_duplicate_json(self):
        self.reject(raw=b'{"schema":"a","schema":"b"}')
    def test_unauthorized_field(self):
        obj=json.loads(self.fixture()["raw"]); obj["action_authorized"]=True
        self.reject(raw=canonical(obj))
    def test_wrong_consumer(self):
        obj=json.loads(self.fixture()["raw"]); obj["consumer"]="LOGIC"
        self.reject(raw=canonical(obj))
    def test_noncanonical(self): self.reject(raw=self.fixture()["raw"]+b" ")
    def test_malformed_formula(self):
        obj=json.loads(self.fixture()["raw"]); obj["proposition"]=["unknown","P"]
        self.reject(raw=canonical(obj))
    def test_budget(self):
        obj=json.loads(self.fixture()["raw"]); obj["proposition"]=["var","Q"]
        obj["premises"]=[["var",str(i)] for i in range(9)]
        obj["evidence_ids"]=[str(i) for i in range(9)]
        self.reject(raw=canonical(obj))
    def test_digest_tamper(self):
        obj=json.loads(self.fixture()["raw"]); obj["proposition"]=["var","Q"]
        self.reject(raw=canonical(obj))
    def test_signature_tamper(self):
        self.reject(signed=replace(self.fixture()["signed"],signature="0"*64))
    def test_replay_disagreement(self):
        with patch("xyra_logic.algo_qualification.replay",return_value="REFUTED"): self.reject()
    def test_audit_tamper(self):
        self.run_fixture()
        with sqlite3.connect(self.audit.path) as db:
            db.execute("UPDATE audit SET subject='changed'")
        with self.assertRaises(ValueError): self.audit.checkpoint()
        with self.assertRaises(QualificationRejected):
            qualify(**self.fixture(nonce="second"))
    def test_algo_micro_information(self):
        for i,(premises,c,expected) in enumerate([
            ((P,),P,"SUPPORTED"),((Not(P),),P,"REFUTED"),
            ((),P,"UNDETERMINED"),((P,Not(P)),Q,"BLOCKED_CONTRADICTION")]):
            with self.subTest(i=i):
                r=json.loads(qualify(**self.fixture(premises,c,"micro-"+str(i))))
                self.assertEqual(r["assurance"]["verdict"],expected)
    def test_algo_atomic_decomposition(self):
        r=json.loads(qualify(**self.fixture((And(P,Q),),P)))
        self.assertEqual(r["assurance"]["verdict"],"SUPPORTED")
    def test_algo_unsupported_converse(self):
        r=json.loads(qualify(**self.fixture((Imp(P,Q),Q),P)))
        self.assertEqual(r["assurance"]["verdict"],"UNDETERMINED")
    def test_algo_distinct_object_atoms(self):
        r=json.loads(qualify(**self.fixture((Var("entity_A.owner_known"),),Var("entity_B.owner_known"))))
        self.assertEqual(r["assurance"]["verdict"],"UNDETERMINED")
    def test_algo_premature_termination(self):
        r=json.loads(qualify(**self.fixture((P,),And(P,Q))))
        self.assertEqual(r["assurance"]["disposition"],"REQUEST_EVIDENCE")
    def test_50_deterministic_replays(self):
        cases=[((P,),P),((Not(P),),P),((),P),((P,Not(P)),Q),((Imp(P,Q),P),Q)]
        for i in range(50):
            premises,c=cases[i%len(cases)]
            r=json.loads(qualify(**self.fixture(premises,c,"replay-"+str(i))))
            self.assertEqual(r["assurance"]["verdict"],replay(premises,c))
        self.assertEqual(self.audit.checkpoint()["count"],50)
if __name__=="__main__":
    unittest.main()
