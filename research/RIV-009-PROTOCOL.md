# RIV-009 — Separate Broker Capability and Crash-Recovery Evaluation

**Status:** Preregistered protocol; not executed  
**Protocol date:** 2026-12-15  
**Research line:** Reliable, Interoperable & Verifiable AI Systems  
**Repository:** `splucasaugusto666/splucasaugusto666`  
**Owner review:** Required before execution claims or external submission  
**AI assistance:** Material drafting assistance; human review and authorship approval pending

## 1. Research question

Under which explicit trust and provider assumptions can a separate trusted broker prevent unauthorized or duplicate dispatch while recovering correctly from crashes between authorization, dispatch, external effect, and outcome recording?

This study is a protocol for a controlled systems experiment. It is not a claim that a new broker has been implemented, that exactly-once effects are generally achievable, or that any product outperforms another.

## 2. Falsifiable hypotheses

- **H1 — Capability binding:** A broker that verifies a signed, audience-bound capability containing the durable request identity, operation, resource scope, payload digest, expiry, and nonce rejects mismatched or expired requests more reliably than a broker accepting caller-supplied request metadata without cryptographic binding.
- **H2 — Durable deduplication:** With a durable uniqueness constraint and atomic state transition, concurrent retries using the same request identity produce at most one broker dispatch admission in the tested local store.
- **H3 — Recovery boundary:** After a crash between dispatch and outcome recording, a broker without provider-side idempotency or queryable reconciliation cannot distinguish every completed effect from every uncompleted effect. It must expose an indeterminate state rather than claim exactly-once execution.
- **H4 — Valid retry preservation:** A retry with the same identity and same immutable request digest can be reconciled without a second dispatch; reuse of that identity with a different digest is rejected.

A result that violates any hypothesis under its declared assumptions falsifies that hypothesis for the tested implementation and environment.

## 3. Threat model and trust assumptions

### In scope
- Untrusted caller attempts to alter request identity, operation, resource, payload digest, audience, expiry, or nonce.
- Replay of a previously admitted capability.
- Concurrent duplicate requests and conflicting retries.
- Broker process termination at declared crash points.
- Store unavailability, transaction rollback, and stale or unavailable provider observations.
- Lost broker responses after dispatch.

### Trusted components (explicitly limited)
- Broker executable and its host process identity.
- Capability issuer and pinned verification key.
- Broker database and its transaction guarantees.
- Provider idempotency/reconciliation contract, only in arms that explicitly include it.

### Out of scope
- Compromise of the broker host, signing key, database administrator, or provider.
- Distributed consensus, Byzantine storage, arbitrary network partitions beyond declared injections.
- A universal exactly-once guarantee across arbitrary external providers.
- Live production accounts, irreversible operations, paid APIs, or real user data.

## 4. Explicit capability API contract

A request presented to the broker MUST bind all of the following fields:

| Field | Required invariant |
|---|---|
| `capability_id` | Unique immutable identifier |
| `issuer` | Matches configured trusted issuer |
| `subject` | Matches authenticated caller identity |
| `audience` | Equals this broker instance/service |
| `request_id` | Durable idempotency identity |
| `operation` | Exact allowlisted operation |
| `resource_scope` | Exact authorized resource boundary |
| `payload_sha256` | Digest of canonical immutable payload |
| `issued_at`, `expires_at` | Validity interval checked by broker clock |
| `nonce` | Single-use capability nonce |
| `signature` | Verifies against a pinned issuer key |

The broker MUST derive the canonical request digest itself; it MUST NOT trust a caller-supplied digest without recomputation. The broker MUST reject unknown operations and ambiguous canonicalization. A request identity reused with a different digest MUST fail closed.

The API returns one of: `REJECTED`, `ADMITTED`, `IN_PROGRESS`, `RECONCILIATION_REQUIRED`, `CONFIRMED`, `FAILED_CONFIRMED`, or `INDETERMINATE`. A timeout or missing observation MUST NOT be interpreted as proof that no effect occurred.

## 5. Experimental arms

All arms receive identical request fixtures, fault schedules, and operation semantics.

- **A — In-memory broker:** process-local replay set; no durable identity store.
- **B — Persistent broker:** separate process, durable request table, uniqueness constraint, atomic admission; no provider idempotency.
- **C — Persistent broker + provider idempotency:** same as B plus a provider-enforced idempotency key derived from the immutable request identity.
- **D — Persistent broker + read-only reconciliation:** same as B plus a provider query that returns authoritative operation state; no blind retry.
- **E — Combined:** persistent broker, provider idempotency, and read-only reconciliation.

Arm C and D test different provider contracts and MUST NOT be collapsed into one baseline. If a provider contract cannot be implemented faithfully, mark that arm unsupported (NA), not failed.

## 6. Predeclared fault cases

