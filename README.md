# clip-catalog

Catalogue video files in a folder into a searchable JSON index.

## Install
No extra packages. Python 3.12.

## Use
```bash
python generate_samples.py
python clip_catalog.py scan sample_videos
python clip_catalog.py search clip_a
```

## Output
`scan` writes `catalog.json` with name, path, size, modified date for each video file (.mp4, .mov, .mkv, .avi, .webm).

## TODO
- Add duplicate detection with hashlib.
- Add ffprobe metadata: duration, resolution, fps, codec.
- Print "no matches" when a search finds nothing.
- Search is by filename only, case-insensitive.
