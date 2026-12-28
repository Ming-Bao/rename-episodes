#!/usr/bin/env python3
"""Rename the episodes in this script's folder to "Title E01.ext"."""

import re
from pathlib import Path

VIDEO_TYPES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".webm"}
SUBTITLE_TYPES = {".srt", ".ass", ".ssa", ".sub", ".vtt"}
LANGUAGES = {"en", "eng", "english", "ja", "jpn", "zh", "chi", "es", "spa", "fr", "fre", "de", "ger"}

# Tried in this order, from most to least reliable.
# The brackets around the digits capture the episode number.
EPISODE_PATTERNS = [
    # S01E01, s1e1, S01E01E02
    r"\bS\d{1,2} ?E(\d{1,4}(?:\.5)?(?:-?E\d{1,4})*)",
    # Season 1 Episode 2
    r"\bSeason \d{1,2},? Episode (\d{1,4})",
    # 1x02
    r"\b\d{1,2}x(\d{2,3})\b",
    # Episode 5, Ep 5, E05
    r"\b(?:Episode|Ep|E) ?(\d{1,4}(?:\.5)?)(?:v\d)?\b",
    # Japanese and Chinese: 第05話
    r"第 ?(\d{1,4}) ?[話话集]",
    # Title - 05
    r" - (\d{1,4}(?:\.5)?)(?:v\d)?(?!\S)",
    # [05]
    r"[\[【](\d{1,3})(?:v\d)?[\]】]",
    # Title 05 (at the end, or just before brackets)
    r" (\d{2,3})(?:v\d)?(?= ?[\[(【]| ?$)",
]


def find_episode(name):
    # The patterns expect spaces, not dots or underscores (12.5 is kept)
    name = re.sub(r"_|(?<!\d)\.|\.(?!5(?!\d))", " ", name)

    for pattern in EPISODE_PATTERNS:
        match = re.search(pattern, name, flags=re.IGNORECASE)
        if match:
            number = match[1].upper().replace("-", "")
            return "E" + number.zfill(2)

    return None


folder = Path(__file__).resolve().parent
title = input("Name of the anime: ").strip()
renames = {}  # new path: old path

for path in sorted(folder.iterdir()):
    name, suffix = path.stem, path.suffix

    if path.name.startswith(".") or suffix.lower() not in VIDEO_TYPES | SUBTITLE_TYPES:
        continue

    # Keep the language on subtitles, such as ".en.srt"
    language = Path(name).suffix
    if suffix.lower() in SUBTITLE_TYPES and language[1:].lower() in LANGUAGES:
        name, suffix = Path(name).stem, language + suffix

    episode = find_episode(name)
    if episode is None:
        print(f"SKIP (no episode found): {path.name}")
        continue

    new_path = folder / f"{title} {episode}{suffix}"

    if new_path.exists() or new_path in renames:
        print(f"SKIP (name already used): {path.name}")
    else:
        renames[new_path] = path
        print(f"{path.name}  =>  {new_path.name}")

if renames and input("Rename these? [y/N] ").lower() == "y":
    for new_path, old_path in renames.items():
        old_path.rename(new_path)
    print("Done.")
