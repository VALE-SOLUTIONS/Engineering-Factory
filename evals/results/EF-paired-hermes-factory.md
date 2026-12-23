# Paired comparison — native Hermes vs. opt-in Engineering Factory (three fresh synthetic tasks)

**Result: no measured difference in correctness. Both workflows produced exactly one verified change (P01), and both failed P02 and P03.** The workflows differed in cost: native Hermes sent about 6× the input tokens and took about 2.5× the end-to-end time. Three tasks, one attempt per arm, is too small to say anything about capability.

Model: `huihui_ai/gemma-4-abliterated:E4B-qat`, digest `c8660c1a8bd9c91575303c04d51b60c9fe37950fd4d0c7e294344b34fe53e34b`, existing local Ollama `0.40.25`, seed `1`, temperature `0`, `num_ctx` 2048, 1,024-token cap, `think: false`, same pinned Wasmtime lane as the earlier trials. Each arm started from its own fresh no-remote fixture repository built from identical frozen sources, and ran in its own session. Order alternated: P01 native first, P02 Factory first, P03 native first.

The acceptance checks (public check plus independent oracle) were committed as [`201b65f`](../baseline/paired_cases.py) before either arm ran. They were never placed in a prompt; each arm's harness refused to send any request containing oracle text. Both workflows were scored by the same code.

| Task | Native Hermes | Factory | Notes |
| --- | --- | --- | --- |
| P01 pagination (ceiling division) | **verified**: rollback, reapplication OK | **verified**: rollback, reapplication OK | Byte-identical patches |
| P02 half-open overlap | complete, **failed** independent check | complete, **failed** independent check | Byte-identical patches. The change fixed touching intervals but not empty intervals (`overlaps(3, 3, 0, 5)` should be `False`) |
| P03 distinct nonempty IDs | **rejected at source admission** | **rejected at source admission** | See "Task P03 limitation" below |
| **Verified changes** | **1 / 3** | **1 / 3** | |
| Complete responses (normal stop and admitted) | 2 / 3 | 2 / 3 | All six responses ended with `done_reason=stop` |

## Cost

| | Native Hermes | Factory |
| --- | ---: | ---: |
| Input tokens (P01 / P02 / P03) | 1,219 / 1,273 / 1,200 = **3,692** | 187 / 241 / 168 = **596** |
| Output tokens | 63 / 70 / 17 = **150** | 63 / 70 / 17 = **150** |
| End-to-end time (per task) | 36.552 / 24.332 / 16.433 = **77.317s** | 12.573 / 13.282 / 5.525 = **31.380s** |
| Model endpoint call only | 16.320 / 3.675 / 2.547 = 22.542s | 1.539 / 1.727 / 0.692 = 3.958s |
| Native session startup (derived) | 9.031 / 9.132 / 9.017s | none |
| Direct provider cost | $0 | $0 |

- **Cold model load (8.914s)** landed in the P01 native arm because native went first. It is included in that arm's 16.320s endpoint call and 36.552s end-to-end time, and it inflates the P01 time gap. The model was already resident for the other five arms.
- **The native arm's ~9s per-task startup** is the fresh interpreter and Hermes initialization in this evaluation harness (each arm in its own process). It is an artifact of "separate sessions", not model time. A warm, long-lived Hermes session would not pay it on every task.
- End-to-end time covers isolation probe, model call, verification, rollback and reapplication. Task windows excluding fixture setup are in the JSON.
- **The input-token gap is the system prompt.** Native Hermes sent a 4,005-character system prompt (its own identity text plus the frozen instruction); Factory sent the frozen 172-character instruction alone. The user prompt was identical in both arms.

## Interventions

**User approvals: 0. User corrections: 0** in both arms. Caveats: (1) host commands that ran during this work were approved by existing saved rules or smart approval, not by you; (2) before the scored run I (the agent) spent four failed attempts getting native Hermes to start in this environment, which are not counted in any arm's time. The first scored attempt (`paired-run-001`) stopped at the harness's request gate before reaching the model: Hermes strips the user message's trailing newline, which my gate had treated as a mismatch. I relaxed that one comparison to ignore trailing whitespace, then ran the full pair again as `paired-run-002`. No arm produced a result in the first attempt.

## Differences that affect the comparison

1. **Neither arm had tools.** Native Hermes was built with no toolsets and advertised 0 tools. Giving it its terminal or file tools would run model-directed commands outside the Wasmtime boundary, which would break the one control kept constant. So this compares single-turn prompt handling, not Hermes's agentic loop. It says nothing about native Hermes with tools.
2. **Native used Hermes's real agent code (installed v1.0.8) but not its real provider stack.** The harness replaced the HTTP transport with a local bridge that forwarded the one request to Ollama's `/api/chat` with the same options both arms used. Hermes's own client, retries, fallback and streaming were therefore not exercised. Hermes asked for `reasoning_effort=medium`; the bridge dropped it and used `think: false` for both arms.
3. **Native ran with a disposable `HERMES_HOME`, user config and rules ignored, and memory and context files skipped.** Your profile, saved memory and permissions were not used or changed. The installed package's compiled dependencies could not load from the protected install directory (Windows denied DLL loads), so the worker used copies of the same installed files from a scratch overlay. Nothing was downloaded.
4. **Trailing newline:** Hermes strips the user message's final newline (563 vs 564 characters). Otherwise the user text was identical.
5. **`num_ctx` 2048 was kept for both arms.** Native prompts were about 1,200–1,270 tokens plus up to 1,024 output tokens, so the context window was tighter for native. All responses ended normally, but I can't rule out that the fuller prompt affected the model's output.

## Task P03 limitation (my error)

Both P03 responses stopped normally but were rejected at the frozen source-admission step. That allowlist permits `len`, `sum`, `int`, `isinstance`, `type`, `tuple` and a few others, but not `set`, `range`, `any` or `max`. P03's contract points toward set-based solutions, and I did not check the allowlist against the new tasks before freezing them. Model responses were not retained, so I can't confirm the allowlist caused both rejections, but it is the likeliest cause. P03 therefore does not distinguish the workflows or the model. I did not change the allowlist after seeing results.

## Post-run checks

Hand-written reference solutions pass all three tasks' public and independent checks, rollback and reapplication in the same pinned lane (no model; [`paired_controls.py`](../baseline/paired_controls.py)). The acceptance checks are satisfiable, so the P02 failures are real. The baseline failed both checks for all six arms before inference.

## Files

- [Sanitized results (JSON)](EF-paired-hermes-factory.json): per-arm checks, tokens, times, system-prompt sizes, frozen-case hashes.
- Harness: [`paired_trial.py`](../baseline/paired_trial.py), [`paired_native.py`](../baseline/paired_native.py), [`paired_cases.py`](../baseline/paired_cases.py). Optional and manual; no Hermes hook or setting is changed.
- Raw responses and session dumps stay local.

Draft PR #1 stays open and unmerged. Stopping for review.
