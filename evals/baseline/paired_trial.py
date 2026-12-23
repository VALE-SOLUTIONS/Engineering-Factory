"""Paired comparison: installed Hermes core vs. Factory one-pass orchestration."""
import argparse
import collections
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import uuid

import alternate_trial as pinned
from paired_cases import PAIRS
import run

HERE = Path(__file__).resolve().parent
ORDER = (('hermes', 'factory'), ('factory', 'hermes'), ('hermes', 'factory'))


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def native(args, home, envelope, preflight=False):
    home.mkdir()
    env = {k: os.environ[k] for k in ('SYSTEMROOT', 'WINDIR', 'COMSPEC') if k in os.environ}
    env.update(HERMES_HOME=str(home), HOME=str(home), USERPROFILE=str(home),
               APPDATA=str(home), LOCALAPPDATA=str(home), TEMP=str(home), TMP=str(home),
               PYTHONIOENCODING='utf-8', PYTHONDONTWRITEBYTECODE='1',
               HERMES_IGNORE_USER_CONFIG='1', HERMES_IGNORE_RULES='1')
    proc = subprocess.run([str(args.native_python), '-B', str(HERE / 'paired_native.py'),
                           str(args.hermes_source), str(args.dependencies)], input=json.dumps({**envelope,
                               'session_id': uuid.uuid4().hex, 'preflight': preflight}),
                          env=env, cwd=home, text=True, encoding='utf-8', capture_output=True, timeout=100)
    if proc.returncode:
        (home / 'worker-error.log').write_text(proc.stderr, encoding='utf-8')
        raise RuntimeError(f'native Hermes worker failed (exit {proc.returncode}); stop')
    return json.loads(proc.stdout.strip().splitlines()[-1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('launcher', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('native_python', type=Path)
    parser.add_argument('hermes_source', type=Path)
    parser.add_argument('dependencies', type=Path)
    parser.add_argument('--preflight', action='store_true', help='initialize native Hermes without inference')
    args = parser.parse_args()
    for name in ('launcher','output','native_python','hermes_source','dependencies'):
        setattr(args, name, getattr(args, name).resolve())
    if args.preflight:
        print(native(args, args.output, {'model': pinned.MODEL,
            'messages': [{'role': 'system', 'content': run.SYSTEM}, {'role': 'user', 'content': 'preflight'}],
            'options': {'num_predict': pinned.CAP}}, preflight=True))
        return
    if run.sha(args.launcher) != run.LAUNCHER_DIGEST:
        raise SystemExit('Launcher pin mismatch')
    spec = importlib.util.spec_from_file_location('trusted_pilot_launcher', args.launcher)
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    if runtime.identity()[2:] != pinned.RUNTIME:
        raise SystemExit('Runtime pins mismatch')
    live = run.request
    installed = next((m for m in live('/api/tags')['models'] if m['name'] == pinned.MODEL), None)
    if not installed or installed['digest'] != pinned.DIGEST:
        raise SystemExit('Model pin mismatch')
    out = args.output
    out.mkdir()
    freeze = {x[0]: {'requirement': digest(x[2]), 'baseline': digest(x[3]),
                     'public': digest(x[4]), 'independent': digest(x[5])} for x in PAIRS}
    metadata = {'model': pinned.MODEL, 'digest': pinned.DIGEST, 'ollama': live('/api/version'),
                'model_loaded_before_run': any(m.get('digest') == pinned.DIGEST for m in live('/api/ps')['models']),
                'num_predict': pinned.CAP, 'runtime_identity': pinned.RUNTIME, 'wasmtime_policy': runtime.POLICY,
                'order': ORDER, 'freeze': freeze, 'frozen_cases_sha256': run.sha(HERE/'paired_cases.py')}
    (out/'run.json').write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    rows = []
    user_prompt_hashes = collections.defaultdict(set)
    for task, order in zip(PAIRS, ORDER, strict=True):
        for place, workflow in enumerate(order, 1):
            t0 = time.perf_counter()
            parent = out / (task[0] + '-' + workflow)
            parent.mkdir()
            transport_meta = {}
            calls = 0
            resident = any(m.get('digest') == pinned.DIGEST for m in live('/api/ps')['models'])

            def request(path, payload=None):
                nonlocal calls
                if path != '/api/chat' or calls:
                    raise RuntimeError('attempted extra request in scored arm')
                calls += 1
                msgs = payload['messages']
                if task[5].strip() in msgs[1]['content'] or payload.get('tools'):
                    raise RuntimeError('oracle leak or tool request')
                user_prompt_hashes[task[0]].add(digest(msgs[1]['content']))
                if workflow == 'hermes':
                    result = native(args, parent/'native-session', payload)
                    transport_meta.update(result.pop('native'))
                    return result
                transport_meta.update(native_tools_advertised=0, native_request_cap=pinned.CAP,
                                      factory_system_chars=len(msgs[0]['content']), session_id=uuid.uuid4().hex)
                start = time.perf_counter()
                result = live(path, payload)
                transport_meta['endpoint_wall_s'] = round(time.perf_counter() - start, 3)
                return result

            run.request = request
            try:
                result = run.execute(runtime, parent, task, pinned.CAP, model=pinned.MODEL, replay_public=True)
            except Exception as exc:
                (out/'stopped.json').write_text(json.dumps({'task': task[0], 'workflow': workflow,
                    'request_attempted': calls, 'error_type': type(exc).__name__}), encoding='utf-8')
                raise
            finally:
                run.request = live
            result.update(workflow=workflow, order=place, end_to_end_s=round(time.perf_counter()-t0, 3),
                          endpoint_resident_before_arm=resident, user_approvals=0, user_corrections=0,
                          model_requests=calls, transport=transport_meta)
            rows.append(result)
            (out/'results.json').write_text(json.dumps(rows, indent=2), encoding='utf-8')
            print(json.dumps({k: v for k, v in result.items() if k != 'logs'}), flush=True)
        if len(user_prompt_hashes[task[0]]) != 1:
            raise RuntimeError('paired user prompts differ')
        a, b = [out/(task[0]+'-'+arm)/task[0] for arm in order]
        for name in ('SPEC.md', 'public.py', 'oracle.py'):
            assert run.sha(a/'workspace'/name) == run.sha(b/'workspace'/name)
        for root in (a, b):
            frozen = run.git(root, root/'workspace', 'show', 'baseline:fixture.py')
            assert frozen == task[3].strip()


if __name__ == '__main__':
    main()
