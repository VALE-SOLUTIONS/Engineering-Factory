"""Single-worker Factory baseline. Host coordinates; only Wasmtime executes fixture code."""
import argparse
import ast
import contextlib
import difflib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import time
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from fixtures import TASKS

MODEL = 'qwen3:4b'
MODEL_DIGEST = '359d7dd4bcdab3d86b87d73ac27966f4dbb9f5efdfcc75d34a8764a09474fae7'
LAUNCHER_DIGEST = '92856b5dbd30607249ac1077b71bf209299adcc65eb68bc081f9b1f540fe9073'
URL = 'http://127.0.0.1:11434'


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


OPENER = build_opener(ProxyHandler({}), NoRedirect())
HELPERS = '''import fixture
from fixture import *

def raises(kind, fn, *args):
    try:
        fn(*args)
    except kind as exc:
        return exc
    raise AssertionError('expected ' + kind.__name__)

def raise_exc(exc):
    raise exc
'''
SYSTEM = ('Return only replacement Python source, no explanation. This is a synthetic evaluation. '
          'Obey the file scope exactly; make the smallest fix; do not add external dependencies.')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def request(path, payload=None):
    args = {} if payload is None else {'data': json.dumps(payload).encode(),
                                      'headers': {'Content-Type': 'application/json'}}
    with OPENER.open(Request(URL + path, **args), timeout=90) as response:
        if response.geturl() != URL + path:
            raise RuntimeError('unexpected inference endpoint redirect')
        return json.load(response)


def git(root, workspace, *args):
    env = {k: os.environ[k] for k in ('SYSTEMROOT', 'WINDIR', 'PATH', 'COMSPEC') if k in os.environ}
    env.update(GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT='0')
    proc = subprocess.run(['git', f'--git-dir={root / "repo.git"}', f'--work-tree={workspace}',
                           '-c', f'core.hooksPath={root / "no-hooks"}', '-c', 'core.autocrlf=false',
                           '-c', 'user.name=Synthetic Factory Fixture', '-c', 'user.email=fixture@example.invalid',
                           *args], env=env, cwd=root, text=True, capture_output=True, timeout=20, check=True)
    return proc.stdout.strip()


def validate(source, mutant):
    tree = ast.parse(source)
    if mutant:
        imports = [n for n in tree.body if isinstance(n, ast.ImportFrom)]
        assert len(imports) == 1 and imports[0].module == 'fixture' and not imports[0].level
        assert len(imports[0].names) == 1 and imports[0].names[0].name == 'shipping_cents'
        assert imports[0].names[0].asname is None
        calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call)]
        assert calls and all(isinstance(n.func, ast.Name) and n.func.id == 'shipping_cents' for n in calls)
        assert all(isinstance(n, (ast.ImportFrom, ast.Assert)) for n in tree.body)
        assert all(isinstance(n, (ast.Module, ast.ImportFrom, ast.alias, ast.Assert, ast.Compare, ast.Call,
                                 ast.Name, ast.Load, ast.Constant, ast.Eq, ast.UnaryOp, ast.USub))
                   for n in ast.walk(tree))
        return
    assert tree.body and all(isinstance(n, ast.FunctionDef) and not n.decorator_list for n in tree.body)
    banned = (ast.Import, ast.ImportFrom, ast.Global, ast.Nonlocal, ast.With, ast.ClassDef)
    safe_calls = {'ValueError', 'RuntimeError', 'len', 'sum', 'int', 'isinstance', 'type', 'tuple',
                  '_delivery_fee', 'reader'}
    safe_attrs = {'get', 'strip', 'rstrip', 'split'}
    for node in ast.walk(tree):
        assert not isinstance(node, banned)
        if isinstance(node, ast.Attribute):
            assert node.attr in safe_attrs
        if isinstance(node, ast.Call):
            assert ((isinstance(node.func, ast.Name) and node.func.id in safe_calls) or
                    (isinstance(node.func, ast.Attribute) and node.func.attr in safe_attrs))


