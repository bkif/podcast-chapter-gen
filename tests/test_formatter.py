"""Tests for Podcast Chapter Gen."""

import pytest
from chapters.formatter import parse_chapters, to_cue, to_markdown, to_youtube


def test_parse_and_export() -> None:
    raw = "00:00 Intro\n02:15 Deep Dive\n10:30 Outro\n"
    ch = parse_chapters(raw)
    assert len(ch) == 3
    assert "02:15 Deep Dive" in to_youtube(ch)
    assert "- **00:00** — Intro" in to_markdown(ch)
    assert "INDEX 01 10:30:00" in to_cue(ch)


def test_rejects_non_monotonic() -> None:
    with pytest.raises(ValueError):
        parse_chapters("05:00 A\n02:00 B\n")
