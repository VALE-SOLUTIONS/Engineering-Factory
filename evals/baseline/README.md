# Engineering Factory performance baseline

## First observation: Pilot 001

[EF-P1-001](../results/EF-P1-001.md) is the initial supervised workflow observation: **1/1 provisionally passed**, 17m 52s end-to-end through independent replay, 18.356s of timed guest processes including setup retries, and six regression plus five independent acceptance cases. Model tokens and inference charges were not measured. Recorded human involvement: one initial scope authorization and one host command confirmation for replay-bundle verification. Do not backfill token or cost estimates or average this end-to-end figure with the later per-task execution windows.

## Fixed suite: Tasks 002–010

[`fixtures.py`](fixtures.py) fixes the nine synthetic contracts, known-bad sources, visible tests, and acceptance oracles (or the correct behavioral reference for the test-only mutation task). See the [original 400-token run](../results/EF-baseline-002-010.md) and the [separately recorded 1,024-token rerun](../results/EF-baseline-002-010-rerun-1024.md). These cases form the baseline, not a separate holdout for later tuning.

- A single host coordinator uses the existing local Ollama endpoint for one tool-free text inference per task, sequentially. The model sees a synthetic contract, baseline source, and visible test body only. It never receives acceptance sources, production data, credentials, tools, repository access, or guest network access. This measures a narrowly scoped local completion workflow; it is not a same-model repeat of Pilot 001 or a multi-agent system.
- A fresh no-remote Git fixture and disposable WASI workspace are used for each task. The [same pinned launcher](../pilot-001/README.md) reruns filesystem, network and credential controls before any fixture execution. The host enforces a narrow static candidate shape and checks file integrity around guest runs. All fixture/test Python executes in Wasmtime, never with host Python. Stop on isolation or evidence infrastructure failure.
- Correctness requires the public test and an acceptance oracle written from the contract before model inference, plus rollback and reapplication. The refactor task checks structure and behavior; the test-only task requires the new test to fail on the mutant and pass against frozen correct behavior without changing implementation. An unavailable check, rejected candidate, or failed check is not a pass. No prompt tuning or success-only retries.
- **Wall time** starts before the per-task isolation probe and ends after verification or rejection (includes one model call; excludes initial fixture staging, review, and publication). **Model time** is the measured local API call and includes load time when applicable. **Tokens** are Ollama's actual prompt and generated token counters, not tokenizer estimates or Hermes coordinator usage. **Direct provider cost** is $0 for localhost inference; host energy, amortization, and the separate coordinator's model cost were not metered. **Human interventions** count interactive approvals or manual changes within a task; shared authorization or command approvals are listed separately.

## Hand-written controls

[Tasks 002 and 010](../results/EF-controls-002-010.md) also have a separate, no-inference control run. Copy `controls.py` alongside the baseline scripts and run it with the pinned launcher and a fresh disposable output directory. Do not count these runs as model completions.

The [two-task local alternate-model comparison](../results/EF-alternate-002-010.md) is preserved separately. The [combined nine-task Gemma summary](../results/EF-gemma-002-010-summary.md) adds the seven later attempts without rerunning 002 or 010. The pinned runner repeats mutant and correct-reference checks after reapplication for 010; in `--remaining` mode it reruns both frozen acceptance checks after reapplication for 003–009.

The [paired native-Hermes vs. Factory comparison](../results/EF-paired-hermes-factory.md) uses three separate frozen tasks (`paired_cases.py`) and is recorded apart from the nine-task baseline above. It is manual and optional.

## Replay under the tested conditions

This is an optional, manually invoked repository workflow. It does not hook into Hermes, alter skills or permissions, or participate in normal task execution.

Set up the verified Pilot 001 runtime in a disposable directory as described in its replay instructions. The baseline runner checks the Pilot 001 launcher digest and the existing `qwen3:4b` model digest; it does not pull a model, start a new service, or use another endpoint. Copy `fixtures.py` and `run.py` to an inspectable host directory. On the Windows host, using trusted host Python:

```text
python -B run.py PATH_TO_DISPOSABLE_PILOT/launcher.py PATH_TO_NEW_DISPOSABLE_RUN --num-predict 400
python -B run.py PATH_TO_DISPOSABLE_PILOT/launcher.py PATH_TO_ANOTHER_NEW_RUN --num-predict 1024
```

Read `run.json` and `results.json` in the new output directory. Per-task fixture worktrees, revisions and any admitted candidate diffs remain local. The runner records completion status and aggregate generation counts; it does not save raw responses or reasoning traces. Do not publish raw runtime logs or host paths. Repeated model runs can differ even with a pinned model and decoding options. Save timing and failed attempts separately instead of replacing an earlier observation.
