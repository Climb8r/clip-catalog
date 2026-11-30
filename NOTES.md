# Notes

## Week 1 — done
- Commit 1: init cli skeleton — `find_videos()` with pathlib `rglob`, prints .mp4/.mov files in test_videos. Verified: 2 files found.
- Commit 2: add json index save — `build_index()` + `save_index()`, writes catalog.json with name, path, size, modified. Verified: 2 videos saved.
- Commit 3: add search command — `search_index()` reads catalog.json, matches filename case-insensitively. Verified: `search clip_a` returns 1 file, `search missing` returns nothing.

## Bugs hit
- None in Week 1 code. `search missing` returns no output and exit 0 — accepted for now, will add a "no matches" message in Week 2.

## Next
- Week 2: hashlib duplicate detector + pytest suite.
- Week 3: ffprobe metadata (resolution, fps, codec, duration).
