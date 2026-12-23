import sys
import unittest

sys.path.insert(0, '/pilot/fixture')
suite = unittest.defaultTestLoader.loadTestsFromName('test_csv_importer')
result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(0 if result.wasSuccessful() and result.testsRun == 6 else 1)
