# Local alternate-model trial — EF-P1-002 and EF-P1-010

**Result: 2/2 responses finished normally and passed source admission; 1/2 produced a distinct, verified change.** The successful change was a regression test, not a production-code repair. One inference request per task, no retries.

Model: `huihui_ai/gemma-4-abliterated:E4B-qat`; Ollama installed-model digest `c8660c1a8bd9c91575303c04d51b60c9fe37950fd4d0c7e294344b34fe53e34b`. Selected as the strongest practical alternate exposed by the existing local Ollama endpoint: the Gemma artifact was about 6.3 GB with 10,706 MiB of free system RAM and a Radeon RX Vega, while the installed Qwen4 Ollama artifacts were about 30.9 GB and the other available Qwen3 variants were smaller or closely related to the previous baseline. This is a hardware-informed choice, not a ranking based on additional model runs.

| Task | Completion and verification | Rollback and reapplication | Task wall | Model wall | Input / output tokens |
| --- | --- | --- | ---: | ---: | ---: |
| **002** — invalid input | `stop`. Admissible Python, but byte-identical to the known-bad fixture after normalization. Both frozen baseline tests failed as expected; no distinct fix to verify. | Not run: no patch. | 18.943s | 14.157s | 171 / 45 |
| **010** — coverage gap | `stop`. Added a boundary regression test without changing implementation. Test failed on the mutant with an assertion (exit `1`) and passed against the correct reference (exit `0`); existing suite remained green. | Exact baseline restored and added test removed. After reapplication, the test again failed on the mutant (assertion, exit `1`) and passed on the reference (exit `0`). Exact candidate revision and clean tracked worktree verified after restoring the mutant source. | 12.381s | 1.734s | 212 / 71 |
| **Total** | **2 completed responses, 1 distinct verified change** | **1 rollback and behavior reapplication verified** | **31.324s** | **15.891s** | **383 / 116** |

## Comparison at the 1,024-token cap

| Condition | Task 002 | Task 010 |
| --- | --- | --- |
| [Original `qwen3:4b` rerun](EF-baseline-002-010-rerun-1024.md) | Truncated; no candidate. 159 input / 1,024 output tokens; 25.740s. | Truncated; no candidate. 203 input / 1,024 output tokens; 18.005s. |
| This local alternate trial | Normal finish; unchanged defective source. | Normal finish; verified regression test. |
| [Hand-written controls](EF-controls-002-010.md) | Correct repair, rollback and reapplication verified. | Test correctly distinguished mutant and reference; the earlier control verified source identity after reapplication. |

Both isolation gates passed. Frozen fixtures, prompts, admission checks, guest verifier, seed, context and cap remained unchanged. The only model request change from the prior 1,024-token condition was the installed model; its tokenizer/template can account for different input token totals with identical prompt text. Task 002 included a 10.510s cold model load. Both trials were localhost-only: no direct provider charges, downloads, profile changes, or permission changes. No task-level human interventions. This was a two-task comparison, not a general coding benchmark.

[Sanitized structured evidence](EF-alternate-002-010.json). Optional replay with the pinned launcher and a fresh disposable directory: `python -B alternate_trial.py PATH_TO_DISPOSABLE_PILOT/launcher.py PATH_TO_NEW_TRIAL`. The script checks the pinned installed digest and runtime; it does not pull or try another model. Stopped after the two authorized tasks, pending review.
