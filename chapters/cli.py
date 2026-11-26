"""CLI for Podcast Chapter Gen."""

from __future__ import annotations

import argparse
from pathlib import Path
from chapters.formatter import parse_chapters, to_cue, to_markdown, to_youtube


def main() -> int:
    parser = argparse.ArgumentParser(prog="podcast-chapters")
    parser.add_argument("notes_file")
    parser.add_argument("--format", choices=["youtube", "markdown", "cue"], default="youtube")
    args = parser.parse_args()
    chapters = parse_chapters(Path(args.notes_file).read_text(encoding="utf-8"))
    if args.format == "youtube":
        print(to_youtube(chapters))
    elif args.format == "markdown":
        print(to_markdown(chapters))
    else:
        print(to_cue(chapters))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
