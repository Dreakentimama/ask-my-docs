import unittest
from pathlib import Path
from search import load, search

DOCS = load(Path(__file__).parent.parent / "fixtures" / "docs")

class SearchTest(unittest.TestCase):
    def test_cites_file_and_line(self):
        best = search("how many days of leave", DOCS)[0]
        self.assertEqual((best["file"], best["line"]), ("leave.md", 2))

    def test_no_match(self):
        self.assertEqual(search("parking", DOCS), [])
