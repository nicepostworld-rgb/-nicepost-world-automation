import unittest

from src.shorts_pipeline.draft_scripts import build_draft


class DraftScriptTests(unittest.TestCase):
    def test_draft_never_auto_approves_or_invents_claims(self):
        draft = build_draft({
            "title": "A new ocean discovery",
            "source_publisher": "Example Science",
            "source_url": "https://example.com/story",
            "source_summary": "Researchers report a new observation.",
        })
        self.assertFalse(draft["approved_for_production"])
        self.assertFalse(draft["publishable"])
        self.assertEqual(draft["claims"], [])
        self.assertTrue(draft["blocking_reasons"])
        self.assertIn("Researchers report a new observation.", draft["scenes"][1]["text"])

    def test_missing_summary_is_explicit(self):
        draft = build_draft({"title": "Unknown", "source_publisher": "Example"})
        self.assertIn("summary is missing", draft["scenes"][1]["text"])
        self.assertEqual(draft["sources"], [])


if __name__ == "__main__":
    unittest.main()
