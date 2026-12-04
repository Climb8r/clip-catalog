"""clip-catalog: catalogue video files in a folder.

Usage:
    python clip_catalog.py scan <folder>
    python clip_catalog.py search <word>
    python clip_catalog.py duplicates
"""
import argparse
import hashlib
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


def file_hash(path):
    """Return the sha256 hash of a file, read in chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            hasher.update(chunk)
    return hasher.hexdigest()


def build_index(folder):
    """Build a list of dicts: name, path, size in bytes, modified date, hash."""
    items = []
    for video in find_videos(folder):
        info = video.stat()
        items.append({
            "name": video.name,
            "path": str(video),
            "size": info.st_size,
            "modified": info.st_mtime,
            "hash": file_hash(video),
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


def find_duplicates(items):
    """Return groups of items with the same file hash (identical content)."""
    by_hash = {}
    for item in items:
        key = item.get("hash")
        if not key:
            continue
        if key not in by_hash:
            by_hash[key] = []
        by_hash[key].append(item)
    return [group for group in by_hash.values() if len(group) > 1]


def main():
    parser = argparse.ArgumentParser(description="Catalogue video files in a folder.")
    sub = parser.add_subparsers(dest="command", required=True)
    scan = sub.add_parser("scan", help="list video files in a folder")
    scan.add_argument("folder")
    find = sub.add_parser("search", help="search the saved catalog by name")
    find.add_argument("word")
    sub.add_parser("duplicates", help="show files with identical content")
    args = parser.parse_args()
    if args.command == "scan":
        items = build_index(args.folder)
        save_index(items)
        for item in items:
            print(item["path"], item["size"])
    elif args.command == "search":
        results = search_index(args.word)
        if not results:
            print(f"no matches for {args.word}")
        for item in results:
            print(item["path"])
    elif args.command == "duplicates":
        groups = find_duplicates(load_index())
        if not groups:
            print("no duplicates found")
        for group in groups:
            print("duplicate files:")
            for item in group:
                print(item["path"])


if __name__ == "__main__":
    main()
