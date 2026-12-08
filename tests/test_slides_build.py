"""Both decks (it, en) must build cleanly - catches a broken mkslides.yml or a library upgrade."""

import subprocess
import sys

import pytest

from conftest import ROOT


def _build(source, dest):
    subprocess.run(
        [sys.executable, "scripts/mkslides_v.py", "build", source, "-f", "mkslides.yml", "-d", dest],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    return (dest / "index.html").read_text(encoding="utf-8")


def _check(html):
    assert "RevealMermaid" in html
    assert "theme.css?v=" in html, "i file del deck hanno la versione in query string (scripts/mkslides_v.py)"
    assert "lang.js" in html


def test_slides_build(tmp_path):
    _check(_build("slides", tmp_path / "site"))


def test_slides_build_en(tmp_path):
    subprocess.run(
        [sys.executable, "scripts/filter_slides.py", "all", str(tmp_path / "en-src"), "en"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    )
    html = _build(str(tmp_path / "en-src"), tmp_path / "site" / "en")
    _check(html)
    assert "lang: en" in html
    assert (tmp_path / "site" / "en" / "img").is_dir(), "le immagini di slides/ vanno copiate anche nel deck inglese"
