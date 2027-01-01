# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "youtube-transcript-api>=1.0.0",
#   "yt-dlp>=2025.1.15",
# ]
# ///
"""Fetch timestamped YouTube transcripts and video metadata into Markdown with provenance frontmatter."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
import subprocess
import sys
from typing import Any


VIDEO_ID_PATTERNS = [
    re.compile(r"(?:v=|/)([0-9A-Za-z_-]{11})(?:[&?/]|$)"),
    re.compile(r"^([0-9A-Za-z_-]{11})$"),
]


def extract_video_id(url_or_id: str) -> str:
    raw = url_or_id.strip()
    for pat in VIDEO_ID_PATTERNS:
        m = pat.search(raw)
        if m:
            return m.group(1)
    raise ValueError(f"Could not extract a valid 11-character YouTube video ID from: {url_or_id}")


def format_ts(seconds: float) -> str:
    total = max(0, int(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def fetch_metadata(video_id: str) -> dict[str, str]:
    url = f"https://www.youtube.com/watch?v={video_id}"
    meta = {"title": video_id, "channel": "unknown", "upload_date": "unknown", "url": url}
    try:
        res = subprocess.run(
            [sys.executable, "-m", "yt_dlp", "--dump-single-json", "--skip-download", "--no-warnings", url],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30,
        )
        if res.returncode == 0 and res.stdout.strip():
            data = json.loads(res.stdout)
            meta["title"] = str(data.get("title") or video_id)
            meta["channel"] = str(data.get("channel") or data.get("uploader") or "unknown")
            ud = str(data.get("upload_date") or "")
            if len(ud) == 8:
                meta["upload_date"] = f"{ud[0:4]}-{ud[4:6]}-{ud[6:8]}"
    except Exception:
        pass
    return meta


def fetch_transcript_entries(video_id: str, langs: list[str]) -> tuple[list[dict[str, Any]], str]:
    from youtube_transcript_api import YouTubeTranscriptApi

    # Support youtube-transcript-api v1.x instance API and v0.x static API gracefully.
    if hasattr(YouTubeTranscriptApi, "fetch") or callable(getattr(YouTubeTranscriptApi(), "fetch", None)):
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        chosen = None
        try:
            chosen = transcript_list.find_manually_created_transcript(langs)
        except Exception:
            try:
                chosen = transcript_list.find_generated_transcript(langs)
            except Exception:
                chosen = next(iter(transcript_list))
        fetched = chosen.fetch()
        entries = [
            {"text": item.text, "start": float(item.start), "duration": float(item.duration)}
            for item in fetched
        ]
        lang_tag = f"{chosen.language_code} ({'auto' if chosen.is_generated else 'manual'})"
        return entries, lang_tag

    raw = YouTubeTranscriptApi.get_transcript(video_id, languages=langs)  # type: ignore[attr-defined]
    return raw, ",".join(langs)


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch timestamped YouTube transcript to Markdown.")
    parser.add_argument("--url", required=True, help="YouTube URL or 11-char video ID.")
    parser.add_argument("--langs", default="vi,en", help="Comma-separated preferred language codes.")
    parser.add_argument("--out", required=True, help="Destination Markdown file path.")
    args = parser.parse_args()

    video_id = extract_video_id(args.url)
    langs = [x.strip() for x in args.langs.split(",") if x.strip()]
    meta = fetch_metadata(video_id)
    entries, lang_tag = fetch_transcript_entries(video_id, langs)

    fetched_at = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        "---",
        f'source_type: youtube',
        f'video_id: "{video_id}"',
        f'url: "{meta["url"]}"',
        f'title: "{meta["title"].replace(chr(34), chr(39))}"',
        f'channel: "{meta["channel"].replace(chr(34), chr(39))}"',
        f'upload_date: "{meta["upload_date"]}"',
        f'language: "{lang_tag}"',
        f'fetched_at: "{fetched_at}"',
        "---",
        "",
        f"# {meta['title']}",
        "",
        f"- **Channel:** {meta['channel']}",
        f"- **URL:** {meta['url']}",
        f"- **Language:** {lang_tag}",
        f"- **Segments:** {len(entries)}",
        "",
        "## Timestamped Transcript",
        "",
    ]
    for item in entries:
        text = " ".join(str(item.get("text", "")).split())
        if text:
            lines.append(f"- **[{format_ts(float(item.get('start', 0)))}]** {text}")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[OK] Saved {len(entries)} segments ({lang_tag}) to {out_path}")


if __name__ == "__main__":
    main()
