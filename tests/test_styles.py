from __future__ import annotations

import matplotlib as mpl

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
