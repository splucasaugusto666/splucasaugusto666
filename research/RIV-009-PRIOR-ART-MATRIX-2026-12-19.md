# RIV-009 Prior-Art Matrix — 2026-12-19

**Purpose:** adversarial novelty screening before implementation. This is a desk review of public primary manuscripts and publisher pages, not a systematic review, independent replication, or proof of exhaustive coverage.

## Claim-level overlap matrix

| Candidate claim in RIV-009 | Closest prior work | Overlap | What remains unverified |
|---|---|---|---|
| Durable identity + idempotency + crash recovery + reconciliation + independent effect oracle | Xu, *Idempotency Is Not Recovery* (arXiv:2611.23353); Microsoft Research LIMBO, *Where Does Exactly-Once Live?* | Very high; these works combine the same central mechanisms and study duplicate effects under faults | Exact methods/artifacts unavailable or not independently reproduced here; no claim of reproducing their systems |
| Safe continuation across runtime/tool-contract boundaries; distinguish hidden execution histories | Wang, *Safe Continuation in LLM Agents* (arXiv:2612.02524) | Very high; directly covers runtime continuity, durable state, effect-aware interfaces, postcondition verification and operational ambiguity | Whether the narrow issuer-separated capability admission case is absent from the full methods and supplements |
| Crash injection and agent-aware crash consistency | Zhang et al., *Promptly Crashed* (arXiv:2612.18011) | Medium/adjacent; focuses on filesystem persistence and agent workloads, not broker capability admission | Whether any broker-level capability subproblem appears in supplementary material |
| Evidence contracts and unsupported success reporting after tool failure | Zhu et al., *Failure-Transparent Agents* (arXiv:2609.35732v2) | High for reporting/evidence semantics; lower for actual provider-side effect verification | Whether its released materials contain an external-state oracle or only fixed failure observations and response annotation |
| Human understanding and disclosure of agent research decisions | OpenAI, *Staying in the loop* (2026-12-18) | Governance/methodology overlap, not a technical broker baseline | Transferability beyond OpenAI's internal research workflows |

## Primary sources and dates

1. Microsoft Research, Jiapeng Li, *Where Does Exactly-Once Live? Model, Harness, and Tool-Contract Effects on Duplicate Side Effects in LLM Agents* (September 2026): https://www.microsoft.com/en-us/research/publication/where-does-exactly-once-live-model-harness-and-tool-contract-effects-on-duplicate-side-effects-in-llm-agents/
2. Song Xu, *Idempotency Is Not Recovery: A Fault-Injection Study of Language-Model Agent Tool Actions* (arXiv:2611.23353, 2026-11-17): https://arxiv.org/abs/2611.23353
3. Zihao Wang, *Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries* (arXiv:2612.02524, 2026-12-01): https://arxiv.org/abs/2612.02524
4. Kangqi Zhang, Wentao Ni, Hejia Zhang, Jishen Zhao, Jinghan Sun, *Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents* (arXiv:2612.18011, 2026-12-11): https://arxiv.org/abs/2612.18011
5. Junru Zhu et al., *Failure-Transparent Agents: Benchmarking Post-Failure Reporting in Tool-Using Language Models* (arXiv:2609.35732v2, revised 2026-12-10): https://arxiv.org/abs/2609.35732
6. OpenAI, *Staying in the loop: Measuring human oversight of agent-mediated AI research* (2026-12-18): https://openai.com/index/human-oversight-of-ai-research/

## Provisional conclusion

The broad RIV-009 combination is not a defensible novelty claim. A narrowly scoped issuer-separated capability-admission conformance test may still be useful, but novelty is **unresolved** until full methods, appendices, code, and capability-security literature are compared line by line.

The next action is not broker implementation. It is a claim-to-evidence review that explicitly records exact sections, threat models, trust boundaries, request identity, payload binding, replay, concurrency, provider contracts, independent oracle, and case authorship. If no distinct falsifiable gap remains, stop novelty work and reclassify RIV-009 as replication/conformance.

## Adversarial limitations

- Search coverage is not exhaustive and does not establish that these are the only related works.
- arXiv manuscripts are preprints unless their venue status is independently established.
- Publisher pages and abstracts are not substitutes for full-method comparison.
- Reported results are author-reported; no external code was run in this iteration.
- No numerical comparison across these studies is valid because systems, fixtures, tasks, fault models, and outcome definitions differ.
- No external submission, author contact, or restricted artifact access was attempted.
