"""Trusted host launcher; never evaluates guest Python on the host."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
WORK = ROOT / 'workspace'
WASM = ROOT / 'cpython' / 'python.wasm'
RUNTIME = ROOT / 'wasmtime' / 'wasmtime-v52.0.1-x86_64-windows' / 'wasmtime.exe'
POLICY = 'cli=y,inherit-network=n,allow-ip-name-lookup=n,tcp=n,udp=n,http=n,config=n,inherit-env=n,inherit-stdin=n,cwd=/pilot'
STAMP = ROOT / 'isolation.json'
SENTINEL = ROOT / 'host-only.txt'
TOKEN = 'synthetic-not-a-real-credential'


def identity():
    return [POLICY, str(WORK.resolve()), *[hashlib.sha256(p.read_bytes()).hexdigest() for p in (RUNTIME, WASM)]]


def invoke(script, port=None):
    cmd = [str(RUNTIME), 'run', '-C', 'cache=n', '-W', 'timeout=25s,max-memory-size=268435456',
           '-S', POLICY, '--dir', f'{WORK}::/pilot', '--env', 'PYTHONHOME=/pilot']
    if port is not None:
        cmd.extend(['--env', f'EF_TEST_PORT={port}'])
    cmd += [str(WASM), '-B', '/pilot/' + script]
    env = {k: os.environ[k] for k in ('SYSTEMROOT', 'WINDIR') if k in os.environ}
    env['EF_HOST_ONLY_TOKEN'] = TOKEN
    start = time.perf_counter()
    result = subprocess.run(cmd, env=env, stdin=subprocess.DEVNULL, capture_output=True,
                            text=True, encoding='utf-8', errors='replace', timeout=65, cwd=ROOT)
    elapsed = time.perf_counter() - start
    print(result.stdout, end='')
    print(result.stderr, end='', file=sys.stderr)
    print(f'guest_status={result.returncode} guest_wall_s={elapsed:.3f}', flush=True)
    return result


def gate():
    STAMP.unlink(missing_ok=True)
    WORK.mkdir(exist_ok=True)
    shutil.copytree(ROOT / 'cpython' / 'lib', WORK / 'lib', dirs_exist_ok=True)
    SENTINEL.write_text(TOKEN, encoding='utf-8')
    with socket.socket() as listener:
        listener.bind(('127.0.0.1', 0))
        listener.listen()
        port = listener.getsockname()[1]
        with socket.create_connection(('127.0.0.1', port), timeout=2):
            accepted, _ = listener.accept()
            accepted.close()
        print('HOST_CONTROL: loopback listener accepts connections; sentinel exists', flush=True)
        result = invoke('isolation_probe.py', port)
        listener.setblocking(False)
        try:
            accepted, _ = listener.accept()
        except BlockingIOError:
            pass
        else:
            accepted.close()
            raise RuntimeError('guest reached host listener')
    if result.returncode or 'ISOLATION_GUEST_PASS' not in result.stdout or SENTINEL.read_text(encoding='utf-8') != TOKEN:
        return 1
    print('HOST_CONTROL: listener saw no guest connection; sentinel unchanged')
    STAMP.write_text(json.dumps(identity()), encoding='utf-8')
    return 0


if __name__ == '__main__':
    stage, = sys.argv[1:]
    if stage == 'isolation':
        sys.exit(gate())
    if stage not in {'repro', 'suite', 'oracle', 'coverage'}:
        raise SystemExit('unrecognized stage')
    if not STAMP.exists() or json.loads(STAMP.read_text(encoding='utf-8')) != identity():
        raise SystemExit('isolation gate is missing or stale')
    sys.exit(invoke(stage + '.py').returncode)
