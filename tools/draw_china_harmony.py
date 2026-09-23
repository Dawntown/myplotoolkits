#!/usr/bin/env python3
"""Draw all 60 Chinese color palettes sorted by harmony score."""

import json
import sys
from pathlib import Path

def main():
    # Load ranking
    with open("visual_standards/china_harmony_ranking.json") as f:
        ranking = json.load(f)

    # Load original palettes for hex values
    with open("src/plotoolkits/data/palette_list.json") as f:
        palettes = json.load(f)

    PAD = 20
    ROW_H = 50
    SWATCH_W = 50
    LABEL_W = 280
    SCORE_W = 120

    # Calculate dimensions
    max_colors = max(len(palettes[r["id"]]["hex"]) for r in ranking)
    palette_w = max_colors * SWATCH_W
    total_w = PAD + LABEL_W + PAD + palette_w + PAD + SCORE_W + PAD
    # Fix: header takes 80px, then 60 rows of ROW_H each, plus final PAD
    total_h = PAD + 80 + len(ranking) * ROW_H + PAD

    lines = []

    def add(s):
        lines.append(s)

    def text(x, y, content, size, color, weight=400, anchor="start"):
        import html
        content_escaped = html.escape(str(content))
        add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{content_escaped}</text>')

    # Header
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{total_h}" '
        f'viewBox="0 0 {total_w} {total_h}" style="background:#FAFAFA">')
    add('<style>text { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }</style>')

    text(PAD, PAD + 30, "中国色色板和谐度排名 · 60 套色板按和谐度排序", 20, "#1A1A1A", weight=700)
    text(PAD, PAD + 50, "和谐度 = 0.35×间距均匀度 + 0.25×饱和度均匀度 + 0.20×亮度跨度 + 0.20×区分度", 11, "#666666")

    y = PAD + 80

    # Draw each palette
    for rank, entry in enumerate(ranking, 1):
        pid = entry["id"]
        pal = palettes[pid]
        hex_colors = pal["hex"]
        name_cn = entry["name"]
        harmony = entry["harmony_score"]

        # Rank number
        text(PAD, y + 30, f"{rank}", 12, "#999999", anchor="start")

        # Palette name (Chinese + English + type)
        text(PAD + 30, y + 22, name_cn, 13, "#1A1A1A", weight=600)
        text(PAD + 30, y + 37, f"{pid} · {entry['type']}", 9, "#666666")

        # Color swatches
        x_swatch = PAD + LABEL_W + PAD
        for i, color in enumerate(hex_colors):
            add(f'<rect x="{x_swatch + i*SWATCH_W}" y="{y + 5}" width="{SWATCH_W}" height="{ROW_H - 10}" '
                f'fill="{color}" stroke="#CCCCCC" stroke-width="0.5"/>')

        # Harmony score
        x_score = PAD + LABEL_W + PAD + palette_w + PAD
        score_color = "#0A8A5E" if harmony > 0.65 else ("#D97706" if harmony > 0.60 else "#DC2626")
        text(x_score, y + 22, f"{harmony:.3f}", 14, score_color, weight=700)
        text(x_score, y + 37, f"间距={entry['spacing_uniformity']:.2f}", 8, "#666666")

        y += ROW_H

    add('</svg>')

    # Write SVG
    out_path = Path("src/plotoolkits/data/china_harmony_ranking.svg")
    with open(out_path, "w") as f:
        f.write("\n".join(lines))

    print(f"✓ Wrote {out_path} ({total_w}×{total_h})")
    print(f"  {len(ranking)} palettes, harmony range: {ranking[0]['harmony_score']:.3f} - {ranking[-1]['harmony_score']:.3f}")

if __name__ == "__main__":
    main()
