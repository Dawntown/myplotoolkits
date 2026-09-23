#!/usr/bin/env python3
"""Draw all three family palette sheets: science, journal, china."""

import json
import sys
from pathlib import Path

def draw_family_sheet(family_name: str, family_json_path: str, out_svg_path: str):
    """Draw a visual reference sheet for one family."""
    import html

    with open(family_json_path) as f:
        data = json.load(f)

    meta = data["_meta"]
    palettes = data["palettes"]

    PAD = 20
    ROW_H = 60
    SWATCH_W = 60
    LABEL_W = 200
    MAX_COLORS = 12

    # Calculate dimensions
    palette_w = MAX_COLORS * SWATCH_W
    total_w = PAD + LABEL_W + PAD + palette_w + PAD
    total_h = PAD + 100 + len(palettes) * ROW_H + PAD

    lines = []
    def add(s):
        lines.append(s)

    def text(x, y, content, size, color, weight=400, anchor="start"):
        content_escaped = html.escape(str(content))
        add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{content_escaped}</text>')

    # SVG header
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{total_w}" height="{total_h}" '
        f'viewBox="0 0 {total_w} {total_h}" style="background:#FAFAFA">')
    add('<style>text { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }</style>')

    # Title
    text(PAD, PAD + 30, f"{family_name.title()} Family Palettes", 24, "#1A1A1A", weight=700)
    text(PAD, PAD + 55, meta["description"], 12, "#666666")

    # If science family, show the removal note
    if "audit_note" in meta:
        text(PAD, PAD + 75, "Note: 7 palettes removed (available natively in matplotlib/seaborn)", 10, "#999999")

    y = PAD + 100

    # Draw each palette
    for pal_key, pal in palettes.items():
        # Palette name and type
        text(PAD, y + 25, pal["display_name"], 14, "#1A1A1A", weight=600)
        text(PAD, y + 42, f"{pal_key} · {pal['type']}", 9, "#999999")

        # Color swatches
        x_swatch = PAD + LABEL_W + PAD
        for i, color in enumerate(pal["hex"]):
            add(f'<rect x="{x_swatch + i*SWATCH_W}" y="{y + 5}" width="{SWATCH_W}" height="{ROW_H - 10}" '
                f'fill="{color}" stroke="#CCCCCC" stroke-width="0.5"/>')

        y += ROW_H

    add('</svg>')

    # Write
    with open(out_svg_path, "w") as f:
        f.write("\n".join(lines))

    return total_w, total_h, len(palettes)


def main():
    families = [
        ("science", "src/plotoolkits/data/family_science.json", "src/plotoolkits/data/family_science_sheet.svg"),
        ("journal", "src/plotoolkits/data/family_journal.json", "src/plotoolkits/data/family_journal_sheet.svg"),
        ("china", "src/plotoolkits/data/family_china.json", "src/plotoolkits/data/family_china_sheet.svg"),
    ]

    print("=== Drawing family sheets ===")
    for name, json_path, svg_path in families:
        w, h, n = draw_family_sheet(name, json_path, svg_path)
        print(f"✓ {name:8s}: {svg_path} ({w}×{h}, {n} palettes)")

    # Validate SVGs
    print("\n=== Validating SVGs ===")
    import xml.etree.ElementTree as ET
    for name, _, svg_path in families:
        try:
            tree = ET.parse(svg_path)
            root = tree.getroot()
            texts = len([e for e in root.iter() if 'text' in e.tag])
            rects = len([e for e in root.iter() if 'rect' in e.tag])
            print(f"✓ {name:8s}: valid XML, {texts} texts, {rects} rects")
        except ET.ParseError as e:
            print(f"✗ {name:8s}: {e}")


if __name__ == "__main__":
    main()
