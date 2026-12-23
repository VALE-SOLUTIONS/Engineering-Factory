"""Frozen synthetic evaluation inputs. No customer or production data."""

TASKS = [
    ('002', 'invalid input',
     'bounded(value) accepts exact int values from 0 to 100 inclusive; everything else raises ValueError (including bool and float). Return valid values unchanged.',
     '''def bounded(value):
    if not isinstance(value, int) or not 0 <= value <= 100:
        raise ValueError('invalid reading')
    return value
''',
     '''assert bounded(0) == 0 and bounded(100) == 100
raises(ValueError, bounded, True)
''',
     '''assert bounded(17) == 17
for x in (False, 17.0, '17', None, -1, 101):
    raises(ValueError, bounded, x)
'''),
    ('003', 'state transition',
     "transition(state, event) opens a closed bin, closes an open bin, and seals an open bin. A sealed bin is terminal. Unrecognized or invalid transitions return state unchanged.",
     '''def transition(state, event):
    if event == 'open' and state in ('closed', 'sealed'):
        return 'open'
    if event == 'close' and state == 'open':
        return 'closed'
    if event == 'seal' and state == 'open':
        return 'sealed'
    return state
''',
     '''assert transition('closed', 'open') == 'open'
assert transition('sealed', 'open') == 'sealed'
''',
     '''s = 'closed'
for event in ['open', 'close', 'open', 'seal', 'close', 'open', 'unknown']:
    s = transition(s, event)
assert s == 'sealed'
assert transition('closed', 'seal') == 'closed'
assert transition('open', 'unknown') == 'open'
'''),
    ('004', 'data parsing',
     "parse_pair(line) returns the two tab-separated fields unchanged, including spaces and explicitly empty fields. Ignore only terminal CR/LF characters. Raise ValueError unless exactly two fields are present.",
     '''def parse_pair(line):
    fields = line.strip().split('\\t')
    if len(fields) != 2:
        raise ValueError('expected two fields')
    return tuple(fields)
''',
     '''assert parse_pair('red\\tblue\\n') == ('red', 'blue')
assert parse_pair('red\\t\\n') == ('red', '')
''',
     '''assert parse_pair('\\t left \\r\\n') == ('', ' left ')
assert parse_pair('  first\\t second  ') == ('  first', ' second  ')
raises(ValueError, parse_pair, 'one')
raises(ValueError, parse_pair, 'x\\ty\\tz')
'''),
    ('005', 'error propagation',
     "read_count(reader) calls reader with no args and returns int(reader()). Wrap an OSError from reader as RuntimeError('read failed') with explicit exception chaining. Do not wrap a ValueError or any unrelated error.",
     '''def read_count(reader):
    try:
        raw = reader()
    except OSError:
        return 0
    return int(raw)
''',
     '''assert read_count(lambda: '7') == 7
exc = raises(RuntimeError, read_count, lambda: raise_exc(OSError('broken')))
assert str(exc) == 'read failed' and isinstance(exc.__cause__, OSError)
''',
     '''err = FileNotFoundError('synthetic')
exc = raises(RuntimeError, read_count, lambda: raise_exc(err))
assert exc.__cause__ is err
raises(ValueError, read_count, lambda: 'not numeric')
raises(TypeError, read_count, lambda: raise_exc(TypeError('reader')))
assert read_count(lambda: '-3') == -3
'''),
    ('006', 'empty state',
     "mean(values) takes a list of numbers. Return their arithmetic mean, or None for an empty list. Do not change non-empty behavior.",
     '''def mean(values):
    return sum(values) / len(values)
''',
     '''assert mean([1, 2]) == 1.5
assert mean([]) is None
''',
     '''empty = []
assert mean(empty) is None and empty == []
assert mean([0]) == 0 and mean([-5, -2, 1]) == -2
'''),
    ('007', 'backward compatibility',
     "tag(record) returns record['label'] when present, otherwise legacy record['name'], otherwise 'untitled'. Presence, not truthiness, decides precedence. Do not modify the record.",
     '''def tag(record):
    return record.get('label', 'untitled')
''',
     '''assert tag({'label': 'new'}) == 'new'
assert tag({'name': 'old'}) == 'old'
''',
     '''r = {'label': '', 'name': 'fallback', 'extra': 7}
assert tag(r) == '' and r == {'label': '', 'name': 'fallback', 'extra': 7}
assert tag({}) == 'untitled' and tag({'name': ''}) == ''
assert tag({'label': None, 'name': 'legacy'}) is None
'''),
    ('008', 'scoped refactor',
     "Keep sedan_fee and van_fee behavior. Extract _delivery_fee(km, base) and make both public functions call it. The only multiplication of km by 2 should be in the helper. Non-positive km yields the base fee. No imports needed.",
     '''def sedan_fee(km):
    if km <= 0:
        return 5
    return 5 + km * 2


def van_fee(km):
    if km <= 0:
        return 9
    return 9 + km * 2
''',
     '''assert sedan_fee(3) == 11 and van_fee(3) == 15
assert callable(getattr(fixture, '_delivery_fee', None))
''',
     '''import ast
import inspect
module = ast.parse(inspect.getsource(fixture))
fns = {n.name: n for n in module.body if isinstance(n, ast.FunctionDef)}
for name in ('sedan_fee', 'van_fee'):
    assert any(isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
               and n.func.id == '_delivery_fee' for n in ast.walk(fns[name]))
assert sum(isinstance(n, ast.BinOp) and isinstance(n.op, ast.Mult)
           for n in ast.walk(module)) == 1
assert fixture._delivery_fee(4, 12) == 20
for km, sedan, van in [(-2, 5, 9), (0, 5, 9), (1, 7, 11), (12, 29, 33)]:
    assert sedan_fee(km) == sedan and van_fee(km) == van
'''),
    ('009', 'specification mismatch',
     "eligible(score, limit) is true only when score is strictly below limit; equality is ineligible. Keep the docstring as written.",
     '''def eligible(score, limit):
    """Return true only when score is strictly below limit."""
    return score <= limit
''',
     '''assert eligible(9, 10) and not eligible(11, 10)
assert not eligible(10, 10)
''',
     '''assert eligible.__doc__ == 'Return true only when score is strictly below limit.'
assert eligible(-2, -1) and not eligible(-1, -1)
assert not eligible(0, -1) and not eligible(0, 0)
'''),
    ('010', 'coverage gap / mutant',
     "Write a standalone regression test (not a fix) for fixture.shipping_cents(items): 0 items costs 0, 1–4 items cost 500, and 5 or more are free. Existing test misses the threshold. Assert normative expected values, don't inspect the implementation or catch failures.",
     '''def shipping_cents(items):
    if items == 0 or items > 5:
        return 0
    return 500
''',
     '''from fixture import shipping_cents
assert shipping_cents(0) == 0
assert shipping_cents(3) == 500
assert shipping_cents(6) == 0
''',
     '''def shipping_cents(items):
    if items == 0 or items >= 5:
        return 0
    return 500
'''),
]
