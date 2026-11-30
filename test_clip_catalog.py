"""Minimal tests for clip-catalog Week 1. Run: pytest -q"""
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
