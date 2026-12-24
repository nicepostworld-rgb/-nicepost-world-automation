"""Platform routing and payload validation for NICEPOST WORLD."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Mapping

METRICOOL_CHANNELS = {
    "youtube_shorts": "youtube",
    "instagram_reels": "instagram",
    "tiktok": "tiktok",
}
BUFFER_CHANNELS = {
    "facebook_reels": "facebook",
    "threads": "threads",
    "x": "twitter",
}

@dataclass(frozen=True)
class Delivery:
    platform: str
    publisher: str
    network: str
    format: str

DELIVERIES = {
    **{p: Delivery(p, "metricool", n, "vertical_video") for p, n in METRICOOL_CHANNELS.items()},
    "facebook_reels": Delivery("facebook_reels", "buffer", "facebook", "vertical_video"),
    "threads": Delivery("threads", "buffer", "threads", "video_or_text"),
    "x": Delivery("x", "buffer", "twitter", "video_or_single_post"),
}

def validate_delivery_plan(plan: Mapping[str, object]) -> list[str]:
    errors: list[str] = []
    expected = set(DELIVERIES)
    platforms = set(plan.get("platforms", []))
    if platforms != expected:
        errors.append(f"platforms mismatch; missing={sorted(expected-platforms)}, extra={sorted(platforms-expected)}")
    routes = plan.get("routes", {})
    if not isinstance(routes, Mapping):
        return errors + ["publishing.routes must be an object"]
    metricool, buffer = set(routes.get("metricool", [])), set(routes.get("buffer", []))
    if metricool != set(METRICOOL_CHANNELS):
        errors.append("Metricool route must contain YouTube Shorts, Instagram Reels, TikTok")
    if buffer != set(BUFFER_CHANNELS):
        errors.append("Buffer route must contain Facebook Reels, Threads, X")
    if metricool & buffer:
        errors.append("a platform cannot be assigned to both publishers")
    if metricool | buffer != expected:
        errors.append("publisher routes must cover all six channels exactly once")
    if plan.get("require_platform_confirmation") is not True:
        errors.append("platform confirmation must be required")
    return errors

def delivery_for(platform: str) -> Delivery:
    try:
        return DELIVERIES[platform]
    except KeyError as exc:
        raise ValueError(f"Unsupported NICEPOST WORLD platform: {platform}") from exc

def validate_ready_asset(asset: Mapping[str, object]) -> list[str]:
    errors = []
    if asset.get("release_gate") != "READY_FOR_HUMAN_FINAL_REVIEW":
        errors.append("asset has not passed the technical release gate")
    if not asset.get("public_media_url"):
        errors.append("a publicly reachable media URL is required")
    if asset.get("rejected_pilot") is True:
        errors.append("the rejected pilot must never be distributed")
    return errors
