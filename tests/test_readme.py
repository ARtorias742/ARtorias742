"""Validate the profile README and its referenced assets."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text()


def test_readme_identifies_account_without_personal_name():
    assert "Artorias742" in README
    assert "Gaurav" not in README


def test_readme_referenced_local_assets_exist():
    for ref in re.findall(r'src="\./([^"]+)"', README):
        assert (ROOT / ref).exists(), f"missing asset: {ref}"


def test_svg_uses_handle_only():
    for svg in (ROOT / "assets").glob("*.svg"):
        text = svg.read_text()
        assert "Gaurav" not in text
