# Research Iteration — 2026-12-19

**Track:** Reliable, Interoperable & Verifiable AI Systems  
**Status:** Prior-art expansion, repository-state audit, and documentation quality repair. No RIV-009 experiment executed.  
**Budget:** BRL 0; no paid APIs.

## Required documents and repository state

Read the default-branch profile README, `research/APEX.md`, `research/ADOPTION.md`, and `research/README.md`. Re-read the RIV-009 protocol, latest 2026-12-18 checkpoint, and available RIV-004/RIV-005 records. The main-branch profile accurately distinguishes project maturity and says aggregate audits are not independent replication. APEX technical scoring and adoption scoring remain separate; prospective APEX Infinity v2 weights are not retroactive.

The research branch is `research/riv009-broker-preregistration`. Current PR #4 head is `71c4c44e4d79db2dcfa88af648e3d59c8f3aaff1`, with 17 commits, 7 changed files, 475 additions, 0 deletions; open, draft, mergeable, no submitted reviews or discussion comments. GitHub Actions query for this exact head returned zero workflow runs. This is not a passing CI result.

Open PR snapshot: Scientific repository #1–#4; OpenActionProof #23; SkillParity none returned; FPTK none returned. OpenActionProof #23 is the economic trust ledger/gateway engineering change; it remains outside this scientific branch. No code changes were made to OpenActionProof, SkillParity, or FPTK.

The RIV-009 protocol is at `research/RIV-009-PROTOCOL.md`. The branch README lists RIV-008 as a pending PR #2 pilot but does not contain a separate RIV-008 report or raw data in the inspected research tree. Treat RIV-008 results as unavailable until a canonical report and artifacts are located.

## New primary literature and material effect on novelty

1. Zihao Wang, **Safe Continuation in LLM Agents: Runtime and Tool-Contract Boundaries** (arXiv:2612.02524, 2026-12-01). It formalizes operational ambiguity and studies runtime continuity, durable state, effect-aware interfaces, and postcondition verification under matched interventions. This is very close prior art for RIV-009's broad recovery and tool-contract scope. https://arxiv.org/abs/2612.02524
2. Kangqi Zhang et al., **Promptly Crashed: Systematic Crash Consistency Testing for LLM Agents** (arXiv:2612.18011, 2026-12-11). It traces agent tool calls to filesystem operations and explores crash consistency, including multi-agent shared-state failures. It is adjacent, not a broker-capability baseline. https://arxiv.org/abs/2612.18011
3. Junru Zhu et al., **Failure-Transparent Agents** (arXiv:2609.35732v2, revised 2026-12-10). It isolates post-failure unsupported success claims using fixed failure/evidence observations and compares evidence-contract policies. Relevant to reporting integrity, not sufficient evidence of provider-side effect correctness. https://arxiv.org/abs/2609.35732
4. OpenAI, **Staying in the loop: Measuring human oversight of agent-mediated AI research** (2026-12-18). It reports limited researcher understanding/disclosure of consequential agent decisions and supports explicit human review and decision provenance. It is not a broker benchmark. https://openai.com/index/human-oversight-of-ai-research/
5. Previously recorded direct overlaps remain: Microsoft Research LIMBO and Song Xu, **Idempotency Is Not Recovery** (arXiv:2611.23353).

## Concrete improvement published

- Added `research/RIV-009-PRIOR-ART-MATRIX-2026-12-19.md`, a claim-level overlap matrix with exact source links, overlap classifications, unresolved checks, and adversarial limitations.
- Extended `research/RIV-009-PROTOCOL.md` with section 14, documenting new prior art and tightening the stop/go gate.
- Repaired a duplicate 2026-12-16 entry in the branch research README and indexed this iteration and the new prior-art matrix.

These are research-governance/documentation improvements. They do not demonstrate novelty, broker implementation, or experimental outcomes.

## Reproducibility and CI status

The actual GitHub Actions endpoint for PR #4 head returned `total_count=0`; no CI run is recorded for this head. The current container could not resolve github.com for a fresh clone, so local CLI execution was blocked by network DNS. No audit script or experiment is claimed to have run in this environment. Previous RIV-004 published-record audit figures remain a record audit, not independent replication.

OpenActionProof PR #23 shows historical successful Python CI runs from 2026-11-25 on earlier commits; its current head was updated 2026-12-15 and those historical checks do not validate that head. Fresh CI is still required.

## Adversarial decision

The broad RIV-009 claim—durable identity, idempotency, crash recovery, reconciliation, independent effect oracle, and safe continuation—is already heavily represented in recent literature. The only remaining candidate worth screening is narrow cross-process capability admission with independently recomputed payload binding and explicit issuer separation. This candidate is **not established as novel** and may be covered by Wang's full methods or capability-security literature.

