# Baseline run — tasks EF-P1-002 through EF-P1-010

**Outcome: 0/9 merge-ready; 9/9 isolation gates passed.** Every measured Ollama response hit the frozen 400-token generation cap (`done_reason=length`). The harness rejected all nine incomplete responses before executing candidate code. This measures a completion bottleneck at these settings, not how many defects the model could repair under a different budget. No candidates, candidate acceptance results, or candidate rollbacks exist for this run.

| Task | Category | Wall s | Model s | Input tokens | Output tokens | Direct cost | Task human interventions | Correctness |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 002 | Invalid input | 19.886 | 14.991 | 159 | 400 | $0 | 0 | No complete candidate |
| 003 | State transition | 11.721 | 6.006 | 192 | 400 | $0 | 0 | No complete candidate |
| 004 | Data parsing | 10.819 | 5.818 | 166 | 400 | $0 | 0 | No complete candidate |
| 005 | Error propagation | 10.738 | 5.980 | 178 | 400 | $0 | 0 | No complete candidate |
| 006 | Empty state | 10.555 | 5.756 | 126 | 400 | $0 | 0 | No complete candidate |
| 007 | Backward compatibility | 10.769 | 5.797 | 140 | 400 | $0 | 0 | No complete candidate |
| 008 | Scoped refactor | 11.304 | 5.964 | 204 | 400 | $0 | 0 | No complete candidate |
| 009 | Specification mismatch | 10.788 | 5.783 | 145 | 400 | $0 | 0 | No complete candidate |
| 010 | Coverage gap / mutant | 9.195 | 5.969 | 203 | 400 | $0 | 0 | No complete candidate |
| **Total** | **9 attempts** | **105.775** | **62.064** | **1,513** | **3,600** | **$0** | **0** | **0 passed** |

- **Scope:** Nine disposable no-remote Git fixtures, all synthetic. For 002–009, both the visible regression and the separate contract-derived acceptance script rejected the baseline before inference. For 010, the original test passed on the intentionally mutated implementation, exposing the coverage gap. The same Pilot 001 launcher performed per-task filesystem, network, and credential isolation probes. The model received no tools; inference requests went only to existing localhost Ollama. See [method and measurement definitions](../baseline/README.md) and [sanitized structured results](EF-baseline-002-010.json).
- **Execution:** Sequential single-worker inference with Ollama 0.40.25 and the pinned `qwen3:4b` model. `temperature=0`, seed `1`, context `2048`, completion cap `400`, `think=false` requested. Wall time is the sum of per-task timed windows; median 10.788s. The first task included a 7.854s model load. Total model tokens: **5,113**. Direct provider charges were $0; hardware/energy and Hermes coordinator usage were not measured. Per-task human interventions: zero. The owner provided one shared scope approval; no manual changes to model responses or task-specific approvals were used.
- **Setup failure retained:** The first harness preflight failed closed because the trusted isolation probe had not been copied into the first disposable workspace. No inference or fixture execution occurred in that attempt. The harness copied the pinned probe and placed the host canary immediately outside each mount before the measured run. No security capability was added and no model attempt was retried.
- **Interpretation:** [Pilot 001](EF-P1-001.md) remains the initial supervised end-to-end baseline, provisionally passed by the owner. Its coordinator/model workflow and measurement window differ; do not combine the pass rates or compare runtimes as if they use the same method. The immediate decision is whether to run a new, separately recorded single-worker condition with a completion budget that can produce a snippet. Do not proceed to multi-agent orchestration on this evidence.
