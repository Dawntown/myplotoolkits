from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

import plotoolkits as ptk


def test_missing_font_path_falls_back_without_failure():
    loaded = ptk.register_fonts([Path("/tmp/plotoolkits-font-does-not-exist.ttf")])
    assert loaded == []
    assert ptk.preferred_font(["Definitely Missing Font", "sans-serif"]) == "sans-serif"


def test_apply_font_to_axis_updates_axis_text():
    figure, axis = plt.subplots()
    axis.set_title("Title")
    ptk.apply_font_to_axis(axis, family="DejaVu Sans")
    assert axis.title.get_fontfamily() == ["DejaVu Sans"]
    plt.close(figure)
