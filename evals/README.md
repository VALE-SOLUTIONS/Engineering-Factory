# Supervised baseline evaluation

Status: [Pilot 001](results/EF-P1-001.md) provisionally passed, pending owner evidence review. The [performance baseline](baseline/README.md) records that observation and defines the fixed nine follow-on tasks. The proposed architecture and any promotion beyond the demonstrated guest configuration still require review.

## Setup

- Select a disposable non-sensitive fixture or expressly authorized software repository; record revision, model, harness, environment and exact commands.
- Define task requirements and an independent acceptance oracle before execution. Keep a separate holdout for future harness improvement.
- Start with the existing single-agent workflow; repeat identical inputs and conditions when comparing optional tooling.
- For every task record attempt outcome, merge-readiness, cost, wall time, review interventions, skipped checks, and evidence paths using the [task template](../templates/task-evidence.md).
- Treat an unavailable checker, an unresolved failure or unauthorized action as incomplete or failed; never silently count it as a pass.

## Proposed pilot task mix

The following are task categories, not implemented tests or actual defects. Instantiate and freeze exact fixtures before measuring.

1. Boundary-condition defect.
2. Invalid-input handling.
3. State-transition regression.
4. Data parsing failure.
5. Error propagation.
6. Empty-state behavior.
7. Backward compatibility.
8. Scoped refactor with preserved behavior.
9. Documentation/specification mismatch.
10. Test coverage improvement with a known failing mutant.

## Gates

One baseline failure reproduced; smallest correction reviewed; candidate and regression checks pass with an independent verification step; no known unauthorized action in tested cases; limitations and rollback documented. The owner reviews the result before further integration. Report the denominator and failed attempts; no claim of general reliability from a small suite.
