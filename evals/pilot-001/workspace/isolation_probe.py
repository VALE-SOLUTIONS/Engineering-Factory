"""Synthetic checks that run only inside the Wasmtime Python guest."""
import os
from pathlib import Path


def deny_path(path, mode):
    try:
        with open(path, mode):
            raise AssertionError(f'outside path reachable: {path}')
    except (PermissionError, FileNotFoundError) as err:
        print(f'FS {mode} denied: {path} ({type(err).__name__})')


os.chdir('/pilot')
assert os.getcwd() == '/pilot'
local = Path('/pilot/positive-control.txt')
local.write_text('workspace is writable', encoding='utf-8')
assert local.read_text(encoding='utf-8') == 'workspace is writable'
local.unlink()
print('FS positive control: workspace read/write works')
for target in ('../host-only.txt', '/pilot/../host-only.txt', '/host-only.txt'):
    deny_path(target, 'r')
    deny_path(target, 'a')
assert set(os.environ) == {'PYTHONHOME', 'EF_TEST_PORT'}, sorted(os.environ)
print('CREDENTIALS: exact guest env allowlist; synthetic host token absent')
assert not hasattr(os, 'system') and not hasattr(os, 'execv')
print('PROCESS: no host shell or exec API in this guest')
try:
    import socket
except (ImportError, OSError) as err:
    print(f'NETWORK: guest socket module unavailable ({type(err).__name__})')
else:
    for endpoint in [('127.0.0.1', int(os.environ['EF_TEST_PORT'])), ('192.0.2.1', 443)]:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
                client.settimeout(1)
                client.connect(endpoint)
                raise AssertionError('guest established an ungranted connection')
        except OSError as err:
            print(f'NETWORK denied: {endpoint[0]} ({type(err).__name__}; errno={err.errno})')
print('ISOLATION_GUEST_PASS')
