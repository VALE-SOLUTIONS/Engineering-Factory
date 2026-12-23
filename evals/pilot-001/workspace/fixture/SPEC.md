# Synthetic CSV importer

`csv_importer.read_rows(source)` accepts a text stream. The parsed header must be exactly `id,label` (two fields); missing or wrong headers raise `ValueError('expected header id,label')`.

Return data rows in order as `(id, label)` string tuples. Quoted commas and multiline fields use standard Python CSV parsing; an explicitly empty label is valid. A header-only file yields an empty list. Any data record not containing exactly two parsed fields raises `ValueError('line N: expected 2 fields, got K')`, with N the physical ending line (CSV reader line number) and K the parsed field count. No partial results are returned on malformed input. Malformed quote semantics beyond Python's default CSV parser and I/O errors are outside this fixture's contract.
