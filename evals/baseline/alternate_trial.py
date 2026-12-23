"""One-pass local Gemma comparison, by nonoverlapping task slice."""
import argparse
import importlib.util
import json
from pathlib import Path

import run
from fixtures import TASKS

MODEL = 'huihui_ai/gemma-4-abliterated:E4B-qat'
DIGEST = 'c8660c1a8bd9c91575303c04d51b60c9fe37950fd4d0c7e294344b34fe53e34b'
FIXTURES = '2b0620b1f381e358c3df3c1cf4ea67ad74ba189034f7cc01a49caf403a9083cd'
RUNTIME = ['3c117c3fa005bd5406b858203dcb7cd3efe0a6d793d586eb9598bd2072eafd83',
           '2b7e7e868a882c0ab926ff1c08ac0928c1185764267a56076588e6bdbac7c091']
TASK_IDS = ('002', '010')
REMAINING = ('003', '004', '005', '006', '007', '008', '009')
CAP = 1024


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('tested_pilot_launcher', type=Path)
    parser.add_argument('disposable_output', type=Path)
    parser.add_argument('--remaining', action='store_true', help='run 003–009 only (not 002 or 010)')
    args = parser.parse_args()
    task_ids = REMAINING if args.remaining else TASK_IDS
    launcher = args.tested_pilot_launcher.resolve()
    if run.sha(launcher) != run.LAUNCHER_DIGEST or run.sha(Path(__file__).with_name('fixtures.py')) != FIXTURES:
        raise SystemExit('Launcher or frozen fixture source differs from the earlier run')
    spec = importlib.util.spec_from_file_location('trusted_pilot_launcher', launcher)
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    if runtime.identity()[2:] != RUNTIME:
        raise SystemExit('Wasmtime executable or guest interpreter differs from the earlier run')
    tag = next((item for item in run.request('/api/tags')['models'] if item['name'] == MODEL), None)
    if not tag or tag['digest'] != DIGEST:
        raise SystemExit('The approved local trial model does not match the installed digest')
    output = args.disposable_output.resolve()
    output.mkdir()
    (output / 'run.json').write_text(json.dumps({'model': MODEL, 'model_digest': DIGEST,
        'ollama': run.request('/api/version'), 'num_predict': CAP, 'tasks': list(task_ids),
        'model_loaded_before_run': any(item.get('digest') == DIGEST for item in run.request('/api/ps')['models']),
        'fixture_source_sha256': FIXTURES, 'launcher_sha256': run.LAUNCHER_DIGEST,
        'runtime_identity': RUNTIME, 'wasmtime_policy': runtime.POLICY,
        'replay_mutant_and_reference': not args.remaining, 'replay_public_and_independent': args.remaining},
        indent=2), encoding='utf-8')
    tasks = [task for task in TASKS if task[0] in task_ids]
    if tuple(task[0] for task in tasks) != task_ids:
        raise SystemExit('Unexpected trial task order or IDs')
    results = []
    for task in tasks:
        row = run.execute(runtime, output, task, CAP, model=MODEL,
                          replay_mutant=not args.remaining, replay_public=args.remaining)
        results.append(row)
        (output / 'results.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
        print(json.dumps({k: v for k, v in row.items() if k != 'logs'}), flush=True)


if __name__ == '__main__':
    main()
