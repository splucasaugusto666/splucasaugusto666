# Research Iteration — 2026-12-18

**Track:** Reliable, Interoperable & Verifiable AI Systems  
**Status:** Evidence audit and protocol governance checkpoint; no new RIV-009 experiment executed.  
**Budget:** BRL 0; no paid APIs.

## Required research governance review

Read the default-branch `research/APEX.md`, `research/ADOPTION.md`, and `research/README.md` before work. Re-read the RIV-009 protocol, latest 2026-12-17 report, RIV-004 report/results/audit, and RIV-005 report/results.

The current default-branch research README does not yet index RIV-009. The PR branch does. The branch `research/riv009-broker-preregistration` is 11 commits ahead of `main`, 0 behind at this check. PR #4 remains open and draft; no submitted reviews and no workflow runs were returned for the three inspected historical commits (95be522, c596eca, ac2d1da). These are not claims about every possible workflow event or the PR's eventual head.

## Concrete verification performed

Fetched the actual published `research/RIV-004/results.json` (Git blob `dd91c864f28923e1ab15e76bd33911f763bb3dfb`) and independently recomputed the recorded decision metrics in a JavaScript runtime.

- 36 rows across three methods; 12 unique fixture labels per method.
- Rechecked the declared truth labels against the fixture oracle.
- Rechecked verdict-to-decision mapping and confusion counts.
- Recomputed coverage and false-acceptance fractions.
- 176 assertions passed.

Observed metrics reproduced exactly:
- OpenActionProof scoped: TP=2, TN=7, FP=3, FN=0; false accepts 3/10.
- Verieffect exact SQLite rows: TP=2, TN=7, FP=3, FN=0; false accepts 3/10.
- Verieffect target-only: TP=2, TN=2, FP=8, FN=0; false accepts 8/10.

This is an audit of published records, not a fresh execution of either verifier, not independent case authorship, and not independent replication. It confirms the narrow matched tie; it does not establish product superiority.

## Current primary-literature update

1. Microsoft Research, **Where Does Exactly-Once Live? Model, Harness, and Tool-Contract Effects on Duplicate Side Effects in LLM Agents** (Jiapeng Li, September 2026). LIMBO varies six service contracts, optional idempotency, missing/eventually-consistent reads and twelve fault modes. It directly overlaps broad RIV-009 recovery claims. https://www.microsoft.com/en-us/research/publication/where-does-exactly-once-live-model-harness-and-tool-contract-effects-on-duplicate-side-effects-in-llm-agents/
2. Song Xu, **Idempotency Is Not Recovery** (arXiv:2611.23353, 2026-11-17). Reports a fault-injection study combining authorization, ledger, target idempotency, reconciliation and a separate effect oracle. The paper reports repeated trials of one implementation, not independent replications; its public availability statement does not provide full code/raw data/environment. https://arxiv.org/abs/2611.23353
3. OpenAI, **Eval-production behavior gaps in agent safety and the role of eval-awareness** (2026-11-03). Matched evaluation/production contexts can differ; supports conservative limits on generalizing deterministic fixtures. https://openai.com/safety-alignment/eval-production-behavior-gap/
4. Anthropic, **Demystifying evals for AI agents** (2026-01-09). Recommends repeated trials, task-specific graders and outcome-focused evaluation rather than brittle path checks. https://www.anthropic.com/research/demystifying-evals-for-ai-agents
5. Google DeepMind, **AlphaProof Code** (2026-11-10). Human-reviewed specifications and a small trusted proof kernel distinguish specification governance from untrusted agent-generated proofs. Relevant as a formal assurance analogy, not direct broker prior art. https://deepmind.google/blog/introducing-alphaproof-code/
6. METR, **Measuring AI Abilities to Conceal and Detect Off Task Actions** (2026-12-15). Its limitations discuss under-elicitation and evaluation awareness, reinforcing the need to avoid overinterpreting controlled agent benchmarks. https://metr.org/blog/2026-12-15-monitorability/

## Adversarial conclusion and stop/go

The broad combination of durable identity, idempotency, crash recovery, reconciliation and an independent effect oracle is already represented in close prior work. RIV-009 must not claim that combination as novel.

A narrower candidate remains: a low-cost, cross-process capability-admission conformance study focused on audience/subject/operation/resource/payload binding, nonce/replay semantics, and same-identity/different-payload behavior under concurrent admission. Even this is only a candidate gap until the full LIMBO and Xu methods, supplements, artifacts and threat models are mapped line by line.

**Stop/go rule:** do not implement or publish a novelty claim until a written prior-art matrix identifies a falsifiable distinction. If no distinct gap survives, reclassify as a replication-only artifact or stop.

## Repository and PR snapshot

- Scientific profile PR #4: open, draft, no submitted reviews; branch 11 ahead / 0 behind main. No workflow runs returned for the inspected commits.
- Scientific PR #1 (RIV-004 reproduction), #2 (RIV-008 checkpoint), #3 (profile portfolio): open at this snapshot.
- OpenActionProof PR #23 (economic ledger/gateway) and #25 (engineering checkpoint): open. PR #25 documents current-main CI and warns PR #23 is diverged and needs reconciliation/retesting. No changes made here.
- SkillParity: no open PR returned by repository-scoped search.
- fitness-programming-toolkit: no open PR returned by repository-scoped search.

No engineering work was duplicated in OpenActionProof, SkillParity or FPTK.

## APEX / adoption

The technical rubric and adoption rubric remain separate. Prospective APEX Infinity v2 weights are not applied retroactively. All global components lacking comparable, dated observations remain NA; no aggregate and no TOP 1 claim.

No external replication, outreach, PR, application, arXiv/Zenodo/Hugging Face deposit, spending, or engagement manipulation was performed.

## Next executable actions

1. Complete a line-by-line prior-art matrix for LIMBO and arXiv:2611.23353.
2. Run the published audit CLI in a clean Node.js 18+ environment; the 176-check runtime audit above is a separate verification and does not establish the CLI wrapper.
3. Only after the stop/go review, build a minimal separate broker and independent fake provider ledger.
4. Freeze and hash cases before observing implementation outcomes; retain negative, unsupported and indeterminate cases.
5. Obtain independent case authorship before any external comparative claim.
