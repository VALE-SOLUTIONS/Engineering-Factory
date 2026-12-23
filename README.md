# VALE Engineering Factory

Model-independent operational infrastructure for Vale Remote Solutions. Hermes is the proposed coordinator; verified outputs and human acceptance, not a specific model, define successful work.

**Status: supervised pilots run.** The [CSV repair pilot](https://github.com/VALE-SOLUTIONS/Engineering-Factory/blob/900054e054d319a53eb4370fcc5f35f30bdbe6d8/evals/results/EF-P1-001.md) reproduced a bug and independently verified its fix, rollback and reapplication. The [three-task comparison](https://github.com/VALE-SOLUTIONS/Engineering-Factory/blob/900054e054d319a53eb4370fcc5f35f30bdbe6d8/evals/results/EF-paired-hermes-factory.md) recorded one verified change per workflow. Both arms used a single model call with tools and native memory disabled. The evidence remains in [draft PR #1](https://github.com/VALE-SOLUTIONS/Engineering-Factory/pull/1).

## Start here

- [Agent operating instructions](AGENTS.md)
- [Implementation roadmap](ROADMAP.md) — single canonical operational priority register.
- [Trusted agent and supply-chain policy](policies/agent-supply-chain.md) — proposed security gates.
- [Defect-repair workflow](workflows/defect-repair.md) — reproducible software repair and independent verification.
- [Pilot evaluation plan](evals/README.md) — baseline first, before adding more infrastructure.
- [LLM strategies and upstream credit](docs/llm-strategies.md)
- [LLM memory and durable handoffs](workflows/llm-memory.md)
- [Task evidence template](templates/task-evidence.md) — durable, scoped handoff and review.
- [Repository boundaries and migration provenance](docs/repository-boundaries.md)

[Knowledge Core](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database) owns curated research, evidence, company knowledge, and historical lessons. Engineering Factory owns operational workflows, policies, configuration and implementation plans; project repositories own their code and deliverables. Do not duplicate source notes or copy raw conversations or credentials into either repository.

## Next pilot

Run the [read-only retrieval and restart comparison](evals/memory-retrieval.md#first-pilot-resume-a-synthetic-export-task) on synthetic records. The pilot will compare a fresh Hermes session using a handoff alone with one using the same handoff plus a small Markdown corpus. Use the results to decide whether a persistent retrieval service or an IDE integration is warranted.
