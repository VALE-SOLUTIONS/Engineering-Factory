# Baseline rerun — EF-P1-002 through EF-P1-010, 1,024 output tokens

**Stopped after the fixed nine-task rerun: 0/9 complete candidates and 0/9 passed.** All nine responses returned `done_reason=length` at 1,024 output tokens. The unchanged verifier rejected them before candidate execution. There were no candidate regression runs, rollbacks, or reapplications to credit. All nine isolation probes passed; the expected frozen baseline checks ran in WASI before inference.

| Measurement | [Original: 400](EF-baseline-002-010.md) | Rerun: 1,024 |
| --- | ---: | ---: |
| Complete candidates | 0/9 | 0/9 |
| Merge-ready (verification, rollback, and reapplication) | 0/9 | 0/9 |
| Isolation gates passed | 9/9 | 9/9 |
| Input / output tokens | 1,513 / 3,600 | 1,513 / 9,216 |
| Total model tokens | 5,113 | 10,729 |
| Summed task wall time | 105.775s | 183.208s |
| Summed inference wall time | 62.064s | 142.243s |
| Median task wall time | 10.788s | 19.911s |
| Direct provider charges | $0 | $0 |
| Task-level human interventions | 0 | 0 |

## Where generation went

The response content was predominantly prose, with some repeated lines and embedded source-like snippets, rather than a complete source-only response. The nine responses contained **5,055 visible prose words**, **173 source-like lines** (5,146 characters), and **97 repeated visible lines**. No words were observed in the provider's dedicated `thinking` field or in inline `<think>` blocks. This is consistent with reasoning-like commentary occupying ordinary response content despite `think: false`; it does not establish any hidden reasoning-token count. Repetition was present, but exact duplicate-line counts do not measure paraphrased repetition or its token share. Source-like lines may be excerpts of the original fixture or other fragments; they are not credited as source-only completions.

The provider supplies total input/output token counts, not a token breakdown by content category. The attribution above uses whitespace-delimited words, heuristic Python-looking/fenced lines and characters, and duplicate nonempty lines after normalizing case and whitespace within each response. Repetition can overlap prose or source. No response or private reasoning traces were retained in the rerun evidence.

| Task | Done reason | Input | Output | Wall s | Model s | Prose words | Source-like lines | Duplicate lines | Complete | Merge-ready | Human interventions |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | --- | ---: |
| 002 | `length` | 159 | 1,024 | 25.740 | 21.174 | 629 | 6 | 1 | No | No | 0 |
| 003 | `length` | 192 | 1,024 | 20.394 | 15.325 | 560 | 18 | 7 | No | No | 0 |
| 004 | `length` | 166 | 1,024 | 19.765 | 15.069 | 594 | 8 | 1 | No | No | 0 |
| 005 | `length` | 178 | 1,024 | 20.191 | 15.268 | 633 | 16 | 8 | No | No | 0 |
| 006 | `length` | 126 | 1,024 | 19.576 | 14.976 | 534 | 37 | 26 | No | No | 0 |
| 007 | `length` | 140 | 1,024 | 19.911 | 14.972 | 480 | 26 | 14 | No | No | 0 |
| 008 | `length` | 204 | 1,024 | 19.954 | 15.258 | 449 | 32 | 20 | No | No | 0 |
| 009 | `length` | 145 | 1,024 | 19.672 | 14.990 | 625 | 12 | 13 | No | No | 0 |
| 010 | `length` | 203 | 1,024 | 18.005 | 15.211 | 551 | 18 | 7 | No | No | 0 |

[Sanitized machine-readable results](./EF-baseline-002-010-rerun-1024.json).

- Same nine fixtures, prompt text, `qwen3:4b` model digest, Ollama 0.40.25, seed `1`, temperature `0`, context `2048`, verifier, and pinned Wasmtime isolation. Only `num_predict` changed in the inference request. The first inference included 5.633s of model load. Per-task timing follows the original [measurement method](../baseline/README.md). No host energy or coordinator model usage was metered. One scope authorization covered the rerun; no human edits or task-specific approvals were needed.
- Engineering Factory remains an opt-in repository workflow. No Hermes profile, native behavior, discovery, permissions or regular task execution were changed. No additional agents, frameworks, or middleware were used. No further inference attempts or orchestration were started.
