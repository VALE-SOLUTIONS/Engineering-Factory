# Hand-written controls — EF-P1-002 and EF-P1-010

Both complete controls passed the source admission check, applicable tests, rollback, and reapplication checks in the pinned Windows Wasmtime lane. These are controls for the verifier, not model completions. The prior 400- and 1,024-token results remain unchanged.

| Task | Test results (guest exit codes) | Rollback and reapplication | Timed task window | Model input / output tokens |
| --- | --- | --- | ---: | ---: |
| 002 — invalid input | Known-bad: public `1`, independent `1`. Exact-`int` control: public `0`, independent `0`. | Exact baseline restored the public failure (`1`); exact candidate restored and independent check passed again (`0`). | 9.569s | 0 / 0 |
| 010 — coverage gap | Existing suite passed on the mutant (`0`). Added threshold test failed on the mutant (`1`, assertion), passed against the frozen correct reference (`0`); existing suite still passed on the restored mutant (`0`). Implementation unchanged in the candidate. | Exact baseline removed the new test and the existing suite stayed green (`0`). Reapplication restored the exact candidate revision and exact test source, with a clean tracked worktree. The existing verifier checks source identity on reapply for this test-only task; it does not run the added test a second time. | 8.047s | 0 / 0 |
| **Total** | **2/2 passed** | **2/2 rollback and reapplication checks passed** | **17.616s** | **0 / 0** |

Isolation passed for both. The fixture source hash, Wasmtime executable/interpreter identities, and capability policy matched the prior 1,024-token run. Task windows use the baseline definition (isolation through reapplication). The control runner rejects inference calls; zero tokens refers to evaluation inference, not coordinator usage. No task-level human interventions were needed.

**Alternate model: not run.** No alternate coding model was confirmed already approved for this evaluation. Existing installs or profiles were not treated as approval. No benchmark inference, provider setup, new permissions, or profile changes were made. Stopped after these two tasks.

Replay with the [pinned Pilot 001 launcher](../pilot-001/README.md) and a fresh disposable output path:

```text
python -B controls.py PATH_TO_DISPOSABLE_PILOT/launcher.py PATH_TO_NEW_CONTROL_RUN
```

See the [sanitized structured evidence](EF-controls-002-010.json). The workflow remains optional and manual.
