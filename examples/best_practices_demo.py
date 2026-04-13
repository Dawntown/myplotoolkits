"""Demonstrate common scientific-visualization best practices."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import plotoolkits as ptk


OUTPUT = Path("examples/_outputs")
OUTPUT.mkdir(parents=True, exist_ok=True)

rng = np.random.default_rng(3)
x = np.arange(8)
y = rng.uniform(2, 8, size=8)
err = rng.uniform(0.2, 0.8, size=8)

with ptk.context("journal"):
    fig, axes = plt.subplots(1, 2, figsize=(8, 3), constrained_layout=True)

    axes[0].bar(x, y, color="#999999")
    axes[0].set_title("Less effective")
    axes[0].set_xlabel("Category")
    axes[0].set_ylabel("Value")

    palette = ptk.get_palette("okabe_ito", n=len(x))
    axes[1].bar(x, y, yerr=err, color=palette, edgecolor="black", linewidth=0.4, capsize=2)
    axes[1].set_title("Improved")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Value")
    axes[1].grid(axis="y", alpha=0.15)

    ptk.add_panel_labels(axes, labels=["A", "B"])
    fig.savefig(OUTPUT / "best_practices_demo.png")
    plt.close(fig)
