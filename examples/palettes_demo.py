"""Generate a compact palette overview figure."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt

import plotoolkits as ptk


OUTPUT = Path("examples/_outputs")
OUTPUT.mkdir(parents=True, exist_ok=True)


fig, axes = plt.subplots(3, 1, figsize=(8, 3.6), constrained_layout=True)
palette_specs = [
    ("okabe_ito", "builtin", "Okabe-Ito"),
    ("blue_orange", "builtin", "Blue-Orange"),
    ("seq08", "ctc", "CTC Amber Dawn"),
]

for ax, (name, source, title) in zip(axes, palette_specs):
    ptk.preview_palette(name, source=source, title=title, ax=ax)

fig.savefig(OUTPUT / "palettes_demo.png")
