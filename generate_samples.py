"""Make a dummy sample folder for testing clip-catalog.

Usage:
    python generate_samples.py
Creates sample_videos/ with empty .mp4/.mov files and one .txt file.
The files are empty on purpose — they test scanning, not playback.
"""
from pathlib import Path

SAMPLES = ["clip_a.mp4", "clip_b.mov", "clip_c.mkv", "notes.txt"]


def main():
    folder = Path("sample_videos")
    folder.mkdir(exist_ok=True)
    for name in SAMPLES:
        (folder / name).touch(exist_ok=True)
    print(f"made {len(SAMPLES)} files in {folder}")


if __name__ == "__main__":
    main()
