# Show Renamer
 
A small Python script that turns messy download names into a title and episode number.
 
```
Before: Even.the.Student.Council.Has.Its.Holes.S01E01.REPACK.1080p.UNCENSORED.ADN.WEB-DL.JPN.AAC2.0.H.264.MSubs-ToonsHub.mkv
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
 
3. Check the preview, then type `y` to rename. Anything else cancels.
 
There is no undo, so read the preview carefully.
 
## What it recognises
 
| In the filename | Becomes |
| --- | --- |
| `S01E01` or `s1e1` | `E01` |
| `1x03` | `E03` |
| `Season 1 Episode 4` | `E04` |
| `Episode 5`, `Ep 5` or `E05` | `E05` |
| `[Group] Title - 05` | `Title E05` |
| `S01E01E02` | `E01E02` |
 
Dots and underscores become spaces. Dashes do too when the name has no other separators.
 
Video files: `.mkv`, `.mp4`, `.avi`, `.mov`, `.m4v`, `.webm`
 
Subtitle files: `.srt`, `.ass`, `.ssa`, `.sub`, `.vtt` (language endings such as `.en.srt` are kept)
 
## Things to know
 
* The season number is removed, so keep each season in its own folder.
* If two files would get the same name, the second is skipped.
* Files with no recognised episode number are skipped.
* Hidden files and subfolders are ignored.
 
## Adding a new format
 
Episode formats live in the `EPISODE_PATTERNS` list near the top of the script. They are tried from top to bottom.
 
