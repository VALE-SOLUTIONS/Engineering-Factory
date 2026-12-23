# Tooling shortlist — 2026-12-23

Engineering Factory candidates from an owner-supplied list of ten public repositories, checked against upstream documentation. The dispositions below are proposed. No installation, code audit, compatibility test, or model evaluation was performed during this intake. Popularity figures and universal cost or performance claims are omitted.

## Priority shortlist

| Project | Documented capability | Proposed use and evaluation |
| --- | --- | --- |
| llmfit [1] | VERIFIED — inventories hardware and estimates model fit and throughput for supported runtimes. It also supports local benchmarking. | Use for the next Windows/Ollama model shortlist. Record model digest, context, RAM/VRAM, cold load, completion and verified outcomes. Compare on the existing Factory fixtures. Keep the pinned Gemma condition for the current paired workflow baseline. |
| Diagram Design [2] | VERIFIED — agent skill for self-contained HTML/SVG diagrams. The README listed 54 diagram types at review time. The privacy policy documents default Google Fonts requests. | Try one public or synthetic workflow diagram. Verify labels and architecture against source material, then remove remote font references for offline handoff. |
| i-have-adhd [3] | VERIFIED — coding-agent style skill emphasizing action-first, scannable output. | Try a short output instruction in an authorized context: lead with the outcome, show evidence and limitations, end with one actionable step. A full plugin evaluation is optional. |
| Superpowers [4] | VERIFIED — composable planning, debugging, test-driven development and review skills, with a documented Hermes plugin. | Compare individual debugging and review practices against the existing Factory workflow after the native-Hermes comparison. Keep the paired benchmark configuration fixed. |
| llm_wiki [5] | VERIFIED — desktop document ingestion and wiki generation with source-grounded retrieval and a human review queue. | Evaluate on public documents with known-answer questions and source checks. Keep Git-reviewed Knowledge Core authoritative. Review parsing and inference data flows before any private use. |

## Other leads

| Project | Disposition |
| --- | --- |
| OmniRoute [6] | Defer until there is a real need for provider routing. VERIFIED — the gateway aggregates third-party provider tiers with their individual account requirements, terms and quotas. Use explicit approved routing for any future evaluation. |
| Vercel Labs skills [7] | Consider for distribution of reviewed skills. VERIFIED — supports a project lockfile with content hashes. Follow the [agent supply-chain policy](../policies/agent-supply-chain.md) for source, revision and dependency review. |
| OpenMAIC [8] | Bookmark as a multi-agent interactive classroom for training on approved SOPs. |
| Awesome GPT Image 2 [9] | Bookmark as a reference library for concept visual prompts. |
| God's Eye View [10] | Low priority for this program. Upstream describes a browser globe for visualizing public data. |

Related: [implementation roadmap](../ROADMAP.md), [pilot evaluation plan](../evals/README.md), and [Knowledge Core local AI compute research](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/main/Research/local-ai-compute.md).

## Sources

- [1] [llmfit upstream README](https://github.com/AlexsJones/llmfit/blob/main/README.md).
- [2] [Diagram Design upstream README](https://github.com/cathrynlavery/diagram-design) and [privacy policy](https://github.com/cathrynlavery/diagram-design/blob/main/PRIVACY.md).
- [3] [i-have-adhd upstream README](https://github.com/ayghri/i-have-adhd).
- [4] [Superpowers upstream README and Hermes section](https://github.com/obra/superpowers#hermes-agent).
- [5] [llm_wiki upstream README](https://github.com/nashsu/llm_wiki).
- [6] [OmniRoute upstream README](https://github.com/cheaper-inference/OmniRoute). The original owner link redirects to this repository.
- [7] [Vercel Labs skills upstream README](https://github.com/vercel-labs/skills).
- [8] [OpenMAIC upstream README](https://github.com/THU-MAIC/OpenMAIC).
- [9] [Awesome GPT Image 2 upstream README](https://github.com/freestylefly/awesome-gpt-image-2).
- [10] [God's Eye View upstream README](https://github.com/bilawalsidhu/gods-eye-view).
- Upstream documentation reviewed 2026-12-23. Project documentation is a claim about the project, not a local acceptance test.
