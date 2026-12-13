import unittest
from main import inspect_paths

class Test(unittest.TestCase):
    def test_paths(self):
        self.assertEqual(len(inspect_paths([".", ".", "missing-xyz"])), 2)
