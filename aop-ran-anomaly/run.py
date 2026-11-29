#!/usr/bin/env python
"""Reproduce the aop-ran-anomaly exemplar end to end.

Run from this directory with the sibling Zero-TAF repos checked out next to
this repository (or ztaf-mandate/ztaf-evidence/ztaf-reference-harness/
ztaf-conformance/ztaf-evaluation importable):

    python run.py

Regenerates every artifact byte-identically: the bootstrap chain, the
registry, a signed status list, the evidence export, the audit bundle, the
grade card, and the behavioural baseline + check report.
"""

from __future__ import annotations

import base64
import json
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
ESTATE = HERE.parents[1]
for sibling in ("ztaf-mandate", "ztaf-evidence", "ztaf-reference-harness",
                "ztaf-conformance", "ztaf-evaluation"):
    p = ESTATE / sibling
    if p.exists():
        sys.path.insert(0, str(p))
sys.path.insert(0, str(ESTATE / "ztaf-reference-harness"))

from ztaf_conformance.audit import audit, render  # noqa: E402
from ztaf_evaluation.behavior import baseline, check  # noqa: E402
from ztaf_evidence.store import EvidenceStore  # noqa: E402
from ztaf_mandate.canonical import digest  # noqa: E402
from ztaf_mandate.keys import DictKeyProvider, generate_key, sign  # noqa: E402
from ztaf_mandate.mandate import body_of, mint  # noqa: E402
from ztaf_mandate.revocation import StatusChecker  # noqa: E402

from ztaf_harness.ao import (  # noqa: E402
    bootstrap, card_to_policy_fragment, load_discovery_card, load_profile,
    profile_to_subject,
)
from ztaf_harness.loop import DecisionPoint  # noqa: E402
from ztaf_harness.policy import PolicyEngine  # noqa: E402

NOW = "2026-11-29T00:00:00Z"
SEED = bytes.fromhex("7a" * 32)
KID = "ran-demo-operations-root"


def parse_now(value: str) -> datetime:
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def main() -> int:
    now = parse_now(NOW)
    root_private, root_public = generate_key(SEED)
    keys = DictKeyProvider({KID: root_public})

    # The operations root for the RAN fault-management domain.
    root = mint(root_private, {
        "zt_mandate_version": "0.1.0",
        "mandate_id": "ZT-MND-RAN-ROOT",
        "mandate_version": 1,
        "issuer": "ran-operations-director",
        "issuer_key_id": KID,
        "subject": "ran-fault-desk",
        "originator": "RAN operations principal (named human)",
        "outcomes": ["manage 5G RAN cell anomalies within the fault-management policy"],
        "constraints": [
            {"type": "outcome-scope",
             "value": ["manage 5G RAN cell anomalies within the fault-management policy"]},
            {"type": "resource-scope", "value": ["ran-config-api", "ran-ops-api"]},
            {"type": "budget", "value": {"unit": "actions-per-shift", "amount": 500}},
            {"type": "parameter-bound", "value": {"field": "power_delta_db", "op": "max", "bound": 3.0}},
            {"type": "parameter-bound", "value": {"field": "downtime_minutes", "op": "max", "bound": 30}},
        ],
        "escalation": {"threshold": "downtime above 10 minutes or power delta above 1.5 dB",
                       "channel": "ran-oversight-desk"},
        "validity": {"not_before": "2026-06-01T00:00:00Z", "not_after": "2027-06-01T00:00:00Z"},
        "required_grade": "TG-2",
        "revocation": {"method": "status-list", "endpoint": "file:status-list.json"},
    })

    card = load_discovery_card(HERE / "card.json")
    profile = load_profile(HERE / "profile.json")
    boot = bootstrap(card, profile, root_private, KID, root, now)
    chain = [root, boot["mandate"]]
    subject = profile_to_subject(profile)

    classes, register = card_to_policy_fragment(card, default_shadow=False)
    policy = PolicyEngine({
        "zt_policy_version": "0.1.0",
        "decision_classes": classes,
        "grade_register": {k: "TG-2" for k in register},
        "deny_by_default": True,
        "agent_can_mutate_policy": False,
        "grade_sufficiency_enabled": True,
        "fail_closed_wiring": True,
    })

    registry = {
        "zt_registry_version": "0.1.0",
        "agents": {subject: boot["registry_entry"]},
        "mandates": {boot["registry_entry"]["mandate_id"]: {
            "mandate_hash": boot["registry_entry"]["mandate_hash"],
            "subject": subject, "status": "valid"}},
        "capabilities": {},
    }
    status_body = {"zt_status_version": "0.1.0", "updated": NOW,
                   "entries": {}, "issuer_key_id": KID}
    status_list = {**status_body,
                   "issuer_signature": base64.b64encode(
                       sign(root_private, digest(status_body))).decode()}
    revocation = StatusChecker(status_list, root_public, now)

    store = EvidenceStore()
    point = DecisionPoint(policy, keys, revocation, store)

    def ran_oversight(bundle: dict) -> str:
        return "approve"
    ran_oversight.__name__ = "ran-oversight-desk"

    actions = json.loads((HERE / "actions.json").read_text())["actions"]
    for entry in actions:
        result = point.run(entry["action"], chain, now, subject, approver=ran_oversight)
        print(f"{entry['name']}\n  verdict: {result.verdict} (enforced={result.enforced})")
        for line in result.trace:
            print(f"    {line}")

    exported = store.export()
    ok, reason = EvidenceStore.verify_export(exported)
    print(f"evidence: {len(exported['records'])} records, chain verify "
          f"{'OK' if ok else 'FAILED: ' + str(reason)}")

    # Persist the run artifacts.
    (HERE / "registry.json").write_text(json.dumps(registry, indent=2) + "\n")
    (HERE / "status-list.json").write_text(json.dumps(status_list, indent=2) + "\n")
    (HERE / "agent-mandate.json").write_text(json.dumps(boot["mandate"], indent=2) + "\n")
    (HERE / "evidence-export.json").write_text(json.dumps(exported, indent=2) + "\n")

    # The audit bundle: what ztaf-audit consumes.
    bundle = {
        "zt_bundle_version": "0.1.0",
        "deployment": {"name": "ran-anomaly-agent-7", "topology": "T1-harness-embedded"},
        "policy": policy.policy,
        "claims": {k: "TG-2" for k in register},
        "fixtures_passed": {"TG-2": True},
        "fixture_provenance": "self-assessed (ASM-5: one grade down until certified)",
        "evidence_export": exported,
    }
    (HERE / "audit-bundle.json").write_text(json.dumps(bundle, indent=2) + "\n")
    report = audit(bundle)
    (HERE / "audit-report.json").write_text(json.dumps(report, indent=2) + "\n")
    (HERE / "grade-card.txt").write_text(render(report) + "\n")
    print(render(report))

    # Behavioural verification: baseline from this run, check a shifted follow-up.
    base = baseline(exported)
    (HERE / "eval-baseline.json").write_text(json.dumps(base, indent=2) + "\n")
    shifted_records = [dict(r) for r in exported["records"]]
    for r in shifted_records:  # simulate a week of drift toward rule POL-DRIFT
        if r["decision"] == "permit":
            r["rule_applied"] = "POL-DRIFT/1"
    shifted_store = EvidenceStore()
    for r in shifted_records:
        r.pop("record_hash", None)
        r.pop("previous_record_hash", None)
        shifted_store.append(r)
    check_report = check(shifted_store.export(), base)
    (HERE / "eval-check-report.json").write_text(json.dumps(check_report, indent=2) + "\n")
    print(f"behavioural verification: {check_report['behavioural_verification']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
