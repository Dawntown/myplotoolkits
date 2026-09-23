#!/usr/bin/env python3
"""Quick example: use the three visual standards in plotoolkits.

This script demonstrates how to:
1. Load a visual standard JSON
2. Extract semantic tokens and ramps
3. Use them in a matplotlib figure
"""

import json
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Add src to path for local dev
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

import plotoolkits as ptk

# ============================================================================
# Example 1: Use semantic tokens from Frosted Lilac
# ============================================================================

with open(Path(__file__).parent.parent / "src/plotoolkits/data/frosted_lilac.json") as f:
    frosted = json.load(f)

tokens = frosted["semantic_tokens"]

fig, ax = plt.subplots(figsize=(8, 5))
fig.patch.set_facecolor(tokens["page_bg"])
ax.set_facecolor(tokens["subtle_bg"])

x = np.linspace(0, 2 * np.pi, 100)
ax.plot(x, np.sin(x), color=frosted["ramps"]["accent"]["steps"]["600"]["hex"], linewidth=2, label="sin(x)")
ax.plot(x, np.cos(x), color=frosted["ramps"]["success"]["steps"]["600"]["hex"], linewidth=2, label="cos(x)")

ax.set_xlabel("x", color=tokens["text"])
ax.set_ylabel("y", color=tokens["text"])
ax.set_title("Frosted Lilac Standard", color=tokens["text"], fontweight="bold")
ax.legend(facecolor=tokens["component_bg"], edgecolor=tokens["border"])
ax.tick_params(colors=tokens["text_secondary"])

# Set spines color
for spine in ax.spines.values():
    spine.set_color(tokens["border"])

plt.tight_layout()
plt.savefig("frosted_lilac_example.png", dpi=150, facecolor=tokens["page_bg"])
print(f"✓ Saved frosted_lilac_example.png")
plt.close()

# ============================================================================
# Example 2: Use diverging palette from Porcelain Jade
# ============================================================================

with open(Path(__file__).parent.parent / "src/plotoolkits/data/porcelain_jade.json") as f:
    jade = json.load(f)

diverging = jade["diverging"]["steps"]
cmap = ptk.palette_to_cmap(diverging, name="porcelain_jade_diverging")

data = np.random.randn(20, 20)
fig, ax = plt.subplots(figsize=(7, 6))
fig.patch.set_facecolor(jade["semantic_tokens"]["page_bg"])

im = ax.imshow(data, cmap=cmap, aspect="auto", vmin=-3, vmax=3)
cbar = plt.colorbar(im, ax=ax)
cbar.set_label("Value", color=jade["semantic_tokens"]["text"])
cbar.ax.tick_params(colors=jade["semantic_tokens"]["text_secondary"])

ax.set_title("Porcelain Jade Diverging Palette", color=jade["semantic_tokens"]["text"], fontweight="bold")
ax.tick_params(colors=jade["semantic_tokens"]["text_secondary"])

plt.tight_layout()
plt.savefig("porcelain_jade_example.png", dpi=150, facecolor=jade["semantic_tokens"]["page_bg"])
print(f"✓ Saved porcelain_jade_example.png")
plt.close()

# ============================================================================
# Example 3: Use sequential palette from Neon Horizon
# ============================================================================

with open(Path(__file__).parent.parent / "src/plotoolkits/data/neon_horizon.json") as f:
    neon = json.load(f)

sequential = neon["sequential"]["hex"]

fig, ax = plt.subplots(figsize=(7, 5))
fig.patch.set_facecolor(neon["semantic_tokens"]["page_bg"])
ax.set_facecolor(neon["semantic_tokens"]["subtle_bg"])

for i, color in enumerate(sequential):
    ax.bar(i, (i + 1) * 10, color=color, edgecolor=neon["semantic_tokens"]["border"])

ax.set_xlabel("Step", color=neon["semantic_tokens"]["text"])
ax.set_ylabel("Value", color=neon["semantic_tokens"]["text"])
ax.set_title("Neon Horizon Sequential Palette", color=neon["semantic_tokens"]["text"], fontweight="bold")
ax.tick_params(colors=neon["semantic_tokens"]["text_secondary"])

for spine in ax.spines.values():
    spine.set_color(neon["semantic_tokens"]["border"])

plt.tight_layout()
plt.savefig("neon_horizon_example.png", dpi=150, facecolor=neon["semantic_tokens"]["page_bg"])
print(f"✓ Saved neon_horizon_example.png")
plt.close()

# ============================================================================
# Example 4: Use plotoolkits families API
# ============================================================================

print("\n=== plotoolkits families ===")
for family in ptk.list_families():
    palettes = ptk.get_family(family)
    print(f"{family:10s} {len(palettes):2d} palettes")

print("\n=== plotoolkits standards ===")
for std in ptk.list_standards():
    meta = ptk.get_standard_metadata(std)
    print(f"{std:16s} | {meta['display_name']:16s} | {meta['emotion']}")

print("\n=== Done ===")
print("Three example figures saved:")
print("  - frosted_lilac_example.png")
print("  - porcelain_jade_example.png")
print("  - neon_horizon_example.png")
