from io import StringIO
import sys

sys.path.insert(0, '/pilot/fixture')
from csv_importer import read_rows


def expect_rows(name, text, expected):
    result = read_rows(StringIO(text))
    if not expected and not isinstance(result, list):
        raise AssertionError(f"{name}: expected [], got {result!r}")
    rows = list(result)
    for row in rows:
        if not (
            isinstance(row, tuple)
            and len(row) == 2
            and all(isinstance(field, str) for field in row)
        ):
            raise AssertionError(f"{name}: expected a pair of strings, got {row!r}")
    if rows != expected:
        raise AssertionError(f"{name}: expected {expected!r}, got {rows!r}")


def expect_error(name, text, expected):
    try:
        read_rows(StringIO(text))
    except ValueError as exc:
        if str(exc) != expected:
            raise AssertionError(f"{name}: expected {expected!r}, got {str(exc)!r}") from exc
    else:
        raise AssertionError(f"{name}: expected ValueError({expected!r})")


def main():
    expect_rows('header only', 'id,label\n', [])
    expect_rows(
        'quoted comma and multiline label',
        'id,label\n007,"north, west"\n008,"first\nsecond"\n',
        [('007', 'north, west'), ('008', 'first\nsecond')],
    )
    expect_rows('explicitly empty label', 'id,label\n009,\n', [('009', '')])
    expect_error(
        'missing field after a valid multiline record',
        'id,label\n010,"first\nsecond"\n011\n',
        'line 4: expected 2 fields, got 1',
    )
    expect_error(
        'extra field on a multiline record',
        'id,label\n012,valid\n014,also valid\n013,"first\nsecond",extra\n',
        'line 5: expected 2 fields, got 3',
    )
    print('PASS: all 5 CSV acceptance cases')


if __name__ == '__main__':
    main()
