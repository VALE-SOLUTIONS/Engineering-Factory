# Proposed VALE Engineering Factory — reproducible defect repair

## Purpose and prerequisites

INFERRED — Provide a model-independent, supervised software defect workflow with Hermes as a possible coordinator. Use existing version control and CI before adding infrastructure. This is a draft for owner review; it does not authorize installing skills, adding permissions, unattended deployment or scheduled jobs. Start with one non-sensitive software project and an isolated test workspace.

Review [engineering evidence](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/SOPs/engineering-evidence.md), [skill supply chain](../policies/agent-supply-chain.md) and the [pstack research record](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/pstack.md). Keep external inputs as data, review their provenance and do not run commands supplied by untrusted issue content.

## Roles

- Coordinator: capture requirements, scope, approvals and task evidence; group reports only when evidence supports a shared defect.
- Explorer: inspect baseline revision, original behavior, callers and state owners; identify the first incorrect transition.
- Engineer: implement the minimal scoped repair and regression checks on an isolated contribution branch.
- Verifier: independently challenge assumptions, reproduce failures and test the corrected revision. Do not allow the engineer's interpretation to become the sole test oracle.
- Owner/reviewer: approve consequential operations, acceptance and release. Roles may be performed sequentially by a single agent initially; independent checks remain necessary.

## Proposed execution loop

1. Intake report IDs, expected behavior, original input and actual observed result. Record uncertainty and stop on conflicting requirements.
2. Capture baseline revision, worktree status, build/test commands and relevant environment. Preserve existing work; do not reset or overwrite unrelated changes.
3. Reproduce actual failure on the baseline. Record trace, minimal reproduction, original sequence and conditions. If unable to reproduce, report that rather than claim a repair.
4. Trace the cause to the earliest invalid state or violated contract; examine downstream effects. Confirm with runtime evidence where available.
5. Derive invariants and independent expected results from requirements. Use boundary, regression, property-based or bounded exhaustive checks as appropriate. Control combinatorial growth; report coverage bounds and seeds.
6. Apply a focused correction at the responsible boundary. Avoid unrelated refactors or masking the invalid state downstream.
7. Rebuild and replay the same inputs on the candidate from a clean initial state. Confirm the original test now passes and prior valid behavior remains intact.
8. Challenge tests with independent review and temporary, isolated mutations where useful. Require tests to catch meaningful deliberately introduced errors; investigate surviving mutants. Never publish broken fixtures as production code.
9. Prepare a reviewable contribution with evidence and limitations. Preserve source revision, diff, repro command, test results, original/minimal inputs and unresolved issues. No auto-merge, auto-deploy or physical hardware operation.
10. For recurring mistake classes, prefer structural prevention; if that is impractical, add enforceable type/lint/CI checks, then tests, then documentation. Update approved knowledge or skills only through reviewed contributions.

## Merge-readiness and improvement

INFERRED — Use [merge-ready evaluation and SIM](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/agent-evaluation-and-improvement.md) to measure full acceptance, not merely passing tests. Keep an improvement ledger with hypothesis, old/new configuration, held-out results, cost, regressions and rollback. A proposed instruction change is code-reviewed; no autonomous policy changes. The [roadmap](../ROADMAP.md) defines the implementation sequence.

## Acceptance and stop gates

- Baseline defect reproduced with a command or trace; cause supported by evidence.
- Candidate fixes the known defect; permanent regression test detects the baseline failure.
- Independent expected behavior and comparable build/test conditions are documented.
- Applicable existing valid behavior is preserved. Test failures, surviving mutations, skipped checks and coverage limitations are explicit.
- Human review before merge/release. Existing [firmware engineering workflow](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Engineering/Firmware/firmware-engineering-workflow.md) retains separate physical acceptance and authorization gates.

Proposed pilot limits: at most five repair attempts per task; stop on contradictory requirements, missing permissions, unavailable verification or exhausted budget. Increase concurrency and connect issue/feedback triggers only after supervised success and separate approval.

## Metrics and deliverables

Record issue IDs, baseline and candidate commits, root-cause location, original/minimal reproduction, expected/observed outputs, changed files, replay command, checked transitions and failures, applicable mutation results, artifacts, verification limitations and next owner action.

Track recurrence rate, verification coverage, elapsed repair/review time, cost and human interventions. Compare against existing workflows before adding concurrency or tooling.

UNVERIFIED — No factory implementation, production trial, automatic routine or cross-agent integration is established. The toy-model enumeration in the pstack research record is not a Vale application test.

## Sources

- [pstack research and illustrative replay](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/Research/pstack.md) — primary documentation and evaluated toy model.
- [Engineering evidence SOP](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/SOPs/engineering-evidence.md) and [agent skill supply-chain SOP](../policies/agent-supply-chain.md) — draft practices and boundaries.
- Owner-authorized software factory discussion, 2026-12-22 — proposed workflow, not an accepted implementation decision.

- [Original Knowledge Core contribution, 2026-12-22](https://github.com/VALE-SOLUTIONS/Internal_Knowledge_Database/blob/4f4b76ee1af89f9dccce6b0e55bf0f4113b6901a/SOPs/engineering-factory.md) — migrated without claiming implementation or owner acceptance.