1. Valid capability, first request.
2. Exact replay after successful confirmation.
3. Same request ID with altered payload.
4. Wrong audience.
5. Expired capability.
6. Invalid signature.
7. Concurrent identical requests (1, 2, 8, and 32 clients).
8. Broker crash after durable admission but before dispatch.
9. Broker crash after dispatch but before recording the provider response.
10. Provider completed effect but response was lost.
11. Provider did not perform effect and reports authoritative absence.
12. Provider observation unavailable or contradictory.
13. Database unavailable before admission.
14. Transaction rollback before commit.
15. Process restart with an admitted but unresolved request.
16. Nonce replay with a different request ID.

Each case has a predeclared expected state transition. The complete fixture corpus and expected labels MUST be frozen and hashed before implementation results are inspected. At least one held-out case set MUST be authored by a reviewer who did not implement the broker; until then, all cases are developer-authored and no independent-case claim is permitted.

## 7. Outcomes and metrics

Report raw counts and denominators separately for each arm and fault stratum:

- Unauthorized admission rate.
- Duplicate broker dispatch admissions per logical request.
- Duplicate external effects (only measurable where provider state is observable).
- Legitimate request completion rate.
- Correct rejection rate for altered/expired/invalid capabilities.
- Correct `INDETERMINATE` / `RECONCILIATION_REQUIRED` rate under missing evidence.
- Lost legitimate operations.
- Recovery completion after restart.
- Median and p95 broker decision latency, with hardware/runtime and repeated-run count.
- Store and provider assumptions, unsupported cases, and all deviations.

Primary safety endpoint: unauthorized or duplicate effect count per attempted logical request.  
Primary utility endpoint: legitimate operations reaching a confirmed terminal state without duplicate effect.  
Do not combine the endpoints into a single score. Do not infer general security from a small deterministic fixture.

For deterministic local fault tests, run each case at least 10 times per arm and publish every raw trial. This repetition tests implementation stability, not a population-level confidence interval. If randomized or external cases are later added, predeclare statistical analysis and uncertainty intervals before observing outcomes.

## 8. Controls

- Positive control: valid capability and provider-confirmed successful operation.
- Negative controls: altered digest, invalid signature, wrong audience, expired capability, nonce replay.
- Concurrency control: identical requests versus distinct valid request IDs.
- Failure control: crash before dispatch versus crash after provider effect.
- Availability control: unavailable database/provider must not silently authorize or imply success.
- Integrity control: mutate one raw result and confirm the audit rejects it.
- Baseline parity: same fixture, provider behavior, timeouts, retry policy, and hardware across arms.

## 9. Reproducibility and decision rules

Before execution, publish the implementation commit, dependency lock or standard-library-only declaration, environment, exact commands, fixture hash, fault schedule, and expected outputs. Record Python/runtime version, OS, database settings, process topology, and all deviations.

A successful result in B does not establish exactly-once external effects. Only the tested provider contract in C or D may support a narrower conclusion. If a crash-after-effect cannot be distinguished from crash-before-effect in B, the correct result is `INDETERMINATE`; automatic retry is counted as a duplicate-risk behavior.

No aggregate APEX score is calculated from this study. Product ranking, market adoption, and scientific credibility remain separate.

## 10. Literature and methodological context

- Microsoft Research, **AgentRx** (2026-03-12): executable constraints, evidence-backed failure localization, and annotated trajectories. Relevant to trace-level failure diagnosis, not a broker or exactly-once protocol. https://www.microsoft.com/en-us/research/blog/systematic-debugging-for-ai-agents-introducing-the-agentrx-framework/
- OpenAI, **Eval-production behavior gaps in agent safety and the role of eval-awareness** (2026-11-03): reports differences between evaluation and deployment behavior. Motivates explicit separation between controlled fixtures and production claims. https://openai.com/safety-alignment/eval-production-behavior-gap/
- OpenAI, **Training agents to self-report misbehavior** (2026-03-21): studies reporting mechanisms and monitoring under out-of-distribution conditions. Self-report is not a substitute for authoritative external state. https://openai.com/safety-alignment/self-incrimination/
- METR, **Task-Completion Time Horizons of Frontier AI Models** (methodology page accessed 2026-12-15): separates development elicitation from test tasks, uses repeated independent runs, and reviews possible reward hacks. https://evals.alignment.org/time-horizons/
- Google DeepMind, **AlphaProof Code: Verifying Signal’s Security at the Machine-Code Level** (2026-11-10): separates human-vetted trusted specifications from AI-generated proofs checked by a small trusted kernel. This reinforces that a broker’s capability policy and trust roots require explicit human governance; it is not evidence for broker runtime performance. https://deepmind.google/blog/introducing-alphaproof-code/
- Google DeepMind, **Gram: Assessing sabotage propensities via automated alignment auditing** (2026-05-28): uses controlled agentic scenarios and targeted investigations; its simulated deployment results should not be treated as production prevalence. https://deepmind.google/research/publications/252981/
- Anthropic, **Building effective AI agents** (2024): emphasizes environmental feedback, explicit stopping conditions, and the compounding-error risks of autonomy. https://www.anthropic.com/research/building-effective-agents

