import unittest

from src.shorts_pipeline.research_briefs import make_brief, slug


class ResearchBriefTests(unittest.TestCase):
    def test_brief_is_never_auto_approved(self):
        brief = make_brief({
            "title": "New Ocean Discovery",
            "publisher": "Example",
            "url": "https://example.org/story",
            "summary": "A report summary.",
        })
        self.assertFalse(brief["approved_for_production"])
        self.assertEqual(brief["claims"], [])
        self.assertEqual(brief["status"], "RESEARCH_REQUIRED_NOT_FOR_PRODUCTION")

    def test_slug_is_safe(self):
        self.assertEqual(slug("New Ocean Discovery!"), "new-ocean-discovery")


if __name__ == "__main__":
    unittest.main()
