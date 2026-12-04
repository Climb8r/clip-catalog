# clip-catalog

I kept losing track of video files across folders, so I built this. It scans a folder and writes a searchable JSON catalogue.

No extra packages. Python 3.12.

```bash
python generate_samples.py
python clip_catalog.py scan sample_videos
python clip_catalog.py search clip_a
python clip_catalog.py duplicates
```

`scan` writes `catalog.json`. Each entry has name, path, size, modified date and a sha256 hash of the file. It picks up .mp4, .mov, .mkv, .avi and .webm.

Search only matches filenames, and it ignores case. If nothing matches it prints `no matches for <word>`.

`duplicates` lists files with identical content, grouped by their hash. It reads the saved catalog, so run `scan` first.

Still to do: ffprobe for duration and resolution, that one is fiddly so it comes later.
