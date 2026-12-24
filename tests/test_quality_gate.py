import unittest

from src.shorts_pipeline.quality_gate import validate_script


class QualityGateTests(unittest.TestCase):
    def valid_script(self):
        return {
            "title": "Why this matters",
            "language": "English",
            "target_seconds": 30,
            "narration": "This is a clear sample narration with enough words to check the basic script validation behavior and make sure our short form content has a sensible starting point for review.",
            "claims": [{"text": "A supported claim", "verified": True, "source_url": "https://example.org/report"}],
            "sources": [{"title": "Trusted source", "url": "https://example.org/report"}],
            "approved_for_production": True,
        }

    def test_valid_script_passes(self):
        self.assertTrue(validate_script(self.valid_script()).passed)

    def test_unverified_claim_fails(self):
        script = self.valid_script()
        script["claims"][0]["verified"] = False
        result = validate_script(script)
        self.assertFalse(result.passed)
        self.assertTrue(any("not marked verified" in error for error in result.errors))

    def test_missing_source_fails(self):
        script = self.valid_script()
        script["sources"] = []
        self.assertFalse(validate_script(script).passed)

    def test_unapproved_script_fails(self):
        script = self.valid_script()
        script["approved_for_production"] = False
        self.assertFalse(validate_script(script).passed)

    def test_invalid_source_url_fails(self):
        script = self.valid_script()
        script["sources"] = [{"title": "Bad source", "url": "javascript:alert(1)"}]
        self.assertFalse(validate_script(script).passed)

    def test_boolean_duration_is_rejected(self):
        script = self.valid_script()
        script["target_seconds"] = True
        self.assertFalse(validate_script(script).passed)

    def test_non_object_script_is_rejected(self):
        result = validate_script([])
        self.assertFalse(result.passed)
        self.assertIn("Script must be a JSON object.", result.errors)


if __name__ == "__main__":
    unittest.main()
