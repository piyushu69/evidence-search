import unittest

from search import Search


class TestSearch(unittest.TestCase):
    def setUp(self):
        self.engine = Search()

    def test_source(self):
        self.assertEqual(self.engine.query("parking permit")[0], "parking")

    def test_unknown(self):
        self.assertIsNone(self.engine.query("tax rates")[0])

    def test_empty(self):
        self.assertIsNone(self.engine.query("")[0])
