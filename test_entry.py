# SPDX-License-Identifier: MIT
"""Verify the entry obeys the official kit rules."""

import subprocess
import sys
from pathlib import Path

from main import ENTRY

ROOT = Path(__file__).parent


def test_entry_length_and_single_line():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()


def test_entry_first_person_printer_defence():
    # First-person printer voice, deadline scene, punch word last.
    assert " I " in ENTRY
    assert "deadline" in ENTRY
    assert ENTRY.endswith("listening.")


def test_entry_family_friendly_no_brands_no_links():
    lowered = ENTRY.lower()
    for banned in ("http", "www.", ".com", "pc load letter"):
        assert banned not in lowered


def test_main_writes_entry_file():
    subprocess.run([sys.executable, "main.py"], cwd=ROOT, check=True)
    candidates = [Path("/output/entry.txt"), ROOT / "output" / "entry.txt"]
    written = [p for p in candidates if p.exists()]
    assert written, "main.py wrote no entry.txt"
    text = written[-1].read_text(encoding="utf-8")
    assert text == ENTRY + "\n"
    assert len(text.strip().splitlines()) == 1
