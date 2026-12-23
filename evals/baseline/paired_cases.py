"""Paired synthetic cases; frozen before either workflow sees a task."""

PAIRS = (
    ('P01', 'pagination',
     'page_count(total, size) takes two integers. Require nonnegative total and positive size; reject invalid ranges with ValueError. Return the number of pages needed, counting any partially filled final page and returning zero for zero total. Work for large integers without floating point.',
     '''def page_count(total, size):
    if total < 0 or size <= 0:
        raise ValueError('invalid page dimensions')
    return total // size
''',
     '''assert page_count(6, 3) == 2
assert page_count(7, 3) == 3
''',
     '''assert page_count(0, 3) == 0
assert page_count(1, 3) == 1
assert page_count(10**30 + 1, 10) == 10**29 + 1
raises(ValueError, page_count, -1, 3)
raises(ValueError, page_count, 1, 0)
'''),
    ('P02', 'half-open overlap',
     'overlaps(a_start, a_end, b_start, b_end) returns a bool for overlap between integer half-open intervals [a_start, a_end) and [b_start, b_end). Touching and empty intervals do not overlap. If either start exceeds its end, raise ValueError, even if the other interval is empty.',
     '''def overlaps(a_start, a_end, b_start, b_end):
    if a_start > a_end or b_start > b_end:
        raise ValueError('reversed interval')
    return a_start <= b_end and b_start <= a_end
''',
     '''assert overlaps(1, 4, 2, 5) is True
assert overlaps(1, 2, 2, 4) is False
''',
     '''assert overlaps(3, 3, 0, 5) is False
assert overlaps(-8, -2, -4, -4) is False
assert overlaps(-7, -3, -4, 0) is True
assert overlaps(4, 7, 2, 4) is False
raises(ValueError, overlaps, 6, 3, 1, 1)
raises(ValueError, overlaps, 1, 1, 6, 3)
'''),
    ('P03', 'unique event count',
     'unique_count(events) returns the number of distinct nonempty string IDs in a list. IDs are case-sensitive, whitespace is significant, and the input must not be modified. Use only built-in types and the standard language, with no imports.',
     '''def unique_count(events):
    return len({item for item in events})
''',
     '''assert unique_count(['a', 'b', 'a']) == 2
assert unique_count(['a', '']) == 1
''',
     '''source = ['', 'X', 'x', ' ', 'X', '', 'x ']
assert unique_count(source) == 4
assert source == ['', 'X', 'x', ' ', 'X', '', 'x ']
assert unique_count(['', '']) == 0 and unique_count([]) == 0
'''),
)
