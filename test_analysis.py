import unittest
from analyze import number, summarize


class Tests(unittest.TestCase):
    def test_nonfinite(self):
        with self.assertRaises(ValueError):
            number("nan")

    def test_missing(self):
        self.assertEqual(summarize(dict(enumerate([("A",0),("A",2),("A","NA"),("B",3),("B",5)]))), (3,2,2,1,0))

    def test_sparse(self):
        with self.assertRaises(ValueError):
            summarize({1: ("A", 2)})
