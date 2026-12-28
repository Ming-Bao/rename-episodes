# Show Renamer

A small Python script that renames messy anime downloads to a title you choose plus the episode number.

```
Before: Even.the.Student.Council.Has.Its.Holes.S01E01.REPACK.1080p.ADN.WEB-DL.JPN.AAC2.0.H.264.MSubs-ToonsHub.mkv
After:  Even the Student Council Has Its Holes E01.mkv
```

## Requirements

Python 3.6 or newer. No extra packages. Written for Windows, macOS and Linux (tested on Linux).

## Usage

1. Copy `rename_shows.py` into the folder with your shows.
2. Run it from a terminal in that folder.

   macOS or Linux:

   ```bash
   python3 rename_shows.py
   ```

   Windows:

   ```
   py rename_shows.py
   ```

3. Type the name of the anime, in any language.
4. Check the preview, then type `y` to rename. Anything else cancels.

There is no undo, so read the preview carefully.

## What it recognises

`S01E05`, `Season 1 Episode 5`, `1x05`, `E05`, `Ep 5`, `Title - 05`, `[05]`, `Title 05` and `第05話`.

Video files: `.mkv`, `.mp4`, `.avi`, `.mov`, `.m4v`, `.webm`

Subtitle files: `.srt`, `.ass`, `.ssa`, `.sub`, `.vtt` (language endings such as `.en.srt` are kept)

Keep one season of one anime in the folder. Files with no episode number, or whose new name is already used, are skipped. Avoid characters such as `: / ?` in the anime name.
