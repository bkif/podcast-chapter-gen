"""Chapter parser and multi-format exporter."""

from __future__ import annotations

from dataclasses import dataclass
import re
from typing import List


@dataclass(frozen=True)
class Chapter:
    seconds: int
    timestamp: str
    title: str


def _to_seconds(ts: str) -> int:
    parts = [int(p) for p in ts.split(":")]
    if len(parts) == 2:
        return parts[0] * 60 + parts[1]
    if len(parts) == 3:
        return parts[0] * 3600 + parts[1] * 60 + parts[2]
    raise ValueError(f"Invalid timestamp: {ts}")


def parse_chapters(text: str) -> List[Chapter]:
    chapters: List[Chapter] = []
    prev_sec = -1
    for line in text.splitlines():
        s = line.strip()
        if not s:
            continue
        m = re.match(r"^(\d{1,2}:\d{2}(?::\d{2})?)\s+(.+)$", s)
        if not m:
            continue
        ts, title = m.group(1), m.group(2).strip()
        sec = _to_seconds(ts)
        if sec <= prev_sec:
            raise ValueError(f"Non-monotonic timestamp: {ts}")
        prev_sec = sec
        chapters.append(Chapter(seconds=sec, timestamp=ts, title=title))
    return chapters


def to_youtube(chapters: List[Chapter]) -> str:
    return "\n".join(f"{c.timestamp} {c.title}" for c in chapters)


def to_markdown(chapters: List[Chapter]) -> str:
    return "\n".join(f"- **{c.timestamp}** — {c.title}" for c in chapters)


def to_cue(chapters: List[Chapter], audio_file: str = "episode.mp3") -> str:
    lines = [f'FILE "{audio_file}" MP3']
    for idx, c in enumerate(chapters, start=1):
        mm = c.seconds // 60
        ss = c.seconds % 60
        lines.append(f"  TRACK {idx:02d} AUDIO")
        lines.append(f'    TITLE "{c.title}"')
        lines.append(f"    INDEX 01 {mm:02d}:{ss:02d}:00")
    return "\n".join(lines)
