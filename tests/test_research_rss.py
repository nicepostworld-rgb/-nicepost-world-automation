import unittest

from src.shorts_pipeline.research_rss import clean


class ResearchRssTests(unittest.TestCase):
    def test_clean_removes_markup_and_collapses_whitespace(self):
        self.assertEqual(clean("<p>New  discovery</p>\n today"), "New discovery today")

    def test_clean_handles_empty_input(self):
        self.assertEqual(clean(""), "")


if __name__ == "__main__":
    unittest.main()
