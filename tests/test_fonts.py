from __future__ import annotations

from pathlib import Path
import warnings

import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest

import plotoolkits as ptk
from plotoolkits import fonts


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


def test_style_renders_chinese_when_cjk_font_is_installed():
    available = ptk.installed_font_names()
    if not available.intersection({"Noto Sans SC", "Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "SimHei"}):
        pytest.skip("no CJK font installed")

    with warnings.catch_warnings(record=True) as caught, mpl.rc_context():
        warnings.simplefilter("always")
        ptk.use_style("notebook")
        figure, axis = plt.subplots()
        axis.set_title("Arial ABC 中文标题")
        figure.canvas.draw()
        plt.close(figure)

    assert not [warning for warning in caught if "Glyph" in str(warning.message)]


def test_font_chain_prioritizes_arial_then_cjk(monkeypatch):
    monkeypatch.setattr(fonts, "installed_font_names", lambda: {"Arial", "Noto Sans CJK SC", "DejaVu Sans"})
    assert ptk.font_chain() == ["Arial", "Noto Sans CJK SC", "DejaVu Sans"]


def test_plotnine_uses_same_font_fallback_order():
    pytest.importorskip("plotnine")
    from plotnine import options

    original = options.base_family
    try:
        ptk.sync_plotnine_fonts(["Arial", "Noto Sans CJK SC"])
        assert options.base_family == ["Arial", "Noto Sans CJK SC"]
    finally:
        options.base_family = original
