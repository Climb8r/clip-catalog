"""clip-catalog: catalogue video files in a folder.

Usage:
    python clip_catalog.py scan <folder>
    python clip_catalog.py search <word>
"""
import argparse
import json
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mov", ".mkv", ".avi", ".webm"}


def find_videos(folder):
    """Return a list of video files under folder, sorted by name."""
    root = Path(folder)
    if not root.is_dir():
        print(f"not a folder: {folder}")
        return []
    videos = [p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in VIDEO_EXTS]
    return sorted(videos)


def build_index(folder):
    """Build a list of dicts: name, path, size in bytes, modified date."""
    items = []
    for video in find_videos(folder):
        info = video.stat()
        items.append({
            "name": video.name,
            "path": str(video),
            "size": info.st_size,
            "modified": info.st_mtime,
        })
    return items


def save_index(items, out="catalog.json"):
    with open(out, "w") as f:
        json.dump(items, f, indent=2)
    print(f"saved {len(items)} videos to {out}")


def load_index(path="catalog.json"):
    try:
        with open(path) as f:
            return json.load(f)
    except FileNotFoundError:
        print("no catalog yet, run scan first")
        return []


def search_index(word, path="catalog.json"):
    word = word.lower()
    return [item for item in load_index(path) if word in item["name"].lower()]


def main():
    parser = argparse.ArgumentParser(description="Catalogue video files in a folder.")
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="list video files in a folder")
    scan.add_argument("folder")
    find = sub.add_parser("search", help="search the saved catalog by name")
    find.add_argument("word")
    args = parser.parse_args()
    if args.command == "scan":
        items = build_index(args.folder)
        save_index(items)
        for item in items:
            print(item["path"], item["size"])
    elif args.command == "search":
        for item in search_index(args.word):
            print(item["path"])


if __name__ == "__main__":
    main()
