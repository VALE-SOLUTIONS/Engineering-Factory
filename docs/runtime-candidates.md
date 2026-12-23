# Runtime candidates

## Wasmtime — validated candidate for the tested Python guest

**Status:** Validated candidate in Pilot 001, provisionally passed by the owner pending evidence review. Not a general runtime approval, a default-profile change, or an assertion that an arbitrary native binary can be safely contained.

**Validated combination:** Wasmtime 52.0.1 Windows x86-64 (`f2806c6e8`), CPython 3.15.3 WASI community build, and the pinned [Pilot 001 launcher and isolation probes](../evals/pilot-001/README.md). Only the disposable directory is preopened as `/pilot`; no production mounts, default-profile settings or tool/connector access enter the guest. The launcher passes a small explicit environment and does not inherit stdin, network, TCP/UDP, DNS, or WASI HTTP. The memory and execution-time limits remain in the launcher. The host model/coordinator is not itself contained by these guest controls.

The [evidence](../evals/results/EF-P1-001.md) covers guest workspace read/write as a positive control; denied reads/appends to a synthetic host canary; denied numeric socket probes with a real mock listener; non-inheritance of a synthetic credential; denial despite Hermes approving launch; and failure closed when the gate was missing. This validates those controls on this execution lane, not the absence of runtime vulnerabilities. The native host terminal remains outside this boundary.

Pin the runtime artifacts and launcher when comparing results. Revalidate isolation before a new runtime, platform, capability grant, or interpreter version. Stop if any control fails. Do not promote the candidate or add broader access without review.
