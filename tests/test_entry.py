#!/usr/bin/env python3
"""Tests for the Monday warning-label entry. Runnable with pytest or directly."""
import os
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from main import ENTRY  # noqa: E402

EXPECTED = (
    "WARNING: One Monday weekly, never before coffee. Side effects: "
    "Friday's unpaid invoice due 9 a.m., salary held as collateral. "
    "Antidote: Friday 5 p.m."
)


def test_exact_text():
    assert ENTRY == EXPECTED


def test_gate_including_newline():
    # Bounty gate: one line, 1-160 characters including the newline.
    assert 1 <= len(ENTRY) + 1 <= 160
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()


def test_required_beats_present():
    # Safety-label voice, dosage, universal dread, money flow, named
    # stake, systemic closing beat.
    for beat in [
        "WARNING:",
        "One Monday weekly",
        "never before coffee",
        "Side effects:",
        "unpaid invoice due 9 a.m.",
        "salary held as collateral",
        "Antidote: Friday 5 p.m.",
    ]:
        assert beat in ENTRY, beat


def test_program_writes_file():
    with tempfile.TemporaryDirectory() as tmp:
        out = os.path.join(tmp, "nested", "entry.txt")
        main_py = os.path.join(os.path.dirname(__file__), "..", "main.py")
        subprocess.run([sys.executable, main_py, out], check=True)
        with open(out, encoding="utf-8") as f:
            content = f.read()
    assert content == EXPECTED + "\n"
    assert len(content) <= 160


if __name__ == "__main__":
    test_exact_text()
    test_gate_including_newline()
    test_required_beats_present()
    test_program_writes_file()
    print("all tests passed")
