from __future__ import annotations

from io import BytesIO
import struct

import matplotlib as mpl
import matplotlib.pyplot as plt
import pytest

import plotoolkits as ptk


def test_available_styles_contains_expected_presets():
    assert {"conference", "journal", "notebook", "poster", "presentation", "report"}.issubset(set(ptk.available_styles()))


def test_get_style_uses_palette_cycle():
    expected = ptk.get_palette("good_start", source="builtin")
    for style in ptk.available_styles():
        rc = ptk.get_style(style)
        assert rc["axes.prop_cycle"].by_key()["color"] == expected


def test_get_style_uses_resolved_font_families_for_glyph_fallback():
    rc = ptk.get_style("notebook")
    assert rc["font.family"] == ptk.font_chain()
    assert rc["font.family"] == rc["font.sans-serif"]


def test_context_temporarily_applies_style():
    original = mpl.rcParams["font.size"]
    with ptk.context("presentation"):
        assert mpl.rcParams["font.size"] == ptk.get_style("presentation")["font.size"]
    assert mpl.rcParams["font.size"] == original


def test_plotly_template_matches_style_palette_and_context_restores_default():
    pytest.importorskip("plotly")
    import plotly.io as pio

    previous = pio.templates.default
    template = ptk.get_plotly_template("notebook")
    assert list(template.layout.colorway) == ptk.get_palette("good_start")
    assert template.layout.autosize is False
    assert template.layout.width == round(6.2 * 96)
    with ptk.context("notebook"):
        assert pio.templates.default == "plotoolkits_notebook"
    assert pio.templates.default == previous


def test_plotly_context_restores_nested_template_and_explicit_palette():
    pytest.importorskip("plotly")
    import plotly.io as pio

    previous = pio.templates.default
    with ptk.context("notebook", palette="good_start"):
        outer = list(pio.templates["plotoolkits_notebook"].layout.colorway)
        with ptk.context("notebook", palette="tol_muted", plotly_overrides={"margin": {"t": 20}}):
            assert list(pio.templates["plotoolkits_notebook"].layout.colorway) == ptk.get_palette("tol_muted")
            assert pio.templates["plotoolkits_notebook"].layout.margin.t == 20
        assert list(pio.templates["plotoolkits_notebook"].layout.colorway) == outer
    assert pio.templates.default == previous


def test_use_style_sets_plotly_default():
    pytest.importorskip("plotly")
    import plotly.io as pio

    previous = pio.templates.default
    try:
        ptk.use_style("report")
        assert pio.templates.default == "plotoolkits_report"
        assert list(pio.templates[pio.templates.default].layout.colorway) == ptk.get_palette("good_start")
    finally:
        pio.templates.default = previous


def test_all_styles_separate_preview_and_export_dpi():
    for style in ptk.available_styles():
        rc = ptk.get_style(style)
        assert rc["figure.dpi"] < rc["savefig.dpi"]


def test_savefig_inherits_export_dpi():
    rc = ptk.get_style("presentation")
    figure = plt.figure(figsize=(2.0, 1.0))
    try:
        output = BytesIO()
        with mpl.rc_context({**rc, "savefig.bbox": None}):
            figure.savefig(output, format="png")
        width, height = struct.unpack(">II", output.getvalue()[16:24])
        assert (width, height) == (600, 300)
    finally:
        plt.close(figure)


def test_use_style_compatibility_alias():
    rc = ptk.use_style("presentation")
    assert rc["figure.dpi"] == 120
    assert rc["savefig.dpi"] == 300


def test_conference_context_preserves_palette_overrides_and_restores_settings():
    original = mpl.rcParams.copy()
    with ptk.context("conference", palette="tol_bright", overrides={"axes.labelsize": 11}):
        assert mpl.rcParams["axes.prop_cycle"].by_key()["color"] == ptk.get_palette("tol_bright")
        assert mpl.rcParams["axes.labelsize"] == 11
        assert mpl.rcParams["font.size"] == 10
        assert mpl.rcParams["xtick.labelsize"] == 9
        assert mpl.rcParams["lines.linewidth"] == 1.1
        assert not mpl.rcParams["axes.grid"]
    for key in ("axes.prop_cycle", "axes.labelsize", "font.size", "lines.linewidth", "axes.grid"):
        assert mpl.rcParams[key] == original[key]


def test_conference_geometry_uses_final_width_in_inches():
    assert ptk.get_style("conference")["figure.figsize"] == pytest.approx((8.6 / 2.54, 6 / 2.54))
    assert ptk.get_style("conference", aspect=0.5)["figure.figsize"] == pytest.approx((8.6 / 2.54, 4.3 / 2.54))
    assert ptk.get_style("conference", width=5.5, nrows=2, ncols=2, aspect=0.5)["figure.figsize"] == (5.5, 2.75)


def test_conference_seaborn_theme_keeps_preset_authority(monkeypatch):
    sns = pytest.importorskip("seaborn")
    calls = []
    monkeypatch.setattr(sns, "set_theme", lambda **kwargs: calls.append(kwargs))
    with mpl.rc_context():
        ptk.use("conference", use_seaborn=True)
        assert calls == [{"style": "ticks"}]
        assert mpl.rcParams["axes.linewidth"] == 0.7
        assert not mpl.rcParams["axes.grid"]


def test_conference_exports_pdf_and_png_at_requested_geometry():
    with ptk.context("conference", width=2, aspect=0.5, overrides={"savefig.bbox": None}):
        figure, ax = plt.subplots()
        try:
            ax.plot([0, 1], [0, 1], label="Result")
            for extension in ("pdf", "png"):
                output = BytesIO()
                figure.savefig(output, format=extension)
                content = output.getvalue()
                if extension == "pdf":
                    assert content.startswith(b"%PDF-")
                    assert b"/MediaBox [ 0 0 144 72 ]" in content
                    assert b"/FontFile2" in content
                else:
                    assert struct.unpack(">II", content[16:24]) == (900, 450)
        finally:
            plt.close(figure)
