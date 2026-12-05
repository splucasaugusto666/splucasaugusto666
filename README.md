# Lucas Augusto

**Independent AI researcher · Open-source developer · Brazil**

I build tools that help answer a deceptively simple question: **when an AI agent says “done,” what can you actually verify?** My work focuses on checking action outcomes, comparing skills across agents, and making experiments easy to reproduce.

[Try the OpenActionProof demo](https://github.com/splucasaugusto666/OpenActionProof/blob/main/docs/QUICKSTART.md) · [Browse the research artifacts](research/README.md) · [Português (BR)](#em-português)

## Start with OpenActionProof

An agent reports that it wrote a file. The file is missing. **OpenActionProof** checks the observed state against an expectation set before the action. The offline demo shows what happens when the write succeeds, when the success claim is false, and when the evidence is incomplete.

[Five-minute quickstart](https://github.com/splucasaugusto666/OpenActionProof/blob/main/docs/QUICKSTART.md) · [Research preview release](https://github.com/splucasaugusto666/OpenActionProof/releases/tag/v0.9.0rc2) · [Open evaluation questions](https://github.com/splucasaugusto666/OpenActionProof/issues/2)

## More projects

| Project | What you can try | Status |
| --- | --- | --- |
| [SkillParity](https://github.com/splucasaugusto666/skillparity) | Compare the files behind the same skill across coding agents. It checks file parity, not whether agents behave the same way. | Released CLI |
| [EGPL Runtime](https://github.com/splucasaugusto666/egpl-runtime) | Run a local experiment where a model's answer is accepted only after it passes a predefined check. | Research preview |
| [Skill Evidence Lab](https://github.com/splucasaugusto666/skill-evidence-lab) | Validate and compare skill packages offline without executing the skills. | Research prototype |
| [Fitness Programming Toolkit](https://github.com/splucasaugusto666/fitness-programming-toolkit) | Validate workout-plan data, count planned sets and reps, and export to CSV. | Alpha |

## Research you can inspect

- [RIV-002: Final state vs. side effects](research/RIV-002/REPORT.md) tests a pinned file verifier in controlled local scenarios.
- [RIV-004: Matched SQLite verifier comparison](research/RIV-004/REPORT.md) compares two implementations under the same exact-state setup and reports where they tied.
- [Full research index](research/README.md) links to protocols, code, data, limitations, and audit instructions.

These are independent, AI-assisted research artifacts, not peer-reviewed publications or production guarantees. I welcome independent replications, counterexamples, and reproducible bug reports via project issues.

## Em português

Sou Lucas Augusto, pesquisador independente no Brasil. Crio ferramentas abertas para verificar se agentes de IA fizeram o que disseram ter feito. Pra começar, veja a [demonstração do OpenActionProof](https://github.com/splucasaugusto666/OpenActionProof/blob/main/docs/QUICKSTART.md) ou explore os [experimentos e dados](research/README.md).
