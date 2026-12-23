# Hermes and VALE Engineering Factory — implementation roadmap

## Objective

INFERRED — Make Hermes the coordinator of a supervised, model-independent engineering workflow, not a privileged autonomous operator. Knowledge Core is institutional memory; the [Engineering Factory SOP](workflows/defect-repair.md) defines how work is verified. This roadmap is the single proposed operational priority register. Knowledge Core retains source evidence and research; this repository owns implementation. No architecture is adopted until the owner accepts pilot evidence.

## Target architecture (proposed)

1. **Intake and coordination:** Hermes captures requirements, scope, budget, permissions and durable task ID.
2. **Trust boundary:** approved tools, scoped credentials, isolated workspaces, default-deny permissions and human review. Policy is enforced outside the model.
3. **Execution:** native CLI/API first; one agent initially, independent read-only verification. Introduce HarnessRouter only if cross-harness handoffs measurably benefit; desktop control is a fallback.
4. **Verification:** repository tests, independent acceptance criteria, replay, review and artifact checks. An unavailable checker is not a pass.
5. **[Memory](workflows/llm-memory.md):** approved canonical Markdown and source links; separately controlled history and search; record baseline, decisions, failures, evidence and next action.
6. **Improvement:** change harness instructions only through reviewed, reversible proposals measured against fixed holdout tasks.

## Roadmap and exit gates

All milestones are proposed, not completed. Run phases in order unless the owner approves a separate benign experiment. No fixed dates until available hardware, authorization and baseline are confirmed.

| Phase | Work / candidates | Exit gate |
| --- | --- | --- |
| P0 — trust and baseline | [Skill trust SOP](policies/agent-supply-chain.md), [SkillSpector / OpenShell](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-runtime-security.md), [LeaderboardCoup](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/leaderboardcoup.md); inventory current Hermes profiles, approved tools, permissions and existing tests. | Owner reviews inventory and gaps; unapproved tools cannot run in the pilot; denied actions and rollback are demonstrated. |
| P1 — supervised engineering factory | [Factory SOP](workflows/defect-repair.md), [pstack](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/pstack.md), [merge-ready evaluation](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-evaluation-and-improvement.md). Use a sandboxed non-sensitive repository with known defects; capture baseline, reproduce, repair, regression test and independent review. | One end-to-end supervised task passes all SOP gates; retain failure cases. Establish a fixed set of 10 representative benign tasks and measure current workflow before introducing more tooling. |
| P2 — knowledge and durable handoffs | [Memory workflow](workflows/llm-memory.md) and [retrieval evaluation](evals/memory-retrieval.md). [Memory and retrieval](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-memory-and-retrieval.md), [Knowledge Core](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Projects/knowledge-core.md). Test Markdown retrieval first; compare optional Graphify and approved session search with the same questions. | No fabricated citations or disallowed disclosure in the pilot; report retrieval accuracy, time, cost and negative cases; recover a handoff after an agent restart. |
| P3 — routing and isolated tool use | [HarnessRouter](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-harness-routing.md); compare direct invocation before adding a router. [NOCA](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-noca.md) vs [DeskDive](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/deskdive.md) only for tasks without reliable API/CLI. [Reverse API Engineer](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/reverse-api-engineer.md) only on approved interfaces. | Same pilot task completed by interchangeable approved workers with cancellation, traceability and scoped access; independent check of outputs; no unauthorized actions in negative tests. |
| P4 — controlled improvement | [Harness²](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/google-harness2.md), [SIM / MergeReady-Bench](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-evaluation-and-improvement.md). Freeze model and task suite where practical; version prompts/configuration; reserve held-out tasks. | Candidate improves merge-ready rate or reduces cost/time without regression on any defined critical gate; independent reviewer confirms results; rollback tested. |
| P5 — local compute and voice | [Local AI compute](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/local-ai-compute.md), [local assistant](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Projects/local-ai-assistant.md), [PersonaPlex](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-personaplex.md), [NeMo Speech](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nemo-speech.md), [TensorRT-LLM](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-tensorrt-llm.md), [TensorRT](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-tensorrt.md). | Compare supported hardware on identical tasks; measure quality, p50/p95 latency, throughput, energy, memory, thermals and data routing; choose only if useful. |
| P6 — non-sensitive physical R&D tooling | [EDA agent](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-eda-tools.md), [PhysicsNeMo](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-physicsnemo.md); general-purpose synthetic designs or public educational examples only. | Independent checker validates artifacts; artifact changes invalidate old checks; qualified human review before any release or fabrication. |

**Defer until measured need:** [Megatron-LM](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-megatron-lm.md), [CUTLASS](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-cutlass.md), [DeepSeek 3FS](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/deepseek-3fs.md), [SANA](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvlabs-sana.md). Do not build a training cluster or optimize low-level kernels to solve coordination problems. [garak](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nvidia-garak.md) and [NeMo Guardrails](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/nemo-guardrails.md) are complementary model/application evaluations at P0/P1, not a substitute for the trust boundary.

## Measurement and decision rules

- Track merge-ready/attempted, first-pass correctness, repeat defects, reviewer interventions, wall time, API cost and verification coverage. Report denominator, failures and task versions. Avoid optimizing a single score.
- Critical gates: zero known unauthorized actions in tested cases, no hidden failed checks, independently verified acceptance criteria, clean rollback, human approval for consequential actions. These are pilot criteria, not a reliability certification.
- Begin with one coordinator/worker; add concurrency only after the baseline shows a bottleneck. Limit initial repair attempts per the Factory SOP.
- Adopt, defer or reject each candidate with rationale, pinned version, reproducible evidence and owner approval. No self-granted privileges, automatic install, unattended deployment, real hardware control or submission to new external services.

## Current evidence

- [Pilot 001](evals/results/EF-P1-001.md) is provisionally passed pending owner evidence review and serves as the first supervised performance observation.
- [Wasmtime](docs/runtime-candidates.md) is a validated candidate only for the pinned Python WASI guest configuration that passed the isolation checks. This is not permission to enable it by default or broaden access.
- [Baseline suite and results](evals/baseline/README.md) preserve the fixed synthetic cases and the single-worker measurements. Do not progress to multi-agent orchestration before owner review of those results.

## Next decisions (owner review required)

1. Review the Pilot 001 evidence and confirm the demonstrated runtime boundary; the broader P0 trust and provenance gate remains open.
2. Review the frozen follow-on results, including incomplete responses, and decide whether a separately measured single-worker rerun is warranted.
3. Defer new integrations and orchestration until a reviewed baseline shows a need.

## Sources

- [Scouting intake and follow-up queue](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-scouting-2026-12-22.md) — discovery and triage.
- [Engineering Factory SOP](workflows/defect-repair.md) and [trusted skill SOP](policies/agent-supply-chain.md) — proposed gates.
- [Engineering toolchain](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Business/engineering-toolchain.md) — existing handoff lessons.
- Owner-authorized roadmap request, 2026-12-22; architecture, phases and thresholds are proposed, not owner-approved decisions.

- [Original Knowledge Core contribution, 2026-12-22](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Projects/hermes-agent-engineering-roadmap.md) — migrated without claiming implementation or owner acceptance.
