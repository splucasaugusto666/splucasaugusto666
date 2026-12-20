# RIV-009 Prior-Art Matrix — updated 2026-12-20

**Purpose:** adversarial novelty screening before implementation. This is a desk review of public primary manuscripts and publisher pages, not a systematic review, independent replication, or proof of exhaustive coverage.

## Claim-level overlap matrix

| Candidate claim in RIV-009 | Closest prior work | Overlap | What remains unverified |
|---|---|---|---|
| Durable identity + idempotency + crash recovery + reconciliation + independent effect oracle | Xu, *Idempotency Is Not Recovery* (arXiv:2611.23353); Microsoft Research LIMBO, *Where Does Exactly-Once Live?* | Very high; same central mechanisms and duplicate-effect fault evaluation | Exact methods/artifacts not independently reproduced here |
| Safe continuation across runtime/tool-contract boundaries; distinguish hidden execution histories | Wang, *Safe Continuation in LLM Agents* (arXiv:2612.02524) | Very high; runtime continuity, durable state, effect-aware interfaces, postcondition verification | Whether issuer-separated capability admission is absent from full methods and supplements |
| Crash injection and agent-aware crash consistency | Zhang et al., *Promptly Crashed* (arXiv:2612.18011) | Medium/adjacent; filesystem persistence and agent workloads | Whether broker-level capability admission appears in supplementary material |
| Evidence contracts and unsupported success reporting after tool failure | Zhu et al., *Failure-Transparent Agents* (arXiv:2609.35732v2) | High for reporting/evidence semantics; lower for provider-side effect verification | Whether released materials include an external-state oracle |
| Human understanding and disclosure of agent research decisions | OpenAI, *Staying in the loop* (2026-12-18) | Governance/methodology overlap, not a technical broker baseline | Transferability beyond the studied research workflows |
| Separate evaluation gateway, task-process isolation, and provenance of self-reported telemetry | METR, *Open-Source Agent Evaluation Platform / Hawk* (2026-12-17) | High for separate gateway and trust-boundary design; adjacent for broker request authorization and provider-side effects | Whether Hawk's gateway contract includes capability issuer separation, immutable payload binding, and durable per-operation replay semantics |
| Observation artifact validity and byte-integrity across tool-call trajectories | Wang et al., *ContractBench* (NeurIPS 2026, May 2026) | High for temporal validity and integrity of observed tool artifacts; adjacent to request authorization | Whether its benchmark tests cross-process issuer separation or provider-side effect reconciliation |
| Claim-obligation-certificate verification and evidence-backed judgments | Sun et al., *Agent-as-a-Verifier* (NeurIPS 2026 Workshop, November 2026) | High for auditable evidence certificates; distinct from an external side-effect broker | Whether its certificates bind an authenticated external observer and durable request identity |

## Primary sources and dates

1. Microsoft Research, Jiapeng Li, *Where Does Exactly-Once Live? Model, Harness, and Tool-Contract Effects on Duplicate Side Effects in LLM Agents* (September 2026): https://www.microsoft.com/en-us/research/publication/where-does-exactly-once-live-model-harness-and-tool-contract-effects-on-duplicate-side-effects-in-llm-agents/
2. Song Xu, *Idempotency Is Not Recovery: A Fault-Injection Study of Language-Model Agent Tool Actions* (arXiv:2611.23353, 2026-11-17): https://arxiv.org/abs/2611.23353
3. Zihao Wang, *Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries* (arXiv:2612.02524, 2026-12-01): https://arxiv.org/abs/2612.02524
4. Kangqi Zhang, Wentao Ni, Hejia Zhang, Jishen Zhao, Jinghan Sun, *Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents* (arXiv:2612.18011, 2026-12-11): https://arxiv.org/abs/2612.18011
5. Junru Zhu et al., *Failure-Transparent Agents: Benchmarking Post-Failure Reporting in Tool-Using Language Models* (arXiv:2609.35732v2, revised 2026-12-10): https://arxiv.org/abs/2609.35732
6. OpenAI, *Staying in the loop: Measuring human oversight of agent-mediated AI research* (2026-12-18): https://openai.com/index/human-oversight-of-ai-research/
7. METR, *Open-Source Agent Evaluation Platform* (2026-12-17): https://metr.org/blog/2026-12-17-hawk/
8. Jicheng Wang et al., *ContractBench: Can LLM Agents Preserve Observation Contracts?* (NeurIPS 2026, May 2026): https://www.microsoft.com/en-us/research/publication/contractbench-can-llm-agents-preserve-observation-contracts/
9. Yuxuan Sun et al., *Agent-as-a-Verifier: From Scores to Evidence for General Verification* (NeurIPS 2026 Workshop, November 2026): https://www.microsoft.com/en-us/research/publication/agent-as-a-verifier-from-scores-to-evidence-for-general-verification/
10. Google DeepMind, *Introducing AlphaProof Code* (2026-11-10): https://deepmind.google/blog/introducing-alphaproof-code/

## Provisional conclusion

The broad RIV-009 combination is not a defensible novelty claim. METR Hawk further reduces the novelty of a generic separate gateway or isolated evaluation process. ContractBench covers observation validity/integrity, and Agent-as-a-Verifier covers evidence-certificate protocols. A narrowly scoped issuer-separated capability-admission conformance test may still be useful, but novelty remains **unresolved** until full methods, appendices, code, and capability-security literature are compared line by line.

The next action is not broker implementation. It is a claim-to-evidence review recording exact sections, threat models, trust boundaries, request identity, payload binding, replay, concurrency, provider contracts, independent oracle, and case authorship. If no distinct falsifiable gap remains, stop novelty work and reclassify RIV-009 as replication/conformance.

## Adversarial limitations

- Search coverage is not exhaustive and does not establish that these are the only related works.
- arXiv manuscripts are preprints unless venue status is independently established.
- Publisher pages and abstracts are not substitutes for full-method comparison.
- Reported results are author-reported; no external code was run in this iteration.
- No numerical comparison across these studies is valid because systems, fixtures, tasks, fault models, and outcome definitions differ.
- No external submission, author contact, or restricted artifact access was attempted.
