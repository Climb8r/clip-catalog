"""Minimal tests for clip-catalog Week 1. Run: pytest -q"""
import sys
from pathlib import Path

import clip_catalog


def test_find_videos_finds_only_videos(tmp_path):
    (tmp_path / "a.mp4").touch()
    (tmp_path / "b.txt").touch()
    found = clip_catalog.find_videos(tmp_path)
    assert [p.name for p in found] == ["a.mp4"]


def test_load_index_missing_returns_empty(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert clip_catalog.load_index() == []
    assert "no catalog yet" in capsys.readouterr().out


def test_search_index_matches_name(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "clip_a.mp4").touch()
    items = clip_catalog.build_index(tmp_path)
    clip_catalog.save_index(items)
    assert len(clip_catalog.search_index("clip_a")) == 1
    assert clip_catalog.search_index("missing") == []


def test_find_videos_empty_folder(tmp_path):
    assert clip_catalog.find_videos(tmp_path) == []


def test_file_hash_same_content_same_hash(tmp_path):
    a = tmp_path / "a.mp4"
    b = tmp_path / "b.mp4"
    a.write_bytes(b"same video bytes")
    b.write_bytes(b"same video bytes")
    assert clip_catalog.file_hash(a) == clip_catalog.file_hash(b)


def test_file_hash_different_content_different_hash(tmp_path):
    a = tmp_path / "a.mp4"
    b = tmp_path / "b.mp4"
    a.write_bytes(b"one")
    b.write_bytes(b"two")
    assert clip_catalog.file_hash(a) != clip_catalog.file_hash(b)


def test_build_index_includes_hash(tmp_path):
    target = tmp_path / "a.mp4"
    target.write_bytes(b"data")
    items = clip_catalog.build_index(tmp_path)
    assert items[0]["hash"] == clip_catalog.file_hash(target)


def test_find_duplicates_groups_identical_files(tmp_path):
    (tmp_path / "a.mp4").write_bytes(b"same")
    (tmp_path / "b.mp4").write_bytes(b"same")
    (tmp_path / "c.mp4").write_bytes(b"different")
    items = clip_catalog.build_index(tmp_path)
    groups = clip_catalog.find_duplicates(items)
    assert len(groups) == 1
    assert sorted(item["name"] for item in groups[0]) == ["a.mp4", "b.mp4"]


def test_find_duplicates_empty_when_all_unique(tmp_path):
    (tmp_path / "a.mp4").write_bytes(b"one")
    (tmp_path / "b.mp4").write_bytes(b"two")
    items = clip_catalog.build_index(tmp_path)
    assert clip_catalog.find_duplicates(items) == []


def test_search_no_matches_prints_message(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "clip_a.mp4").touch()
    clip_catalog.save_index(clip_catalog.build_index(tmp_path))
    monkeypatch.setattr(sys, "argv", ["clip_catalog.py", "search", "nothing"])
    clip_catalog.main()
    assert "no matches for nothing" in capsys.readouterr().out


def test_duplicates_command_prints_groups(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "a.mp4").write_bytes(b"same")
    (tmp_path / "b.mp4").write_bytes(b"same")
    clip_catalog.save_index(clip_catalog.build_index(tmp_path))
    monkeypatch.setattr(sys, "argv", ["clip_catalog.py", "duplicates"])
    clip_catalog.main()
    out = capsys.readouterr().out
    assert "duplicate files:" in out
    assert "a.mp4" in out and "b.mp4" in out


def test_duplicates_command_prints_none_found(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "a.mp4").write_bytes(b"one")
    clip_catalog.save_index(clip_catalog.build_index(tmp_path))
    monkeypatch.setattr(sys, "argv", ["clip_catalog.py", "duplicates"])
    clip_catalog.main()
    assert "no duplicates found" in capsys.readouterr().out
