import unittest
from modules.reporting.statistics import summarize
class Stats(unittest.TestCase):
 def test_misses(self):
    r=summarize({"samples_ns":[1,2,3,4],"deadline_ns":2})
    self.assertEqual((r["deadline_misses"],r["p99_ns"]),(2,4))
 def test_empty(self):
    with self.assertRaises(ValueError): summarize({"samples_ns":[],"deadline_ns":2})
