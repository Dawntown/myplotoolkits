from __future__ import annotations

import plotoolkits as ptk


def test_get_builtin_palette_by_name():
    colors = ptk.get_palette("okabe_ito", n=4)
    assert colors == ["#E69F00", "#56B4E9", "#009E73", "#F0E442"]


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
