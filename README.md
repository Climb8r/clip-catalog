# clip-catalog

Catalogue video files in a folder into a searchable JSON index.

## Install
No extra packages. Python 3.12.

## Use
```bash
python clip_catalog.py scan test_videos
python clip_catalog.py search clip_a
```

## Output
`scan` writes `catalog.json` with name, path, size, modified date for each video file (.mp4, .mov, .mkv, .avi, .webm).

## Limitations
- No duration, resolution, fps, or codec yet — that is Week 3, with ffprobe.
- No duplicate detection yet — that is Week 2, with hashlib.
- Search is by filename only, case-insensitive.
