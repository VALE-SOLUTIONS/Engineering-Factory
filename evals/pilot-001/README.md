# Pilot 001 — replay the synthetic CSV defect

The checked-in fixture is intentionally defective. Its two-line candidate is the adjacent patch; it is not production code. The regression tests, separately authored oracle, isolation probes, and launcher are source-visible. Read the [execution record](../results/EF-P1-001.md) and [runtime candidate limits](../../docs/runtime-candidates.md) before replaying.

Work in a fresh disposable directory **outside** the Engineering Factory checkout: copy `launcher.py`, the candidate patch, and `workspace/` from this directory. Obtain and verify these pinned archives on the host before running the guest; do not add them to Git:

| Artifact | Publisher SHA-256 | Extract to |
| --- | --- | --- |
| [Wasmtime 52.0.1 Windows x86-64](https://github.com/bytecodealliance/wasmtime/releases/download/v52.0.1/wasmtime-v52.0.1-x86_64-windows.zip) | `7dd398f6c5347d5f0b421fb13c3805ee0e1c08198d2fc499cdcedb539bb986c6` | `wasmtime/` (retain top-level archive directory) |
| [CPython 3.15.3 WASI community build](https://github.com/brettcannon/cpython-wasi-build/releases/download/v3.15.3/python-3.15.3-wasi_sdk-33.zip) | `5c16423350e8ea3fc91d197ba17a3bff79e3ff17e4378c8e47f8f69be277ae09` | `cpython/` (contains `python.wasm` and `lib/`) |

Use native Python only for the trusted launcher. Never run `workspace/*.py` directly on the host. From the disposable directory in Git Bash, with the fixture outside any Git checkout:

```bash
patch_name=0001-fix-reject-CSV-records-with-the-wrong-field-count.patch
python launcher.py isolation  # must pass first; stop otherwise
python launcher.py repro      # exit 1: ValueError not raised
python launcher.py oracle     # exit 1: independent failing case
(cd workspace/fixture && git apply --check "../../$patch_name" && git apply "../../$patch_name")
python launcher.py suite      # exit 0: six tests
python launcher.py oracle     # exit 0: five acceptance cases
python launcher.py coverage   # exit 0: 9/9 importer body lines
(cd workspace/fixture && git apply --reverse --check "../../$patch_name" && git apply --reverse "../../$patch_name")
python launcher.py repro      # exit 1: baseline behavior restored
(cd workspace/fixture && git apply "../../$patch_name")
python launcher.py oracle     # exit 0 again: candidate restored
```

The tested launcher SHA-256 is `92856b5dbd30607249ac1077b71bf209299adcc65eb68bc081f9b1f540fe9073`. Do not change the capability grants to make a probe pass. No credentials or profiles are needed. Discard the disposable directory after retaining the evidence.
