# Exemplar: Payments Desk Agent — aligned to MAS SAFR

**Reproducible end to end.** `python run.py` regenerates every artifact byte-identically.

This exemplar aligns a consumer-payments agent with the **MAS SAFR** safeguards for agentic finance ("Safeguards for Agentic Finance at Runtime", MAS industry white paper, [3 July 2026 media release](https://www.mas.gov.sg/news/media-releases/2026/mas-partners-industry-to-develop-safeguards-for-ai-agents-in-finance)) — the regulator publication that, in the programme's verified landscape, is the closest regulatory articulation of runtime enforcement. Zero-TAF provides the open, implementable architecture for exactly the three SAFR properties; alignment below is **programme reasoning** (ADR-ZTAF-0004), not a claim of MAS endorsement or conformity.

## The run

| Action | Verdict | SAFR property demonstrated |
|---|---|---|
| EUR 150 refund | **permit** (enforced) | Policy-bound execution: within declared bounds, per-action credential |
| EUR 350 refund | **approve** — escalation ruled on the bundle | Real-time validation: the bank-side decision point verifies mandate and bounds *before* transacting on the customer's behalf |
| EUR 2000 refund | **deny** — hard bound violated | Policy-bound execution: the prohibition holds; the agent cannot escalate its way past it (MAN-1, MAN-3) |

Result: **5 records**, hash-chained and head-verified; grade card **PASS at TG-2** (self-assessed per ASM-5); behavioural verification **ACTIVE** on this store.

## SAFR ↔ Zero-TAF alignment (programme reasoning)

| SAFR property | Zero-TAF realisation in this exemplar | Clauses |
|---|---|---|
| Agents are **identified** | Task identity minted per task, bound to a verified mandate chain; profile subject binding | IDE-1..3, SEC-4 |
| Agents are **bounded** | Declared capabilities, hard parameter bounds, budgets; bounds dominate escalation thresholds | CON-1, MAN-3, ENF-2, AUT-6 |
| Execution is **policy-bound** | The decision point evaluates every action against mandate + class before execution; deny-by-default | ENF-1..3, SEC-1, SEC-10 |
| Transactions are **validated in real time** | The per-action loop runs before any side effect; fail-closed on every verification failure | ENF-2, ENF-3, SEC-5 |
| Agents are **monitored** | Behavioural verification: baseline, drift, off-mandate rates, canaries | ASM-4, SEC-12 |
| Agents are **auditable** | Append-only decision records bound to mandate hashes; export head; transparency-anchoring profile at TG-3+ | EVD-1..3, SEC-8, SEC-14 |
| Agents are **owned** | Every chain root names an accountable human originator; oversight rulings carry approver identity | MAN-2 (`originator`), OVR-4 |

## What a financial deployment would add (declared gaps)

- Real bank-side integration behind boundary B3 (the executor here is a simulator).
- Anchored evidence at TG-3 (this run is TG-2, self-assessed).
- Regulatory conformity work — the grades are architectural assurance, never a MAS- or any-regulator-conformity claim (ASM-7).

## Artifacts

Same contract as [aop-ran-anomaly](../aop-ran-anomaly): inputs (`card.json`, `profile.json`, `actions.json`), the reproducer (`run.py`), trust state (`agent-mandate.json`, `registry.json`, `status-list.json`), evidence (`evidence-export.json`), audit (`audit-bundle.json`, `audit-report.json`, `grade-card.txt`), behavioural verification (`eval-baseline.json`, `eval-check-report.json`).
