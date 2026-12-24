import unittest
from src.shorts_pipeline.distribution import DELIVERIES, delivery_for, validate_delivery_plan, validate_ready_asset

class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.plan = {
            "platforms": ["youtube_shorts","instagram_reels","tiktok","facebook_reels","threads","x"],
            "routes": {
                "metricool": ["youtube_shorts","instagram_reels","tiktok"],
                "buffer": ["facebook_reels","threads","x"],
            },
            "require_platform_confirmation": True,
        }
    def test_all_six_platforms_are_routed_once(self):
        self.assertEqual(validate_delivery_plan(self.plan), [])
        self.assertEqual(len(DELIVERIES), 6)
    def test_missing_channel_is_rejected(self):
        self.plan["platforms"].remove("x")
        self.assertTrue(validate_delivery_plan(self.plan))
    def test_overlapping_routes_are_rejected(self):
        self.plan["routes"]["metricool"].append("threads")
        self.assertTrue(validate_delivery_plan(self.plan))
    def test_platform_mapping(self):
        self.assertEqual(delivery_for("x").network, "twitter")
        self.assertEqual(delivery_for("facebook_reels").publisher, "buffer")
    def test_unknown_platform_raises(self):
        with self.assertRaises(ValueError):
            delivery_for("unknown")
    def test_asset_fails_closed(self):
        self.assertEqual(len(validate_ready_asset({"release_gate":"BLOCKED"})), 2)
    def test_rejected_pilot_is_blocked(self):
        errors = validate_ready_asset({
            "release_gate":"READY_FOR_HUMAN_FINAL_REVIEW",
            "public_media_url":"https://example.invalid/short.mp4",
            "rejected_pilot":True,
        })
        self.assertIn("the rejected pilot must never be distributed", errors)

if __name__ == "__main__":
    unittest.main()
