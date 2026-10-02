from __future__ import annotations

import json
from pathlib import Path

import plotoolkits as ptk


def test_get_builtin_palette_by_name():
    data_path = Path(ptk.__file__).parent / "data" / "good_start.json"
    roles = json.loads(data_path.read_text(encoding="utf-8"))["figure_roles"]["categorical_series"]
    expected = [roles[f"series_{i}"]["hex"] for i in range(1, 7)]
    assert ptk.get_palette("good_start", source="builtin") == expected
    assert ptk.get_palette("good_start", n=4, source="builtin") == expected[:4]


def test_get_ctc_palette_by_index():
    colors = ptk.get_palette(1, n=5, source="ctc")
    assert len(colors) == 5
    assert all(color.startswith("#") for color in colors)


def test_adjust_color_and_interpolation():
    assert ptk.adjust_color("#336699", lightness=0.1).startswith("#")
    interpolated = ptk.interpolate_colors(["#000000", "#FFFFFF"], n=3)
    assert interpolated == ["#000000", "#808080", "#FFFFFF"]


def test_palette_listing_contains_builtin_and_ctc():
    df = ptk.list_available_palettes()
    assert "source" in df.columns
    assert {"builtin", "ctc"}.issubset(set(df["source"]))


def test_family_palettes_are_available_as_builtins():
    assert ptk.get_palette("nature_blue", n=3) == ["#15274E", "#1B4581", "#2C68A5"]
    assert len(ptk.get_palette("china_selected_30")) == 30