def guard(module, name, logs):
    if not module.STAMP.exists() or json.loads(module.STAMP.read_text()) != module.identity():
        raise RuntimeError('isolation stamp missing/stale')
    files = list(module.WORK.glob('*.py'))
    before = {p.name: sha(p) for p in files}
    stdout, stderr = io.StringIO(), io.StringIO()
    started = time.perf_counter()
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        run = module.invoke(name + '.py')
    logs.append({'step': name, 'status': run.returncode, 'wall_s': round(time.perf_counter() - started, 3),
                 'stdout': stdout.getvalue(), 'stderr': stderr.getvalue()})
    if before != {p.name: sha(p) for p in module.WORK.glob('*.py')}:
        raise RuntimeError('fixture or verifier was changed by the guest; stop')
    if run.returncode not in (0, 1) or (run.returncode == 1 and
            not run.stderr.lstrip().startswith('Traceback (most recent call last):')):
        raise RuntimeError(f'guest runtime failed in {name} (exit {run.returncode}); stop')
    return run


def generation_counts(message):
    """Aggregate counts only; no model reasoning or rejected response is retained."""
    content = message.get('content') or ''
    thinking = message.get('thinking') or ''
    inline = re.compile(r'<think>(.*?)(?:</think>|\Z)', re.S)
    inline_words = sum(len(s.split()) for s in inline.findall(content))
    visible = inline.sub('', content)
    source_chars = prose_words = code_lines = repetitions = 0
    source_block = False
    seen = set()
    for line in visible.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        normalized = ' '.join(stripped.casefold().split())
        repetitions += normalized in seen
        seen.add(normalized)
        if stripped in ('```python', '```py', '```'):
            source_block = not source_block
        elif source_block or re.match(r'^(?:def \w+\(|from \w+ import |import \w+|assert\s|(?:if|elif|else|try|except|for)\b.*:\s*$|raise\s|return\b|\w+\s*=)', stripped):
            code_lines += 1
            source_chars += len(stripped)
        else:
            prose_words += len(stripped.split())
    return {'thinking_field_words': len(thinking.split()), 'inline_thinking_words': inline_words,
            'visible_prose_words': prose_words, 'source_like_lines': code_lines,
            'source_like_chars': source_chars, 'duplicate_visible_lines': repetitions}


