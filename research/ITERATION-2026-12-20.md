# Research Iteration — 2026-12-20

**Track:** Reliable, Interoperable & Verifiable AI Systems  
**Status:** Current artifact audit, prior-art expansion, repository/PR review. No new experiment executed.  
**Budget:** BRL 0; no paid APIs.

## Required context read

Read the default-branch profile README and the current default-branch `research/APEX.md`, `research/ADOPTION.md`, and `research/README.md`. Continued from the latest branch checkpoint dated 2026-12-19 and read the RIV-009 protocol and prior-art matrix. The profile correctly distinguishes research maturity across OpenActionProof, SkillParity, and FPTK. The technical APEX rubric and adoption scorecard remain separate; APEX Infinity v2 weights remain prospective and are not retroactive.

## Reproducible record-integrity audit

Fetched the canonical JSON result files directly from the repository default branch and ran a deterministic JavaScript audit in the available tool runtime. This is an in-memory audit of published records, not a Node CLI run, not a rerun of the experiment harness, and not independent replication.

| Study | Rows | Checks covered |
|---|---:|---|
| RIV-001 | 16 | Row count, unique finite states, binary state fields |
| RIV-002 | 12 | Unique cases, truth reconstruction from initial state and journal, verifier/verdict consistency |
| RIV-003 | 1,364 | Total histories, 341 rows per regime, unique event histories, truth reconstruction |
| RIV-004 | 36 | Actual-implementation mode, 12 matched unique cases per method, same case set, valid actor-status/decision domains, recomputed confusion counts against stored metrics |
| **Total** | **1,428** | **1,526 deterministic assertions passed** |

RIV-004 recomputed counts:

| Method | TP | TN | FP | FN | Abstentions |
|---|---:|---:|---:|---:|---:|
| OpenActionProof scoped | 2 | 7 | 3 | 0 | 0 |
| Verieffect exact | 2 | 7 | 3 | 0 | 0 |
| Verieffect target-only | 2 | 2 | 8 | 0 | 0 |

The actor-status values across the 36 RIV-004 records were RETURNED=31, RAISED=3, and NOT_INVOKED=2. These categories were preserved, not incorrectly treated as all returned. The matched results remain a tie between OpenActionProof scoped and Verieffect exact at 3/10 false accepts. The target-only configuration has 8/10. This is a record audit; the 1,428 rows are not independent samples and the 1,526 checks are not experimental trials.

## New primary-literature implications

1. METR, **Open-Source Agent Evaluation Platform / Hawk** (2026-12-17): https://metr.org/blog/2026-12-17-hawk/. Hawk isolates evaluation/task processes from a gateway, records model calls outside task code, and treats task-reported telemetry as less trusted. This is high-overlap prior art for generic separate gateways and telemetry provenance. It does not, from the public description reviewed here, establish equivalent issuer-separated capability admission or provider-side effect reconciliation.
2. Jicheng Wang et al., **ContractBench: Can LLM Agents Preserve Observation Contracts?** (NeurIPS 2026, May 2026): https://www.microsoft.com/en-us/research/publication/contractbench-can-llm-agents-preserve-observation-contracts/. It studies temporal validity and byte-integrity of observation artifacts, strengthening prior art around tool-contract preservation.
3. Yuxuan Sun et al., **Agent-as-a-Verifier: From Scores to Evidence for General Verification** (NeurIPS 2026 Workshop, November 2026): https://www.microsoft.com/en-us/research/publication/agent-as-a-verifier-from-scores-to-evidence-for-general-verification/. Its claim-obligation-certificate approach is relevant to evidence-backed verification, although it is not directly a provider-side effect broker.
4. Google DeepMind, **Introducing AlphaProof Code** (2026-11-10): https://deepmind.google/blog/introducing-alphaproof-code/. This is a methodological reference for formal proof and human-guided verification, not a direct RIV-009 baseline.

These works further narrow the plausible novelty of RIV-009. A generic gateway, telemetry separation, observation integrity, or evidence certificate is not a defensible novel claim by itself.

## Repository and PR state observed on 2026-12-20

- Scientific Authority PR #4: open, draft, mergeable; branch `research/riv009-broker-preregistration`; head `25cff615503885f55c0657523b7c1083f5f37b40`; 19 commits, 8 changed files, 644 additions, 0 deletions. No submitted reviews. GitHub Actions returned zero workflow runs and no commit statuses for this exact head. CI is **not verified**.
- OpenActionProof PR #23: open, non-draft, mergeable; head `17853f0c039ea58d715ea5ea1daa6c252db800da`; 9 commits, 6 changed files. Its PR body says the revised head requires fresh CI. The workflow endpoint returned runs 45623422518/45623422628 for a prior head; these must not be represented as CI for the current head. No submitted reviews.
- OpenActionProof PR #25: closed and merged; documentation-only checkpoint. Its merge does not validate the current PR #23 head.
- SkillParity: no open PR found. Issue #1 is an owner-authored early-adopter feedback request, not an external contribution or PR.
- Fitness Programming Toolkit: no open PR found in the repository search.
- OpenActionProof also has owner-authored issues #1–#3 open; these are project backlog items, not incoming contributions.

No changes were made to OpenActionProof, SkillParity, or FPTK. No duplicate engineering work was started.

## Scientific decision

The RIV-009 broad recovery/idempotency/independent-oracle scope is already strongly represented by LIMBO, *Idempotency Is Not Recovery*, *Safe Continuation*, and METR Hawk. ContractBench and Agent-as-a-Verifier further overlap with observation integrity and evidence-certificate framing.

Do not implement the broker or claim novelty yet. The only remaining candidate for screening is issuer-separated capability admission with broker-recomputed payload binding, explicit audience, and durable replay identity. This is still **unresolved** and may be covered by capability-security literature or full methods not yet compared. If no distinct gap survives, classify RIV-009 as replication/conformance rather than original research.

## Limitations and next actions

- This audit checks consistency of published records only; it does not validate every experimental assumption or rerun pinned external implementations.
- No clean Node 18+ CLI execution occurred in this iteration.
- No RIV-009 implementation or experimental result exists.
- No independent case authorship or replication has occurred.
- No external submissions, applications, PRs, outreach, spending, or engagement manipulation occurred.

Next: complete claim-to-evidence mapping for capability-security literature and the closest papers; locate canonical RIV-008 report/artifacts or continue marking them unavailable; run the published CLI in a clean Node 18+ environment; only then reconsider implementation. Keep all adoption metrics without verified denominators as NA and do not calculate an aggregate score.
