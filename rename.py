#!/usr/bin/env python3
"""Rename downloaded shows in this script's folder to "Title E01.ext".

It shows a preview first and only renames after you type y.
"""

import re
from pathlib import Path

VIDEO_TYPES = {".mkv", ".mp4", ".avi", ".mov", ".m4v", ".webm"}
SUBTITLE_TYPES = {".srt", ".ass", ".ssa", ".sub", ".vtt"}
LANGUAGES = {"en", "eng", "english", "ja", "jpn", "zh", "chi", "es", "spa", "fr", "fre", "de", "ger"}

# Tried in this order, from most to least reliable.
EPISODE_PATTERNS = [
    # S01E01, s1e1, S01 E01, S01E01E02
    r"\bS(?P<season>\d{1,2}) ?E(?P<episode>\d{1,4}(?:\.5)?(?:-?E\d{1,4})*)",
    # Season 1 Episode 2
    r"\bSeason (?P<season>\d{1,2}),? Episode (?P<episode>\d{1,4})",
    # 1x02
    r"\b(?P<season>\d{1,2})x(?P<episode>\d{2,3})\b",
    # Episode 5, Ep 5, E05 (optionally after S2)
    r"(?:\bS(?P<season>\d{1,2}) (?:- )?)?\b(?:Episode|Ep|E) ?(?P<episode>\d{1,4}(?:\.5)?)(?:v\d)?\b",
    # Anime style: "Title - 05" or "Title S2 - 05"
    r"(?:\bS(?P<season>\d{1,2}))? - (?P<episode>\d{1,4}(?:\.5)?)(?:v\d)?(?!\S)",
]


def tidy_spacing(name):
    """Remove junk prefixes and turn dots and underscores into spaces."""
    name = re.sub(r"^\s*(\[[^\]]*\]\s*|\{[^}]*\}\s*)+", "", name)  # [GroupName]
    name = re.sub(r"^www\.\S+\s*-\s*", "", name, flags=re.IGNORECASE)  # www.site.com -
    name = name.replace("_", " ")
    name = re.sub(r"(?<!\d)\.|\.(?!5(?!\d))", " ", name)  # keeps episode 12.5

    # Dashes are only separators if there are no spaces: the-last-of-us
    if " " not in name.strip():
        name = name.replace("-", " ")

    return " ".join(name.split())


def format_episode(episode):
    episode = episode.upper()
    number, *extra = re.split(r"-?E", episode)

    whole, dot, half = number.partition(".")
    result = "E" + whole.zfill(2) + dot + half

    for other in extra:  # double episodes
        result += "E" + other.zfill(2)

    return result


def new_name_for(path):
    """Return the clean filename, or None if no episode number is found."""
    stem = path.stem
    suffix = path.suffix.lower()

    # Keep the language on subtitles, such as ".en.srt"
    if suffix in SUBTITLE_TYPES:
        rest, _, language = stem.rpartition(".")
        if rest and language.lower() in LANGUAGES:
            stem = rest
            suffix = "." + language + suffix

    name = tidy_spacing(stem)

    for pattern in EPISODE_PATTERNS:
        match = re.search(pattern, name, flags=re.IGNORECASE)
        if not match:
            continue

        title = name[:match.start()].strip(" -([")
        if not title:
            continue

        episode = format_episode(match["episode"])
        return f"{title} {episode}{suffix}"

    return None


def is_other_file(target, source):
    """True if target exists and is not just source with different capitals.

    Windows and macOS usually ignore capitals in filenames.
    """
    return target.exists() and not target.samefile(source)


def main():
    folder = Path(__file__).resolve().parent
    renames = []
    taken = set()

    for path in sorted(folder.iterdir()):
        # Hidden files include the "._" files macOS leaves on USB drives
        if path.name.startswith("."):
            continue

        if not path.is_file() or path.suffix.lower() not in VIDEO_TYPES | SUBTITLE_TYPES:
            continue

        new_name = new_name_for(path)

        if new_name is None:
            print(f"SKIP (no episode found): {path.name}")
        elif new_name == path.name:
            continue
        elif new_name.lower() in taken or is_other_file(folder / new_name, path):
            print(f"SKIP (name already used): {path.name}")
        else:
            renames.append((path, folder / new_name))
            taken.add(new_name.lower())

    if not renames:
        print("Nothing to rename.")
        return

    print()
    for old, new in renames:
        print(f"{old.name}\n  => {new.name}")

    if input(f"\nRename {len(renames)} file(s)? [y/N] ").strip().lower() != "y":
        print("Cancelled.")
        return

    for old, new in renames:
        old.rename(new)

    print("Done.")


if __name__ == "__main__":
    main()
    # Stops the window closing instantly if you double clicked the script
    input("Press Enter to exit.")