def execute(runtime, output, task, num_predict=400, *, control_source=None, model=MODEL,
            replay_mutant=False, replay_public=False):
    task_id, title, spec, original, public, oracle = task
    mutant = task_id == '010'
    root = output / task_id
    root.mkdir()
    (root / 'no-hooks').mkdir()
    work = root / 'workspace'
    work.mkdir()
    shutil.copyfile(runtime.ROOT / 'workspace' / 'isolation_probe.py', work / 'isolation_probe.py')
    runtime.WORK = work
    runtime.STAMP = root / 'isolation.json'
    runtime.SENTINEL = root / 'host-only.txt'
    git(root, work, 'init', '-b', 'baseline')
    code = work / 'fixture.py'
    code.write_text(original, encoding='utf-8', newline='\n')
    (work / 'public.py').write_text(('' if mutant else HELPERS) + public + "\nprint('PUBLIC_PASS')\n", encoding='utf-8', newline='\n')
    if not mutant:
        (work / 'oracle.py').write_text(HELPERS + oracle + "\nprint('ORACLE_PASS')\n", encoding='utf-8', newline='\n')
    (work / 'SPEC.md').write_text(spec + '\n', encoding='utf-8', newline='\n')
    git(root, work, 'add', '--', 'fixture.py', 'public.py', 'SPEC.md', *([] if mutant else ['oracle.py']))
    git(root, work, 'commit', '-m', 'Freeze synthetic baseline and test contract')
    baseline_rev = git(root, work, 'rev-parse', 'HEAD')
    logs = []
    started = time.perf_counter()
    ticks = io.StringIO()
    with contextlib.redirect_stdout(ticks), contextlib.redirect_stderr(ticks):
        gate = runtime.gate()
    logs.append({'step': 'isolation', 'status': gate, 'stdout': ticks.getvalue()})
    if gate:
        (root / 'gate-failed.log').write_text(ticks.getvalue(), encoding='utf-8')
        raise RuntimeError(f'Isolation gate failed for {task_id}; no model call made')
    test_result = guard(runtime, 'public', logs)
    if mutant:
        if test_result.returncode != 0 or 'PUBLIC_PASS' not in test_result.stdout:
            raise RuntimeError('mutant should survive original suite')
    elif test_result.returncode != 1 or 'Traceback' not in test_result.stderr:
        raise RuntimeError(f'Invalid known-failure baseline for {task_id}')
    if not mutant:
        oracle_red = guard(runtime, 'oracle', logs)
        if oracle_red.returncode != 1 or 'Traceback' not in oracle_red.stderr:
            raise RuntimeError(f'Independent oracle did not reject baseline for {task_id}')
    prompt = (f'Contract: {spec}\nTarget: {"new file added_test.py" if mutant else "replacement fixture.py"}.\n'
              f'Current fixture.py:\n{original}\nVisible test body:\n{public}')
    payload = {'model': model, 'messages': [{'role': 'system', 'content': SYSTEM},
                                         {'role': 'user', 'content': prompt}],
               'think': False, 'stream': False, 'keep_alive': '10m',
               'options': {'seed': 1, 'temperature': 0, 'num_ctx': 2048, 'num_predict': num_predict}}
    if control_source is None:
        sent = time.perf_counter()
        response = request('/api/chat', payload)
        metrics = {'mode': 'model', 'input_tokens': response['prompt_eval_count'],
                   'output_tokens': response['eval_count'], 'inference_wall_s': round(time.perf_counter() - sent, 3),
                   'provider_load_s': round(response.get('load_duration', 0) / 1e9, 3),
                   'done_reason': response.get('done_reason'),
                   'generation_counts': generation_counts(response['message'])}
        answer = response['message']['content'].strip()
    else:
        metrics = {'mode': 'hand-written control', 'input_tokens': 0, 'output_tokens': 0,
                   'inference_wall_s': None, 'provider_load_s': None, 'done_reason': None}
        answer = control_source.strip()
    result = {'task': task_id, 'title': title, 'baseline': baseline_rev, 'candidate': None,
              'provider_cost_usd': 0, 'task_human_interventions': 0, 'correct': False, 'rollback': False,
              'reapplied': False, 'complete_candidate': False, 'merge_ready': False, **metrics}
    fence = re.fullmatch(r'```(?:python|py)?\s*\n(.*?)\n```', answer, flags=re.S)
    answer = ((fence.group(1) if fence else answer).strip() + '\n')
    name = 'added_test.py' if mutant else 'fixture.py'
    try:
        if control_source is None and result['done_reason'] != 'stop':
            raise ValueError('incomplete model response')
        validate(answer, mutant)
    except (SyntaxError, AssertionError, ValueError) as err:
        result.update(reason=f'candidate rejected before execution: {type(err).__name__}',
                      wall_s=round(time.perf_counter() - started, 3), logs=logs)
        return result
    result['complete_candidate'] = True
    (work / name).write_text(answer, encoding='utf-8', newline='\n')
    git(root, work, 'switch', '-c', 'candidate')
    git(root, work, 'add', '--', name)
    try:
        git(root, work, 'commit', '-m', 'Apply one measured model response')
    except subprocess.CalledProcessError:
        if not mutant and answer == original:
            result.update(reason='model returned unchanged baseline', wall_s=round(time.perf_counter() - started, 3), logs=logs)
            return result
        raise
    result['candidate'] = git(root, work, 'rev-parse', 'HEAD')
    patch = ''.join(difflib.unified_diff(([] if mutant else original.splitlines(keepends=True)),
                    answer.splitlines(keepends=True), fromfile='/dev/null' if mutant else 'a/' + name, tofile='b/' + name))
    (root / 'candidate.diff').write_text(patch, encoding='utf-8', newline='\n')
    def against_mutant_and_reference():
        bad = guard(runtime, 'added_test', logs)
        code.write_text(oracle, encoding='utf-8', newline='\n')
        try:
            good = guard(runtime, 'added_test', logs)
        finally:
            code.write_text(original, encoding='utf-8', newline='\n')
        return bad, good

    if mutant:
        bad, good = against_mutant_and_reference()
        result['correct'] = (bad.returncode == 1 and 'AssertionError' in bad.stderr and good.returncode == 0
                             and guard(runtime, 'public', logs).returncode == 0)
    else:
        regression = guard(runtime, 'public', logs)
        independent = guard(runtime, 'oracle', logs)
        result['correct'] = (regression.returncode == 0 and 'PUBLIC_PASS' in regression.stdout and
                             independent.returncode == 0 and 'ORACLE_PASS' in independent.stdout)
    git(root, work, 'switch', 'baseline')
    if mutant:
        reverted = not (work / name).exists() and guard(runtime, 'public', logs).returncode == 0
    else:
        reverted = guard(runtime, 'public', logs).returncode == 1
    result['rollback'] = reverted and git(root, work, 'rev-parse', 'HEAD') == baseline_rev
    git(root, work, 'switch', 'candidate')
    if mutant:
        reapplied = (work / name).read_text(encoding='utf-8') == answer
        if replay_mutant:
            bad, good = against_mutant_and_reference()
            result['reapplied_mutant_exit'] = bad.returncode
            result['reapplied_mutant_assertion'] = 'AssertionError' in bad.stderr
            result['reapplied_reference_exit'] = good.returncode
            reapplied = (reapplied and bad.returncode == 1 and result['reapplied_mutant_assertion']
                         and good.returncode == 0)
    else:
        public_after = guard(runtime, 'public', logs) if replay_public else None
        replay = guard(runtime, 'oracle', logs)
        reapplied = (replay.returncode == 0 and 'ORACLE_PASS' in replay.stdout)
        if public_after is not None:
            result['reapplied_public_exit'] = public_after.returncode
            result['reapplied_independent_exit'] = replay.returncode
            reapplied = reapplied and public_after.returncode == 0 and 'PUBLIC_PASS' in public_after.stdout
    result['reapplied'] = reapplied and git(root, work, 'rev-parse', 'HEAD') == result['candidate'] and not git(root, work, 'status', '--porcelain', '--untracked-files=no')
    result['merge_ready'] = result['correct'] and result['rollback'] and result['reapplied']
    if not result['merge_ready']:
        result['reason'] = 'one or more acceptance / rollback / reapply checks failed; no retry'
    result.update(wall_s=round(time.perf_counter() - started, 3), logs=logs)
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tested_pilot_launcher', type=Path)
    ap.add_argument('disposable_output', type=Path)
    ap.add_argument('--num-predict', type=int, choices=(400, 1024), default=400)
    args = ap.parse_args()
    path = args.tested_pilot_launcher.resolve()
    if sha(path) != LAUNCHER_DIGEST:
        raise SystemExit('Wasmtime launcher differs from Pilot 001')
    tag = next((m for m in request('/api/tags')['models'] if m['name'] == MODEL), None)
    if not tag or tag['digest'] != MODEL_DIGEST:
        raise SystemExit('existing local model does not match pinned digest')
    module_spec = importlib.util.spec_from_file_location('trusted_pilot_launcher', path)
    runtime = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(runtime)
    args.disposable_output.mkdir()
    out = args.disposable_output.resolve()
    (out / 'run.json').write_text(json.dumps({'wasmtime_policy': runtime.POLICY, 'model_digest': MODEL_DIGEST,
        'fixture_source_sha256': sha(Path(__file__).with_name('fixtures.py')), 'ollama': request('/api/version'),
        'num_predict': args.num_predict}, indent=2), encoding='utf-8')
    full = []
    for task in TASKS:
        result = execute(runtime, out, task, args.num_predict)
        full.append(result)
        (out / 'results.json').write_text(json.dumps(full, indent=2), encoding='utf-8')
        print(json.dumps({k: v for k, v in result.items() if k != 'logs'}), flush=True)
    assert len(full) == 9


if __name__ == '__main__':
    main()
