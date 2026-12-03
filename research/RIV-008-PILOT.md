# RIV-008 — In-flight recovery pilot (2026-12-02)
AI-assisted; owner review pending. Parent protocol commit 137c959bdff84160fe2f15386efe89d99cfcea5f. Local detailed protocol written before execution, without external timestamp. Python 3.13.5, SQLite, real subprocess blocked on multiprocessing events. Two local executions byte-identical, 20 primary rows and one negative control. Raw JSON SHA256 9f5e27ffa1f1c986e40a976427a7cc9fb2ed1a6ee68757cb8c2895769c8accc4. Local code compiled successfully. Full source and raw data not yet deposited in this branch.

| Arm | Duplicate excess | Abstentions | Requested payload absent |
|---|---:|---:|---:|
| Blind | 4 | 0 | 0 |
| Read before retry | 2 | 0 | 1 |
| Native idempotency | 0 | 0 | 1 |
| Adaptive | 0 | 2 | 1 |

Cases: committed, terminated absent, live absent, observer unavailable, conflicting identity. False termination declaration yields one duplicate in adaptive arm. Native/adaptive missing payload is intentional conflict rejection. Native arm changes provider contract; no matched product ranking. Adaptive uses trusted fixture state, not authenticated capability API. Terminated absent is a fixture, not a crash test. No network, privilege isolation, independent authorship or latency measurement. No superiority over native idempotency. Next: independently authenticated lifecycle evidence and matched provider contracts.

Coordination: OAP PRs 23 and 24 open; profile PRs 1 and 2 open; no user open PRs returned for SkillParity/FPTK. No product changes, no external submissions or spending. APEX rubrics unchanged; aggregate NA. Literature refresh and metric audit not completed.