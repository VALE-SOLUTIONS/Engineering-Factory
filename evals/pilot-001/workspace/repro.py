import sys
import unittest

sys.path.insert(0, '/pilot/fixture')
from test_csv_importer import CsvImporterTests

result = unittest.TextTestRunner(verbosity=2).run(
    unittest.TestSuite([CsvImporterTests('test_short_row_is_rejected')]))
raise SystemExit(0 if result.wasSuccessful() else 1)
