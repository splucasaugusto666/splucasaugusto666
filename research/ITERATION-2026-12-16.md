# Research Iteration — 2026-12-16

**Track:** Reliable, Interoperable & Verifiable AI Systems  
**Status:** Protocol refinement and repository audit; no new empirical study executed.  
**Budget:** USD 0 / BRL 0.

## Repository state inspected

The profile README, `research/APEX.md`, `research/ADOPTION.md`, `research/README.md`, and `research/OPPORTUNITIES.md` were read from the default branch. The RIV-009 protocol and research index were also read from `research/riv009-broker-preregistration`.

Open research-profile PRs: #1 (RIV-004 reproduction), #2 (RIV-008 checkpoint), #3 (profile portfolio), and #4 (RIV-009 preregistration). PR #4 remains a draft. Open product PRs observed: OpenActionProof #23 and #25. No open PRs were returned for SkillParity or fitness-programming-toolkit. Search results are a point-in-time snapshot, not a complete repository history.

OpenActionProof PR #25 records current-main CI for the merged main revision as Python CI 3/3 and packaging 5/5; this is not CI for this research branch. Its own documentation change did not run tests. PR #23 is reported as 9 commits ahead and 5 behind current main and requires reconciliation/retesting before merge. No product code was changed in this iteration.

## Concrete scientific improvement

Updated `research/RIV-009-PROTOCOL.md` with a state-machine oracle:

- separated broker state from provider-side effect state;
- specified safety invariants and distinct liveness measures;
- defined seven crash injection boundaries;
- required an independent provider ledger for adjudication;
- clarified that timeout or missing observation is not proof of absence;
- prohibited automatic redispatch from an indeterminate state without a declared provider guarantee;
- required fixture, oracle, canonicalization, and crash-schedule hashes before execution.

The change was committed to `research/riv009-broker-preregistration`:

- Commit: `5aaaef7501c60aa83f29c172e17eb11a48a21c99`
- Protocol blob SHA after remote read-back: `e84b8032f558b84485a8e4a966423c098cf8cf73`
- File: https://github.com/splucasaugusto666/splucasaugusto666/blob/research/riv009-broker-preregistration/research/RIV-009-PROTOCOL.md

The remote read-back confirmed the amendment is present. No workflow run was returned for the new commit; CI is therefore **not verified**, not failed.

## Literature update and implications

1. OpenAI, Hsu & Arnesen, *Eval-production behavior gaps in agent safety and the role of eval-awareness* (2026-11-03): matched evaluation and production decisions still differ; supports strict separation between controlled fixture claims and deployment claims. https://openai.com/safety-alignment/eval-production-behavior-gap/
2. Microsoft Research, *AgentRx: Diagnosing AI Agent Failures from Execution Trajectories* (EMNLP 2026): 115 annotated failed trajectories and evidence-backed failure localization. It diagnoses trajectories; it does not establish provider-side exactly-once semantics. https://www.microsoft.com/en-us/research/publication/agentrx-diagnosing-ai-agent-failures-from-execution-trajectories/
3. Anthropic, *Demystifying evals for AI agents* (2026-01-09): distinguishes task, trial, grader, transcript, outcome and harness; reinforces multiple trials and outcome-based grading. https://www.anthropic.com/research/demystifying-evals-for-ai-agents
4. METR, *Task-Completion Time Horizons of Frontier AI Models* (page updated 2026-09-08): documents task construction, repeated measurements, human-time estimates and reliability limits. https://evals.alignment.org/time-horizons/
5. Anthropic, *Measurements for understanding the pace of AI development inside frontier labs* (2026): describes online and offline monitoring measures at scale. It is an operational disclosure, not an independent broker benchmark. https://www.anthropic.com/institute/measuring-pace-of-ai-development

These sources motivate stronger outcome observability and realistic evaluation. They do not establish novelty of RIV-009.

## Adversarial limitations

- The state machine is a protocol specification, not an implementation.
- The broker and provider ledgers must be independently observable; otherwise the central crash oracle is circular.
- Provider idempotency retention, key scope, consistency delay, and reconciliation authority must be documented per adapter.
- Seven crash boundaries improve coverage but do not exhaust power loss, storage corruption, clock skew, Byzantine provider behavior, or distributed consensus failures.
- Ten deterministic repetitions assess implementation stability only; they are not population-level statistical evidence.
- Independent held-out case authorship remains a hard gate.
- No external verifier comparison, first-use study, independent replication, or adoption metric was performed.

## Next executable actions

1. Implement a minimal separate-process broker fixture without touching the OpenActionProof economic-ledger PR.
2. Implement a provider simulator with an independently persisted effect ledger and declared idempotency/reconciliation contracts.
3. Freeze and hash fixtures, canonicalization rules, expected-state oracle, and crash schedule before running any arm.
4. Execute all arms and fault boundaries; publish every raw trial, including indeterminate and lost-operation cases.
5. Obtain independent case authorship before comparative claims.
6. Re-run Node.js audit wrappers and the published metric audit in a clean environment; do not call prior in-runtime audit validation an independent replication.

## Portfolio and adoption

Technical evidence, scientific credibility, and adoption remain separate. All global score components remain NA where current comparable metrics are unavailable. No aggregate score is calculated. No external submission, application, outreach, or spending was performed. No artificial engagement was used.

**Owner decisions required:** approve the capability issuer/trust-root assumptions, define provider adapter semantics, review AI-assisted authorship/disclosure, and authorize any future external submission separately.
