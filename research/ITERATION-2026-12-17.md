# Research Iteration — 2026-12-17

**Track:** Reliable, Interoperable & Verifiable AI Systems  
**Status:** Prior-art audit and preregistration correction; no new empirical experiment executed.  
**Budget:** BRL 0; no paid APIs.

## Required repository review

Read the profile README, `research/APEX.md`, `research/ADOPTION.md`, and `research/README.md` from the default branch before this iteration. The current profile describes OpenActionProof as a research preview, SkillParity as a released file-parity CLI (not semantic equivalence), and FPTK as alpha structural validation (not clinical advice).

Current open PR snapshot:
- Scientific profile: #4 RIV-009 preregistration (draft), #2 RIV-008 checkpoint (draft), #3 profile portfolio (draft), #1 RIV-004 reproduction (open).
- OpenActionProof: #23 economic trust ledger/gateway and #25 engineering checkpoint. PR #25 records current-main CI as Python 3/3 and packaging 5/5; this is not CI for the scientific branch. PR #23 is reported 9 commits ahead and 5 behind current main and requires reconciliation/retesting.
- SkillParity: no open PR returned by repository-scoped open-PR search.
- fitness-programming-toolkit: no open PR returned by repository-scoped open-PR search.

The research branch index already lists RIV-009 as preregistered and not executed. The default-branch README read at the start of this iteration did not include the RIV-009 entry; this is a branch divergence to reconcile before any merge. The PR search is a point-in-time snapshot, not proof of complete repository history.

## Material prior-art finding

A targeted search found two studies that substantially overlap the broad RIV-009 question:

1. Jiapeng Li, **Where Does Exactly-Once Live? Model, Harness, and Tool-Contract Effects on Duplicate Side Effects in LLM Agents** (September 2026). The Microsoft Research publication page describes LIMBO: six services, optional idempotency keys, eventually consistent/missing reads, twelve fault modes, and a committed-effect ledger. https://www.microsoft.com/en-us/research/publication/where-does-exactly-once-live-model-harness-and-tool-contract-effects-on-duplicate-side-effects-in-llm-agents/
2. Song Xu, **Idempotency Is Not Recovery: A Fault-Injection Study of Language-Model Agent Tool Actions** (arXiv:2611.23353, 2026-11-17). The paper covers authorization, durable action ledger, target-side idempotency, reconciliation, evidence sealing, separate target-side oracle, ten fault classes, four configurations and three ablations. It reports 7,513 trials per platform but states the two platforms are consistent runs of one implementation, not independent replications. Its availability statement says code, aggregate tables, full raw records and environment are not publicly deposited. https://arxiv.org/abs/2611.23353

This materially weakens any broad novelty claim for RIV-009. The current protocol's general combination of durable identity, idempotency, recovery and independent effect oracle is prior art, not a new contribution. The protocol has therefore been amended to narrow RIV-009 to an independent low-cost replication/extension of cross-process capability-bound admission, immutable request/payload binding, conflicting identity reuse, and provider-contract assumptions. These are candidate gaps, not proven novelties. A stop/go gate now requires a full methods comparison before implementation. If the candidate extension is already covered, reclassify as replication or stop.

## Concrete repository improvement

Updated `research/RIV-009-PROTOCOL.md` on branch `research/riv009-broker-preregistration` with:
- explicit comparison to LIMBO and arXiv:2611.23353;
- a candid novelty assessment and no-go condition;
- narrowed research questions on capability binding and cross-process request identity;
- limits on comparison because external code/data are not available;
- a fair contract-conformance matrix and stop/go criteria.

The update was committed through the GitHub contents API. Commit SHA: `95be52259d395776c2b11b8caad8a17da8dd9b78`. Remote read-back confirmed the protocol content; resulting blob SHA: `6975d175502ac670a92cb5080269c12cc73273e8`. The subsequent iteration report was committed as `c596ec74262331bffe1fb34d702d9705ef19b5e1` and read back (blob SHA `6c660994b0a6265b4830dd64d4eb28d45ffb2a2c`). No pull-request workflow run was returned for the report commit, so CI remains unverified, not failed. No product repository code was changed.

## Adversarial assessment

- Originality: broad recovery/idempotency premise already covered by directly overlapping 2026 studies; candidate narrow extension unproven.
- Replicability: exact replication of Xu or LIMBO is currently unavailable from public artifacts identified in this search; no claims of reproduction are made.
- Controls: independent target-side oracle, frozen fixtures, same-ID/different-payload negative control, concurrency and provider-contract strata remain necessary.
- Comparison fairness: no score comparison with LIMBO/Xu is valid without same fixtures, contracts, faults, and outcome definitions.
- Empirical status: no new code execution, test run, benchmark, or independent case authorship occurred.

## Next actions

1. Read the full LIMBO paper and Xu methods/supplement; map each RIV-009 mechanism to prior-art sections.
2. Ask owner to defend the narrow capability-binding/provider-contract contribution or authorize a replication-only framing.
3. Only then implement a minimal separate broker process and independent provider ledger.
4. Freeze and hash a fresh case corpus before any results; seek independent case authorship only with explicit authorization.
5. Run tests locally and verify the exact commit's CI; publish all negative, indeterminate and unsupported outcomes.
6. Reconcile the RIV-009 branch README with default main before merge; do not touch SkillParity/FPTK or duplicate OpenActionProof PR #23.

## APEX and adoption

Technical, scientific, and adoption dimensions remain separate. All APEX global scores remain NA where comparable current evidence is absent. No aggregate or TOP 1 claim is justified. No external outreach, PR, application, arXiv/Zenodo/Hugging Face submission, paid service, or spending was performed.

**Owner decision:** approve the narrowed research question only if the full prior-art comparison supports a distinct extension; otherwise choose replication-only or stop. Also review AI-assisted authorship/disclosure before any external dissemination.


## Prior published study checkpoints re-read

- RIV-004 confirms a matched decision tie between the pinned OpenActionProof scoped verifier and Verieffect exact SQLite-row configuration: both recorded TP=2, TN=7, FP=3, FN=0, with 3/10 invalid histories accepted. This is a narrow fixture comparison, not a general product ranking.
- RIV-005 reports the complete-plan transaction broker accepted 0/10 invalid fixtures versus 3/10 for the post-hoc reference, with two bypass controls. The report explicitly states the intervention is not a fair product comparison and did not test process isolation, concurrency, crash recovery, privilege separation, or independent fixtures.
- The RIV-008 report path expected by the prior checkpoint was not found at `research/RIV-008/REPORT.md` (HTTP 404). The open PR #2 is therefore the accessible checkpoint, not a verified published report at that path.

These readings reinforce the pivot: RIV-009 must not repeat RIV-004/005's SQLite-only claims, nor the broad fault-injection/recovery study now present in Xu (2026). Its only defensible candidate extension is a distinct capability-bound, separate-process trust boundary and provider-contract conformance evaluation; even that remains subject to full prior-art review.
