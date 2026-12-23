from io import StringIO
import unittest

from csv_importer import read_rows


class CsvImporterTests(unittest.TestCase):
    def test_short_row_is_rejected(self):
        with self.assertRaisesRegex(ValueError, r'^line 2: expected 2 fields, got 1$'):
            read_rows(StringIO('id,label\n7\n'))

    def test_wide_row_is_rejected(self):
        with self.assertRaisesRegex(ValueError, r'^line 2: expected 2 fields, got 3$'):
            read_rows(StringIO('id,label\n7,pear,extra\n'))

    def test_quoted_comma_and_empty_field_are_preserved(self):
        self.assertEqual(read_rows(StringIO('id,label\n7,"red, ripe"\n8,\n')),
                         [('7', 'red, ripe'), ('8', '')])

    def test_header_only(self):
        self.assertEqual(read_rows(StringIO('id,label\n')), [])

    def test_wrong_header_is_rejected(self):
        with self.assertRaisesRegex(ValueError, '^expected header id,label$'):
            read_rows(StringIO('label,id\npear,7\n'))

    def test_empty_input_is_rejected(self):
        with self.assertRaisesRegex(ValueError, '^expected header id,label$'):
            read_rows(StringIO(''))
