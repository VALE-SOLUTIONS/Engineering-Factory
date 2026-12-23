"""Post-run sanity controls for the frozen paired acceptance checks (no model)."""
import importlib.util
import json
from pathlib import Path

import run
from paired_cases import PAIRS

REFERENCES = {
    'P01': '''def page_count(total, size):
    if total < 0 or size <= 0:
        raise ValueError('invalid page dimensions')
    return -(-total // size)
''',
    'P02': '''def overlaps(a_start, a_end, b_start, b_end):
    if a_start > a_end or b_start > b_end:
        raise ValueError('reversed interval')
    return a_start < a_end and b_start < b_end and a_start < b_end and b_start < a_end
''',
    'P03': '''def unique_count(events):
    return len({item for item in events if item != ''})
''',
}


def main():
    import sys
    launcher, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    assert run.sha(launcher) == run.LAUNCHER_DIGEST
    spec = importlib.util.spec_from_file_location('trusted_pilot_launcher', launcher)
    runtime = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(runtime)
    run.request = lambda *a, **k: (_ for _ in ()).throw(RuntimeError('inference disabled'))
    out.mkdir()
    summary = []
    for task in PAIRS:
        row = run.execute(runtime, out, task, control_source=REFERENCES[task[0]], replay_public=True)
        summary.append({k: row[k] for k in ('task', 'correct', 'rollback', 'reapplied', 'merge_ready', 'wall_s')})
        print(json.dumps(summary[-1]), flush=True)
    (out / 'summary.json').write_text(json.dumps(summary, indent=2), encoding='utf-8')
    raise SystemExit(0 if all(r['merge_ready'] for r in summary) else 1)


if __name__ == '__main__':
    main()
