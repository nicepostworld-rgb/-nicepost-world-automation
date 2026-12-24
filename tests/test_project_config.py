import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ProjectConfigTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config = json.loads(
            (ROOT / "config" / "project.json").read_text(encoding="utf-8")
        )

    def test_brand_promise(self):
        self.assertEqual(
            self.config["brand"]["promise"],
            "Discover Something New Every Day",
        )

    def test_shorts_only_scope(self):
        self.assertEqual(self.config["scope"]["priority"], "shorts_only")
        self.assertEqual(
            set(self.config["scope"]["platforms"]),
            {
                "youtube_shorts",
                "instagram_reels",
                "tiktok",
                "facebook_reels",
                "threads",
                "x",
            },
        )

    def test_publisher_routes_cover_all_platforms(self):
        routes = self.config["publishing"]["routes"]
        self.assertEqual(
            set(routes["metricool"]),
            {"youtube_shorts", "instagram_reels", "tiktok"},
        )
        self.assertEqual(set(routes["buffer"]), {"facebook_reels", "threads", "x"})
        self.assertEqual(
            set(routes["metricool"]) | set(routes["buffer"]),
            set(self.config["scope"]["platforms"]),
        )

    def test_crosspost_policy_separates_video_and_text_derivatives(self):
        policy = self.config["publishing"]["crosspost_policy"]
        self.assertIn("facebook_reels", policy["vertical_video"])
        self.assertIn("threads", policy["derived_text_or_thread"])
        self.assertIn("x", policy["derived_text_or_thread"])

    def test_platform_confirmation_required(self):
        self.assertTrue(self.config["publishing"]["require_platform_confirmation"])

    def test_paid_services_require_approval(self):
        self.assertTrue(
            self.config["cost_policy"]["paid_services_require_explicit_approval"]
        )

    def test_rejected_pilot_is_not_publishable(self):
        self.assertFalse(self.config["publishing"]["publish_rejected_pilot"])

    def test_vertical_video(self):
        self.assertEqual(self.config["visuals"]["aspect_ratio"], "9:16")


if __name__ == "__main__":
    unittest.main()
