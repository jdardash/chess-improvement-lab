"""Convert the Remote Chess Academy VTT caption dump into clean text plus a manifest.

Input:  data/rca/transcripts/<id>.en.vtt   (yt-dlp auto-captions)
        data/rca/rca_videos.txt            (id|duration|views|title)
Output: data/rca/text/<id>.txt             (deduplicated plain text)
        data/rca/manifest.tsv              (id, duration_s, views, words, title)

Auto-captions arrive as rolling windows: each cue repeats the tail of the previous
one, so a naive strip triples the word count. Collapse on containment.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VTT_DIR = ROOT / "data" / "rca" / "transcripts"
TXT_DIR = ROOT / "data" / "rca" / "text"
INDEX = ROOT / "data" / "rca" / "rca_videos.txt"
MANIFEST = ROOT / "data" / "rca" / "manifest.tsv"

SKIP_PREFIX = ("WEBVTT", "Kind:", "Language:", "NOTE", "STYLE")
TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"\s+")


def clean(path: Path) -> str:
    """Strip cue timings and markup, then collapse rolling-caption repeats."""
    out: list[str] = []
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        if not line.strip() or line.startswith(SKIP_PREFIX) or "-->" in line:
            continue
        line = WS.sub(" ", TAG.sub("", line)).strip()
        if not line or line.isdigit():
            continue
        if out and (line in out[-1] or out[-1] in line):
            # Same rolling window grown or shrunk; keep the longer form.
            if len(line) > len(out[-1]):
                out[-1] = line
            continue
        out.append(line)
    return " ".join(out)


def main() -> int:
    if not VTT_DIR.is_dir():
        print(f"missing {VTT_DIR}", file=sys.stderr)
        return 1

    TXT_DIR.mkdir(parents=True, exist_ok=True)

    meta: dict[str, tuple[str, str, str]] = {}
    if INDEX.exists():
        for row in INDEX.read_text(encoding="utf-8", errors="ignore").splitlines():
            parts = row.split("|", 3)
            if len(parts) == 4:
                meta[parts[0]] = (parts[1], parts[2], parts[3])

    rows, written, empty = [], 0, 0
    seen: set[str] = set()
    for vtt in sorted(VTT_DIR.glob("*.vtt")):
        vid = vtt.name.split(".")[0]
        if vid in seen:
            continue
        seen.add(vid)

        text = clean(vtt)
        if not text:
            empty += 1
            continue
        (TXT_DIR / f"{vid}.txt").write_text(text, encoding="utf-8")
        written += 1

        duration, views, title = meta.get(vid, ("", "", ""))
        rows.append((vid, duration, views, str(len(text.split())), title))

    rows.sort(key=lambda r: r[4].lower())
    with MANIFEST.open("w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(["id", "duration_s", "views", "words", "title"])
        w.writerows(rows)

    total_words = sum(int(r[3]) for r in rows)
    print(f"transcripts written: {written}")
    print(f"empty/skipped:       {empty}")
    print(f"total words:         {total_words:,}")
    print(f"manifest:            {MANIFEST}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
