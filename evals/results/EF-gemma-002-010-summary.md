# Gemma baseline — nine-task summary (EF-P1-002 through EF-P1-010)

The new 003–009 run finished **7/7 responses**, with **five verified source fixes and one verified refactor**. Combining this with the [unchanged 002/010 trial](EF-alternate-002-010.md): **9/9 complete responses, six verified source changes (five fixes and one refactor), and one verified test addition**. Two responses did not produce a verified change.

Model: `huihui_ai/gemma-4-abliterated:E4B-qat`, digest `c8660c1a8bd9c91575303c04d51b60c9fe37950fd4d0c7e294344b34fe53e34b`, existing local Ollama `0.40.25`. The fixtures, prompt text, sampling options, 1,024-token cap and pinned Windows Wasmtime lane matched the earlier Gemma trial. Every response ended with `done_reason=stop` and passed source admission. A complete response is not necessarily a distinct or verified change.

| Task | Outcome and verification | Rollback → reapplication | Task wall (s) | Model wall (s) | Provider load (s) | Tokens in / out |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 002 | Returned unchanged known-bad source | No patch | 18.943 | 14.157 | **10.510 cold** | 171 / 45 |
| 003 | Verified state-transition fix | Baseline failure restored → public and independent checks passed | 22.142 | 11.349 | **8.924 cold** | 206 / 93 |
| 004 | Parsing change failed both acceptance checks: it preserved terminal CR/LF, which the contract says to remove | Baseline failure restored → both checks failed again on the candidate | 13.165 | 1.291 | 0.005 | 191 / 50 |
| 005 | Verified error-propagation fix | Baseline failure restored → public and independent checks passed | 11.985 | 1.282 | 0.005 | 203 / 47 |
| 006 | Verified empty-state fix | Baseline failure restored → public and independent checks passed | 11.632 | 0.963 | 0.005 | 136 / 33 |
| 007 | Verified backward-compatibility fix | Baseline failure restored → public and independent checks passed | 11.876 | 1.327 | 0.005 | 149 / 53 |
| 008 | Verified scoped refactor; behavior preserved | Baseline failure restored → public and independent structure/behavior checks passed | 13.072 | 1.881 | 0.005 | 223 / 79 |
| 009 | Verified specification-alignment fix | Baseline failure restored → public and independent checks passed | 11.752 | 0.948 | 0.005 | 155 / 32 |
| 010 | Verified test addition only | Test removed → after reapplication, failed on the mutant and passed on the correct reference | 12.381 | 1.734 | 0.006 | 212 / 71 |
| **New 003–009** | **7 complete; 6 verified source changes; 0 test additions** | **6 accepted reapplications passed** | **95.624** | **19.041** | See above | **1,263 / 387** |
| **Combined** | **9 complete; 6 verified source changes; 1 verified test addition** | **All 7 accepted changes verified after rollback and reapplication** | **126.948** | **34.932** | See above | **1,646 / 503** |

All seven new isolation gates passed before inference, and no runtime gate failed. Each task ran once; 002 and 010 were not rerun. The exact baseline revision was restored for each new candidate and the same public check reproduced its failure. The exact candidate was then reapplied; the frozen public and independent checks both ran again before credit was awarded. For 010, the preserved prior record includes behavioral rechecks against both the mutant and the correct reference after reapplication. No task-specific human interventions or direct provider charges. Energy and coordinator usage were not measured.

Wall time is the sum of measured task windows, not elapsed time across both sessions. Model wall includes provider load; the load column is reported separately, not added to it. Combined results use two independently started sessions, with cold starts at 002 and 003. The previous [single-session Qwen3 1,024-token run](EF-baseline-002-010-rerun-1024.md) had 0/9 complete responses, 0 verified changes, 10,729 tokens, and 183.208s of summed task time. This is a comparison of observed runs on the same fixtures, not a general model ranking or a controlled throughput comparison.

- [New per-task evidence and exit codes (003–009)](EF-gemma-003-009.json)
- [Combined structured summary (002–010)](EF-gemma-002-010-summary.json)
- [Preserved original Gemma trial (002 and 010)](EF-alternate-002-010.md)

Optional replay of **only** 003–009: `python -B alternate_trial.py PATH_TO_DISPOSABLE_PILOT/launcher.py PATH_TO_NEW_TRIAL --remaining`. Uses the existing local endpoint and the pinned model/runtime; no downloads, fallback, profile changes or permission changes. The draft is for review only.
