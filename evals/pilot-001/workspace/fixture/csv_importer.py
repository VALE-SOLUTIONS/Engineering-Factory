import csv


def read_rows(source):
    records = csv.reader(source)
    if next(records, None) != ['id', 'label']:
        raise ValueError('expected header id,label')
    rows = []
    for record in records:
        rows.append(tuple(record))
    return rows
