# RIV-009 — Local reproduction checkpoint (2026-12-10)

AI-assisted; owner review pending. Python 3.13.5. Re-executed the archived 2026-12-07 experiment with `python experiment.py > reproduced.json`. Both archived outputs and the new output have SHA-256 `84a6e94be6090d72e1ef6e7bc0488071dc41c3efb39451534907ca8e59aec07f`; byte comparison passed. This is repeatability, not independent replication. Source and raw data remain local pending deposit.

Four decision arms, eight fixtures each: plain assertion, HMAC, request/epoch/nonce binding, and additional authoritative-state check. The single legitimate fixture is accepted by all arms. A corrupted oracle permits unsafe retry even in the final arm. No actual external operations, no independent attestation, no latency measurement. Fixture key and oracle are trusted; replay state is supplied rather than durably maintained. The seven invalid fixtures are not independent samples. No product superiority or originality claim.

Next: deposit exact source and raw records, add independently authored valid cases and persistent replay controls, then compare matched provider contracts. No product changes, external submissions or spending. APEX aggregate NA; rubrics unchanged. Profile PRs 1–3 and OAP PR 23 returned open; no open SkillParity/FPTK PRs returned. Literature refresh and published Node audits remain pending.
