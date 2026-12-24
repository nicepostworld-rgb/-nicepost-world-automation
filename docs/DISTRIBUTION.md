# Six-channel distribution adapter

## Routing

| Channel | Publisher | Network | Output |
|---|---|---|---|
| YouTube Shorts | Metricool | youtube | Vertical video, title, category, audience setting |
| Instagram Reels | Metricool | instagram | Vertical video, Reel metadata |
| TikTok | Metricool | tiktok | Vertical video, caption and privacy metadata |
| Facebook Page/Reels | Buffer | facebook | Reel/video post |
| Threads | Buffer | threads | Video post if accepted; otherwise text derivative |
| X | Buffer | twitter | Single post with video if accepted; otherwise text derivative |

The Python distribution module defines the platform map and fail-closed
preflight checks. Unit tests verify exact route coverage, prevent duplicate
publisher assignments, and block assets that have not passed the technical
release gate or lack a public media URL.

## API integration contracts

Metricool accepts public media URLs, providers, publication date/time and
timezone, and network-specific metadata. YouTube Shorts requires a video,
title, category and made-for-kids setting. Instagram Reels and TikTok require
video media. Facebook Reels require a video and Facebook Reel metadata.

Buffer media must first be uploaded to obtain an asset ID, then attached to a
post for the matching channel. Video assets use a video asset ID. Threads does
not support Reels; X is a single post, not a thread by default.

## No-publication guard
This module does not publish or schedule. It validates configuration and
preconditions only. Do not call publisher create/schedule methods until a real
final media asset passes the release gate, is reachable by the publisher, and
all required network metadata is present. Never use the rejected pilot.
