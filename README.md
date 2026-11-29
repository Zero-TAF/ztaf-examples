# ztaf-examples

The worked exemplars for the Zero-Trust Agent Framework: reproducible end-to-end runs from an **Agentic Operations discovery card** to a **graded, evidenced decision point**.

| Field | Value |
|---|---|
| Authority | Demonstrations — nothing here is normative; the clauses live in [ztaf-spec](https://github.com/Zero-TAF/ztaf-spec) |
| Tier | T6 (adoption/examples) |
| Wave | W6 |
| Version | 0.1.0 |
| Status | Active |
| Licence | MIT |

## What this repository owns

- [`aop-ran-anomaly/`](aop-ran-anomaly) — a 5G RAN fault-management agent in the domain of the AOP programme's worked exemplar, demonstrating the trust layer the AOP profile relationship (CR-038, Zero-TAF ADR-ZTAF-0006) adds above the procedural layer. Grade card: PASS at TG-2 (self-assessed).
- [`payments-safr/`](payments-safr) — a consumer-payments agent aligned to MAS SAFR's runtime-safeguard properties (identified, bounded, policy-bound execution, real-time validation, monitored, auditable, owned). Grade card: PASS at TG-2 (self-assessed); behavioural verification ACTIVE.

Each exemplar is **byte-reproducible**: fixed keys seeds, fixed timestamp, content-derived record ids — `python run.py` regenerates the mandate chain, registry, signed status list, evidence export, audit bundle, grade card, and behavioural reports identically. Committed artifacts are the outputs of exactly these runs.

## What this repository does not own

- The toolchain the exemplars run on — [ztaf-reference-harness](https://github.com/Zero-TAF/ztaf-reference-harness) (loop + Agentic Operations adapters), [ztaf-mandate](https://github.com/Zero-TAF/ztaf-mandate), [ztaf-evidence](https://github.com/Zero-TAF/ztaf-evidence), [ztaf-conformance](https://github.com/Zero-TAF/ztaf-conformance), [ztaf-evaluation](https://github.com/Zero-TAF/ztaf-evaluation).
- Normative claims — alignment tables (AOP clauses, MAS SAFR properties) are **programme reasoning** per ADR-ZTAF-0004; neither the AOP programme nor MAS endorses or is endorsed by these exemplars, and no conformity is claimed (ASM-7).
- CSP-facing scenarios — rebuilt from first principles when scoped (owner ruling, 2026-11-22); none exist here yet.

## Running

```bash
git clone https://github.com/Zero-TAF/ztaf-examples && cd ztaf-examples
git clone https://github.com/Zero-TAF/ztaf-mandate ../ztaf-mandate        # siblings beside this repo
git clone https://github.com/Zero-TAF/ztaf-evidence ../ztaf-evidence
git clone https://github.com/Zero-TAF/ztaf-reference-harness ../ztaf-reference-harness
git clone https://github.com/Zero-TAF/ztaf-conformance ../ztaf-conformance
git clone https://github.com/Zero-TAF/ztaf-evaluation ../ztaf-evaluation
pip install cryptography
cd aop-ran-anomaly && python run.py && cd ../payments-safr && python run.py
```
