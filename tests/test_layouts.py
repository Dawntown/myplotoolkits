from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pytest

import plotoolkits as ptk


def test_create_figure_grid_returns_expected_shape():
    fig, axes = ptk.create_figure_grid(nrows=2, ncols=2, squeeze=False)
    assert np.asarray(axes).shape == (2, 2)
    plt.close(fig)


def test_add_panel_labels_writes_text():
    fig, axes = plt.subplots(1, 2)
    ptk.add_panel_labels(axes, labels=["A", "B"])
    assert [text.get_text() for text in axes[0].texts] == ["A"]
    assert [text.get_text() for text in axes[1].texts] == ["B"]
    plt.close(fig)


def test_compose_svg_files_creates_output(tmp_path: Path):
    pytest.importorskip("svgutils")
    svg1 = tmp_path / "a.svg"
    svg2 = tmp_path / "b.svg"
    content = "<svg xmlns='http://www.w3.org/2000/svg' width='100pt' height='80pt'><rect width='100pt' height='80pt' fill='red'/></svg>"
    svg1.write_text(content, encoding="utf-8")
    svg2.write_text(content.replace("red", "blue"), encoding="utf-8")

    output = tmp_path / "combined.svg"
    ptk.compose_svg_files([str(svg1), str(svg2)], str(output), ncols=2, labels=["A", "B"])

    assert output.exists()
