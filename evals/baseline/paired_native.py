"""Run one installed Hermes AIAgent turn, translating only its local wire protocol."""
import contextlib
import json
import os
from pathlib import Path
import site
import socket
import sys
import time
import uuid

import run


def main():
    envelope = json.load(sys.stdin)
    package, deps = map(Path, sys.argv[1:3])
    session = envelope.pop('session_id')
    preflight = envelope.pop('preflight', False)
    permit = False
    native_connect = socket.socket.connect
    native_connect_ex = socket.socket.connect_ex

    def allowed(address):
        return permit and address == ('127.0.0.1', 11434)

    def connect(sock, address):
        if not allowed(address):
            raise PermissionError('native evaluation socket is closed outside its one local request')
        return native_connect(sock, address)

    def connect_ex(sock, address):
        if not allowed(address):
            raise PermissionError('native evaluation socket is closed outside its one local request')
        return native_connect_ex(sock, address)

    socket.socket.connect = connect
    socket.socket.connect_ex = connect_ex
    site.addsitedir(str(deps))
    site.addsitedir(str(package.parent / 'venv' / 'Lib' / 'site-packages'))
    sys.path.insert(0, str(package))
    # Native-extension wheels must come from the staged copy: the installed directory denies DLL loads.
    # Importing them first pins sys.modules before Hermes startup reorders sys.path.
    import psutil, pydantic_core, yaml, charset_normalizer, markupsafe, multidict, frozenlist, yarl, propcache  # noqa: F401,E401
    for optional in ('jiter', 'rpds', 'wrapt', 'cryptography', 'cffi', 'msgpack', 'cbor2', 'primp', 'obstore',
                     'httptools', 'nacl', 'tornado', 'wcwidth', 'brotlicffi', 'numpy'):
        try:
            __import__(optional)
        except Exception:
            pass  # absent or not needed by this single-turn path; a required one fails later and stops the run
    for mod in (psutil, pydantic_core, __import__('jiter')):
        if Path(deps).resolve() not in Path(mod.__file__).resolve().parents:
            raise RuntimeError('native dependency did not load from the staged overlay')
    import httpx
    from openai import OpenAI
    from run_agent import AIAgent
    from hermes_constants import get_hermes_home
    import hermes_cli.left_core_migration as migration

    # The evaluator never installs migrated tools. No installed code/config is modified.
    migration.recover_at_startup = lambda: None
    if get_hermes_home().resolve() != Path(os.environ['HERMES_HOME']).resolve():
        raise RuntimeError('native session is not using its disposable home')

    attempts = 0
    measured = None
    telemetry = None
    user = envelope['messages'][1]['content']

    class PreflightIntercepted(BaseException):
        pass

    def transport(req):
        nonlocal attempts, measured, telemetry, permit
        if str(req.url) != 'http://127.0.0.1:11434/v1/chat/completions' or req.method != 'POST':
            return httpx.Response(403, json={'error': {'message': 'endpoint out of scope'}})
        body = json.loads(req.content)
        messages = body['messages']
        cap = body.get('max_tokens', body.get('max_completion_tokens'))
        if (attempts or body.get('tools') or body.get('stream') or cap != envelope['options']['num_predict']
                or body.get('model') != envelope['model'] or len(messages) != 2
                or [m['role'] for m in messages] != ['system', 'user']
                or messages[1]['content'].strip() != user.strip()
                or envelope['messages'][0]['content'] not in messages[0]['content']):
            print('Rejected native envelope:', {'tool_count': len(body.get('tools') or []),
                  'stream': body.get('stream'), 'cap': cap, 'roles': [m['role'] for m in messages],
                  'model_matches': body.get('model') == envelope['model'], 'second_request': bool(attempts)},
                  file=sys.stderr)
            return httpx.Response(403, json={'error': {'message': 'native harness policy rejected request'}})
        attempts += 1
        telemetry = {'native_system_chars': len(messages[0]['content']), 'native_system_sha256':
                     __import__('hashlib').sha256(messages[0]['content'].encode()).hexdigest(),
                     'native_request_cap': cap, 'native_tools_advertised': 0, 'session_id': session}
        if preflight:
            return httpx.Response(200, json={
                'id': 'chatcmpl-preflight', 'object': 'chat.completion', 'created': 0, 'model': envelope['model'],
                'choices': [{'index': 0, 'message': {'role': 'assistant', 'content': 'preflight'},
                             'finish_reason': 'stop'}],
                'usage': {'prompt_tokens': 0, 'completion_tokens': 0, 'total_tokens': 0}})
        permit = True
        endpoint_start = time.perf_counter()
        try:
            measured = run.request('/api/chat', {**envelope, 'messages': messages})
            telemetry['endpoint_wall_s'] = round(time.perf_counter() - endpoint_start, 3)
        finally:
            permit = False
        return httpx.Response(200, json={
            'id': 'chatcmpl-' + uuid.uuid4().hex, 'object': 'chat.completion', 'created': 0,
            'model': envelope['model'], 'choices': [{'index': 0, 'message': {
                'role': 'assistant', 'content': measured['message']['content']},
                'finish_reason': measured['done_reason']}],
            'usage': {'prompt_tokens': measured['prompt_eval_count'], 'completion_tokens': measured['eval_count'],
                      'total_tokens': measured['prompt_eval_count'] + measured['eval_count']}})

    class LocalOnlyAgent(AIAgent):
        def _create_openai_client(self, client_kwargs, **kwargs):
            return OpenAI(api_key='local-placeholder', base_url='http://127.0.0.1:11434/v1',
                          max_retries=0, http_client=httpx.Client(transport=httpx.MockTransport(transport),
                                                                trust_env=False))

    with contextlib.redirect_stdout(sys.stderr):
        agent = LocalOnlyAgent(base_url='http://127.0.0.1:11434/v1', provider='custom',
            api_mode='chat_completions', api_key='local-placeholder', model=envelope['model'],
            enabled_toolsets=[], max_iterations=1, max_tokens=envelope['options']['num_predict'],
            skip_context_files=True, skip_memory=True, skip_background_review=True, quiet_mode=True,
            fallback_model={}, cwd=os.getcwd(), session_id=session,
            ephemeral_system_prompt=envelope['messages'][0]['content'])
        if agent.tools:
            raise RuntimeError('native Hermes advertised tools; stop before inference')
        agent._disable_streaming = agent._disable_streaming_seed = True
        result = agent.run_conversation(user)
    if preflight:
        if attempts != 1 or telemetry is None:
            raise RuntimeError('native preflight did not produce exactly one request envelope')
        return {**telemetry, 'inference_calls': 0, 'native_api_mode': agent.api_mode}
    if attempts != 1 or measured is None or result.get('api_calls') != 1:
        raise RuntimeError('native request or single-turn accounting failed')
    return {**measured, 'message': {'content': result.get('final_response') or ''}, 'native': telemetry}


if __name__ == '__main__':
    print(json.dumps(main()))
