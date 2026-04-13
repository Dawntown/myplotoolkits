"""Compare figure styles for different communication settings."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import plotoolkits as ptk


OUTPUT = Path("examples/_outputs")
OUTPUT.mkdir(parents=True, exist_ok=True)

x = np.linspace(0, 2 * np.pi, 200)
signal = np.sin(x)
trend = np.cos(x / 2)

for style_name in ["journal", "presentation", "poster"]:
    with ptk.context(style_name):
        fig, ax = plt.subplots()
        ax.plot(x, signal, label="signal")
        ax.plot(x, trend, label="trend")
        ax.set_title(f"{style_name.title()} style")
        ax.set_xlabel("Time")
        ax.set_ylabel("Response")
        ax.legend()
        fig.savefig(OUTPUT / f"style_{style_name}.png")
        plt.close(fig)
