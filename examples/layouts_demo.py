"""Create a publication-style multi-panel figure."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import plotoolkits as ptk


OUTPUT = Path("examples/_outputs")
OUTPUT.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(42)
x = np.linspace(0, 10, 200)

with ptk.context("journal"):
    fig, axes = ptk.create_figure_grid(nrows=2, ncols=2, width="double", sharex=False, sharey=False)
    axes = np.asarray(axes)
    axes[0, 0].plot(x, np.sin(x), color=ptk.get_palette("okabe_ito")[0], label="sin")
    axes[0, 1].scatter(rng.normal(size=120), rng.normal(size=120), s=12, color=ptk.get_palette("tol_bright")[1], label="scatter")
    image = axes[1, 0].imshow(rng.normal(size=(20, 20)), cmap=ptk.palette_to_cmap("blue_orange"))
    axes[1, 1].bar(["A", "B", "C", "D"], [2.4, 3.2, 1.8, 2.7], color=ptk.get_palette("tableau10", n=4))
    ptk.add_panel_labels(axes, labels=["A", "B", "C", "D"])
    ptk.annotate_grid(axes, row_labels=["Signals", "Summaries"], col_labels=["Curve", "Structure"])
    ptk.add_shared_legend(fig, axes, bbox_to_anchor=(0.5, 1.03))
    ptk.add_shared_colorbar(fig, image, axes[1, 0], label="Intensity")
    fig.savefig(OUTPUT / "layouts_demo.png")
    plt.close(fig)
