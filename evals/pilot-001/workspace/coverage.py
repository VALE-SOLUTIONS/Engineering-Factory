import dis
import sys
import unittest

sys.path.insert(0, '/pilot/fixture')
from csv_importer import read_rows

code = read_rows.__code__
expected = {line for offset, line in dis.findlinestarts(code)
            if offset and line is not None and line != code.co_firstlineno}
seen = set()


def trace(frame, event, arg):
    if frame.f_code is not code:
        return None
    if event == 'line':
        seen.add(frame.f_lineno)
    return trace


suite = unittest.defaultTestLoader.loadTestsFromName('test_csv_importer')
sys.settrace(trace)
try:
    result = unittest.TextTestRunner(verbosity=2).run(suite)
finally:
    sys.settrace(None)
covered = expected & seen
print(f'read_rows executable body lines: {len(covered)}/{len(expected)}; missing={sorted(expected - covered)}')
raise SystemExit(0 if expected and expected <= seen and result.wasSuccessful() and result.testsRun == 6 else 1)
