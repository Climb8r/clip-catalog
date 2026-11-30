# Notes

## Done
- Scan a folder, list video files, save a JSON index.
- Search the saved index by filename, case-insensitive.
- Tests: 2 passed (`test_find_videos_finds_only_videos`, `test_search_index_matches_name`).
- Verified: `scan sample_videos` finds 3 videos, `search clip_a` returns 1 file.

## Bugs
- `search missing` returns no output and exit 0. TODO: print "no matches".

## TODO
- Duplicate detection with hashlib.
- ffprobe metadata: duration, resolution, fps, codec.
- Add a test for an empty folder.