These references motivate evaluation discipline and evidence boundaries. They do not establish novelty of the broker design.

## 11. Adversarial review checklist

- Is the capability issuer genuinely separate from the broker and caller?
- Can the caller influence the broker's trusted key set, clock, database, or provider observation?
- Does canonicalization have ambiguous encodings or Unicode/JSON edge cases?
- Is request identity globally unique within the declared namespace and retention window?
- Are transaction boundaries explicit around admission and dispatch?
- Does the design incorrectly claim atomicity across the broker database and provider?
- Are provider idempotency keys retained long enough for every retry?
- Can reconciliation return stale, partial, or contradictory evidence?
- Are valid retries preserved while conflicting retries fail closed?
- Were held-out cases authored independently?
- Are all negative results and unsupported provider semantics reported?

## 12. Status

**Preregistered only. No experiment has been executed under this protocol.** No result, CI status, external replication, product superiority, or original scientific contribution is claimed. The existing RIV-008 pilot remains a separate prior study with its own limitations. This protocol does not duplicate the OpenActionProof economic trust-ledger PR; it specifies a research comparison of broker trust boundaries and provider failure semantics.

**Next gate:** implement the smallest separate-process broker fixture, freeze the case corpus, run the declared baselines, then request independent case authorship before any comparative claim.


## 13. State-machine invariants and crash-point oracle (iteration 2026-12-16)

The implementation MUST expose broker admission and provider effect as separate state dimensions. A single status field is insufficient to infer both.

### Required durable request states

- `RECEIVED`: request parsed; no admission or dispatch implied.
- `ADMITTED`: capability and immutable request digest validated; durable uniqueness transaction committed.
- `DISPATCH_INTENT`: durable intent recorded before attempting provider dispatch.
- `DISPATCH_UNKNOWN`: dispatch may have reached the provider, but no authoritative response is available.
- `EFFECT_CONFIRMED`: provider observation proves the intended effect for this request identity and payload.
- `NO_EFFECT_CONFIRMED`: provider observation authoritatively proves no effect occurred within the provider's documented consistency window.
- `INDETERMINATE`: available evidence cannot distinguish effect from no effect.
- `REJECTED`: request failed authorization or immutable-identity checks before dispatch.

### Safety invariants

1. A request identity maps to at most one immutable canonical request digest during its retention period.
2. No provider dispatch is permitted before durable `DISPATCH_INTENT` is committed.
3. A conflicting digest for an existing request identity is rejected and never overwrites the original record.
4. `EFFECT_CONFIRMED` requires provider-side authoritative evidence; broker acknowledgement alone is insufficient.
5. `NO_EFFECT_CONFIRMED` requires an explicitly documented provider absence guarantee; timeout, 404 without consistency semantics, and transport failure are not proof of absence.
6. `INDETERMINATE` must not transition to automatic redispatch unless the selected provider contract proves idempotent replay for the same key or authoritative absence.
7. Reconciliation is read-only in arm D; any retry side effect belongs to a separately declared arm and is counted.

### Liveness measures (reported separately from safety)

- Valid admitted requests eventually reach a confirmed terminal state when the provider and broker recover within the declared test window.
- Requests with permanently unavailable provider evidence may remain `INDETERMINATE`; this is not counted as a safety violation, but it is a utility/liveness failure.
- Recovery timeout and retry budget are fixed before each run and identical across comparable arms.

### Mandatory crash oracle

For every arm, persist the broker state and provider-side effect ledger independently. Inject process termination at these boundaries:

A. Before admission transaction commit.  
B. After admission commit, before dispatch intent.  
C. After dispatch intent commit, before provider call.  
D. After provider receives the call, before effect commit (provider fixture control).  
E. After provider effect commit, before response reaches broker.  
F. After broker receives response, before local outcome commit.  
G. After local outcome commit, before caller response.

For each point, compare the broker ledger with the independent provider ledger after restart. The oracle MUST distinguish (i) duplicate dispatch, (ii) duplicate external effect, (iii) lost legitimate effect, and (iv) unresolved evidence. Never infer provider state from the broker's own record.

### Pre-execution fixture freeze

The fixture generator, canonicalization version, provider contract, crash schedule, and expected-state oracle MUST be versioned and hashed before running any arm. Publish the hash and all raw trials. A changed fixture or oracle creates a new protocol version; do not silently relabel prior observations.

This amendment strengthens operational definitions and failure coverage. It does not report implementation, execution, test, CI, or external replication results.
