import csv
import unittest
from io import StringIO

from preflight import inspect


class Checks(unittest.TestCase):
    def test_quoted(self):
        self.assertEqual(inspect(StringIO('a,b\n1,"x,y"'))["issues"], 0)

    def test_header(self):
        self.assertEqual(inspect(StringIO("ID, id , "))["issues"], 2)

    def test_width(self):
        self.assertEqual(inspect(StringIO("a,b\n1\n2,3,4"))["issues"], 2)

    def test_limit(self):
        result = inspect(StringIO("a;b\n ; "), ";", limit=1)
        self.assertEqual((result["issues"], len(result["examples"])), (2, 1))

    def test_multiline(self):
        result = inspect(StringIO('a,b\n"x\ny",'))
        self.assertEqual(result["examples"], ["Line 3: blank value in column 2"])

    def test_empty(self):
        with self.assertRaises(ValueError):
            inspect(StringIO(""))

    def test_bad_quote(self):
        with self.assertRaises(csv.Error):
            inspect(StringIO('a\n"unfinished'))
