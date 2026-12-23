# VALE Engineering Factory

Model-independent operational infrastructure for Vale Remote Solutions. Hermes is the proposed coordinator; verified outputs and human acceptance, not a specific model, define successful work.

**Status: documentation and supervised pilot preparation.** No agent runtime, scheduled automation, connector, installed skill, CI workflow, or external integration is enabled by this initialization.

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

## First milestone

With owner approval, inventory existing Hermes tools and permissions in read-only mode. Select a disposable, non-sensitive repository and run a single supervised known-defect exercise using the task template. Record evidence and acceptance results before making integration choices.

Additional directories for adapters, approved skill manifests, configuration, scripts and tests will be introduced only when a reviewed pilot establishes an actual need.
