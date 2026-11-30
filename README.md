# clip-catalog

I kept losing track of video files across folders, so I built this. It scans a folder and writes a searchable JSON catalogue.

No extra packages. Python 3.12.

```bash
python generate_samples.py
python clip_catalog.py scan sample_videos
python clip_catalog.py search clip_a
```

`scan` writes `catalog.json`. Each entry has name, path, size and modified date. It picks up .mp4, .mov, .mkv, .avi and .webm.

Search only matches filenames, and it ignores case. That was enough for now.

Still to do: duplicate detection with hashlib. ffprobe for duration and resolution, that one is fiddly so it comes later. And print something when a search finds nothing instead of just exiting quietly.