Do not implement a broker or make novelty claims until the full methods/supplements of LIMBO, Xu, Wang, PromptCrash, and FTA are mapped claim by claim. If the candidate distinction does not survive, stop novelty work and reclassify the artifact as replication/conformance.

## APEX and adoption

No current comparable peer metric set was collected. Stars, forks, downloads, search visibility, independent first-use success, external references, and independent replication remain NA where not verifiably measured. No aggregate score or TOP 1 claim. No outreach, applications, external PRs, Zenodo/arXiv/Hugging Face deposits, spending, or engagement manipulation.

## Next executable actions

1. Complete line-by-line claim-to-evidence mapping for the five closest studies and capability-security literature.
2. Locate canonical RIV-008 report/artifacts or mark the pilot unavailable; do not infer results from PR text.
3. Run the existing audit CLI in a clean Node 18+ environment when network/runtime access is available and record exact output.
4. Only if a defensible gap survives, build the minimal separate-process broker fixture and independently stored provider ledger.
5. Freeze and hash cases before outcomes; require independently authored held-out cases before comparative claims.


## Dated state refresh — 2026-12-19 (after initial checkpoint)

The branch/PR was re-read after the documentation commits:

- PR #4 head: `855b43c73c6cb8e37424414a2f016b8d41b506d4`; 17 commits ahead of `main`, 0 behind; GitHub reports `mergeable=true`, `mergeable_state=clean`, draft/open. The initial normalized PR snapshot briefly returned `mergeable=false`; the subsequent raw API snapshot returned clean. Use the latest raw snapshot.
- GitHub Actions for the exact current PR head returned zero workflow runs. No CI result is claimed.
- No submitted reviews or review threads exist for PR #4.
- The research branch README, protocol, prior-art matrix and iteration report were fetched again after writes; all were present with new blob SHAs.

### Current public repository metrics (GitHub API snapshot, 2026-12-19)

| Repository | Stars | Forks | Open issues | License |
|---|---:|---:|---:|---|
| Scientific profile | 1 | 0 | 4 | None |
| OpenActionProof | 1 | 0 | 4 | Apache-2.0 |
| SkillParity | 1 | 0 | 1 | MIT |
| Fitness Programming Toolkit | 1 | 1 | 0 | MIT |
| AgentDojo | 1,154 | 317 | 132 | MIT |
| Verieffect | 0 | 0 | 0 | MIT |
| Microsoft AgentPex | 12 | 4 | 0 | NOASSERTION |
| AgentBoundary | 1 | 0 | 2 | Apache-2.0 |

These are raw public repository metadata counts at query time, not unique users, active adoption, downloads, traffic, retention, or scientific quality. Repository activity timestamps differ substantially; the values are not normalized for project age, exposure, or purpose. Downloads, search visibility, first-use completion, and independent replication remain NA. No weighted APEX score is calculated.

### OpenActionProof engineering state update

- PR #25 was merged on 2026-12-19; it records a verified engineering checkpoint. Its merge is not evidence that PR #23 is ready.
- PR #23 remains open. Current main is 6 commits ahead of its branch; the branch is 9 commits ahead (diverged). GitHub reports the PR mergeable, but the compare status is `diverged`. Existing CI runs for PR #23 are dated 2026-11-25 and do not test a reconciled branch against current main. No changes were made to this engineering PR.
- SkillParity and FPTK returned no open PRs in the current repository-scoped query.

### RIV study artifact availability

RIV-006 has a short prospective protocol only; no corresponding result/report was present in the inspected branch directory. RIV-008 is referenced as a pilot in the RIV-009 protocol and PR #2, but no canonical RIV-008 report or raw data was found in the inspected research tree. Treat both study results as unavailable pending artifact recovery; do not infer them from PR descriptions.

### Opportunity refresh

SPAR Spring 2027 applications are open through 2027-01-13. Relevant project listings include **AI for Epistemics** (5 hours/week minimum) and **Standards Fellow** (10 hours/week minimum). The official application page explicitly prohibits AI-written, rewritten, polished, or translated free-text answers; only high-level project exploration or feedback is permitted. No application has been prepared or submitted. The owner must write any application responses independently and decide whether the time commitment is compatible with the existing 10-hour schedule. Sources: https://sparai.org/projects/sp27/ ; https://forms.sparai.org/spar/mentee-app?project=rec8RybPH2kNV6qDa ; https://sparai.org/projects/sp27/spar_project_01m9w34sdkefev6yvzy1aas55q/ ; https://sparai.org/projects/sp27/spar_project_01m9w2sff1fwvt1ka41gh9vw1p/.
