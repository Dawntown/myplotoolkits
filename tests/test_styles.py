from __future__ import annotations

from io import BytesIO
import struct

import matplotlib as mpl
import matplotlib.pyplot as plt

import plotoolkits as ptk


def test_available_styles_contains_expected_presets():
    assert {"journal", "notebook", "poster", "presentation", "report"}.issubset(set(ptk.available_styles()))


def test_get_style_uses_palette_cycle():
    rc = ptk.get_style("journal", palette="okabe_ito")
    cycle = rc["axes.prop_cycle"].by_key()["color"]
    assert cycle[0] == "#E69F00"


def test_context_temporarily_applies_style():
    original = mpl.rcParams["font.size"]
    with ptk.context("presentation"):
        assert mpl.rcParams["font.size"] == ptk.get_style("presentation")["font.size"]
    assert mpl.rcParams["font.size"] == original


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
