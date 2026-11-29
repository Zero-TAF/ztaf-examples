# Exemplar: RAN Anomaly Agent — profiled against the AOP programme's exemplar domain

**Reproducible end to end.** `python run.py` regenerates every artifact byte-identically (fixed seeds, fixed timestamp, content-derived record ids).

This exemplar takes a 5G RAN fault-management agent — the same domain as the AOP programme's worked [5G RAN anomaly management exemplar](https://github.com/agentic-operating-procedure/aop-examples) — from an **Agentic Operations discovery card** to a **graded, evidenced decision point**. The AOP exemplar owns the *procedural* layer (the fault-management AOP: variants, decision points, the case record); this exemplar demonstrates the *trust* layer Zero-TAF adds on top, per the profile relationship recorded by [CR-038](https://github.com/agentic-operating-procedure/aop-governance/blob/main/change-requests/CR-038-recognise-zero-taf-trust-framework.md) and Zero-TAF ADR-ZTAF-0006. Nothing is copied from the AOP estate; the AOP artefacts are cited, and the trust layer is built from Zero-TAF's own clauses.

## The run

| Action | Verdict | Loop trace |
|---|---|---|
| `tune-parameter` power +1.0 dB (≤ 1.5 threshold) | **permit** (enforced) | verify → grade TG-2 sufficient → in bounds → single-use credential → execute-after-record |
| `restart-cell` 20-minute downtime (> 10-minute threshold) | **approve** — escalated, human ruled on the bundle | escalate with evidence bundle → oversight approval → broker → enforced execution |
| `shift-traffic` via `core-mobility-api` (undeclared tool) | **deny** — deny-by-default (SEC-10) | no decision class → deny |

Result: **5 records** (escalation case, human ruling, enforced execution, permit, deny), hash-chained and head-verified; grade card **PASS at TG-2** with the ASM-5 self-assessment note; behavioural verification honestly `INSUFFICIENT DATA` — a four-decision demo never claims ACTIVE (ASM-3 applied to our own tools).

## What the trust layer adds to the procedural layer

| Zero-TAF artifact in this run | AOP counterpart (cited, not copied) |
|---|---|
| Mandate chain `ZT-MND-RAN-ROOT → ZT-MND-ran-anomaly-agent-7` (bootstrap from card + profile) | The AOP's authority assignment per decision point (ADR-0006) — here carried by signed, attenuating mandates |
| Grade-sufficiency check per action (SEC-13) | The AOP conformance profile's authority-coverage check (CC-side), extended from document-time to run-time |
| Decision records bound to mandate hashes | The AOP case record, append-only and tamper-evident (SEC-8) — compatible chain semantics (see ztaf-evidence store doc §4) |
| Escalation with a complete evidence bundle, ruled on by a named oversight role | AOP escalation + evidence bundle (AOP-032/033, SEC-9) |
| Registry entry + signed status list | Publication/revocation lifecycle (AOP CR-017 lineage) |

## Artifacts

`card.json` · `profile.json` · `actions.json` — inputs · `run.py` — the reproducer ·
`agent-mandate.json` · `registry.json` · `status-list.json` — the trust state ·
`evidence-export.json` — the decision-record chain · `audit-bundle.json` · `audit-report.json` · `grade-card.txt` — the audit ·
`eval-baseline.json` · `eval-check-report.json` — behavioural verification.

## Programme-reasoning note

The mapping table above is **programme reasoning** (ADR-ZTAF-0004): the correspondences to AOP clauses are recorded claim-by-claim in [ztaf-bindings](https://github.com/Zero-TAF/ztaf-bindings), and the clause-level binding that AOP itself would adopt is a future AOP-side CR, not an edit made from this programme.
