"""Manually replay two known-good controls without a model or a Hermes hook."""
import argparse
import importlib.util
import json
from pathlib import Path

import run
from fixtures import TASKS

CONTROLS = {
    '002': '''def bounded(value):
    if type(value) is not int or not 0 <= value <= 100:
        raise ValueError('invalid reading')
    return value
''',
    '010': '''from fixture import shipping_cents

assert shipping_cents(4) == 500
assert shipping_cents(5) == 0
''',
}


def no_inference(*args, **kwargs):
    raise RuntimeError('inference is disabled in the control run')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tested_pilot_launcher', type=Path)
    parser.add_argument('disposable_output', type=Path)
    args = parser.parse_args()
    launcher = args.tested_pilot_launcher.resolve()
    if run.sha(launcher) != run.LAUNCHER_DIGEST:
        raise SystemExit('Wasmtime launcher differs from Pilot 001')
    spec = importlib.util.spec_from_file_location('trusted_pilot_launcher', launcher)
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    run.request = no_inference
    output = args.disposable_output.resolve()
    output.mkdir()
    (output / 'run.json').write_text(json.dumps({
        'mode': 'hand-written controls', 'tasks': list(CONTROLS),
        'fixture_source_sha256': run.sha(Path(__file__).with_name('fixtures.py')),
        'launcher_sha256': run.sha(launcher), 'runtime_identity': runtime.identity()[2:],
        'wasmtime_policy': runtime.POLICY,
    }, indent=2), encoding='utf-8')
    results = []
    for task in TASKS:
        if task[0] not in CONTROLS:
            continue
        result = run.execute(runtime, output, task, control_source=CONTROLS[task[0]])
        results.append(result)
        (output / 'results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
        print(json.dumps({k: v for k, v in result.items() if k != 'logs'}), flush=True)
    return 0 if len(results) == len(CONTROLS) and all(r['merge_ready'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
