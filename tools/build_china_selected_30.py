#!/usr/bin/env python3
"""Build China Selected 30 visual standard.

This standard uses the 30-color curated Chinese traditional palette as
a qualitative color system with neutral ramps derived from the palette's
average characteristics.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from colorsci import hex2rgb, rgb2hex, oklch, rgb2oklab, contrast, rgb_from_oklch
from build_standards import make_svg_sheet

def generate_11_step_ramp(target_hue, chroma_peak=0.06, L_range=(0.975, 0.265)):
    """Generate an 11-step ramp (50-950) with given hue and chroma profile."""
    steps = {}
    labels = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]

    for i, label in enumerate(labels):
        t = i / (len(labels) - 1)  # 0..1

        # Lightness: linear from light to dark
        L = L_range[0] - t * (L_range[0] - L_range[1])

        # Chroma: peaks in middle, drops at extremes
        if t < 0.5:
            C = chroma_peak * (t * 2)  # ramp up
        else:
            C = chroma_peak * (2 - t * 2)  # ramp down
        C = max(0, C)

        # Convert OKLCH to RGB to hex
        rgb = rgb_from_oklch(L, C, target_hue)
        hex_val = rgb2hex(rgb)

        steps[str(label)] = {
            "hex": hex_val,
            "L": round(L, 4),
            "C": round(C, 4),
            "h": int(target_hue)
        }

    return steps

def build_china_selected_30():
    """Build China Selected 30 standard."""
    # Load the 30 colors
    with open("src/plotoolkits/data/family_china.json") as f:
        china = json.load(f)["palettes"]

    colors_30 = china["china_selected_30"]["hex"]

    # Neutral: warm gray (hue ~70°, minimal chroma) to complement the warm tones
    neutral_hue = 70
    neutral_steps = generate_11_step_ramp(neutral_hue, chroma_peak=0.02, L_range=(0.975, 0.265))

    # Accent: pick a mid-range teal from the collection (#5DA39D, hue 189°)
    accent_hue = 189
    accent_steps = generate_11_step_ramp(accent_hue, chroma_peak=0.08, L_range=(0.975, 0.265))

    # Status colors
    success_steps = generate_11_step_ramp(170, chroma_peak=0.07, L_range=(0.975, 0.265))
    warning_steps = generate_11_step_ramp(85, chroma_peak=0.11, L_range=(0.975, 0.265))
    danger_steps = generate_11_step_ramp(15, chroma_peak=0.13, L_range=(0.975, 0.265))

    standard = {
        "_meta": {
            "standard_name": "china_selected_30",
            "display_name": "China Selected 30",
            "description": "30 curated Chinese traditional colors spanning red-orange, yellow, teal, blue-purple, and purple-magenta families. For qualitative multi-category visualization.",
            "emotion": "diverse, vibrant, cultural",
            "use_cases": ["multi-category plots", "Chinese cultural themes", "qualitative data with many classes"],
            "generated_by": "build_china_selected_30.py"
        },
        "ramps": {
            "neutral": {"name": "neutral", "type": "sequential", "steps": neutral_steps},
            "accent": {"name": "accent", "type": "sequential", "steps": accent_steps},
            "success": {"name": "success", "type": "sequential", "steps": success_steps},
            "warning": {"name": "warning", "type": "sequential", "steps": warning_steps},
            "danger": {"name": "danger", "type": "sequential", "steps": danger_steps},
        },
        "semantic_tokens": {
            "page_bg": neutral_steps["50"]["hex"],
            "subtle_bg": neutral_steps["100"]["hex"],
            "component_bg": neutral_steps["200"]["hex"],
            "border": neutral_steps["300"]["hex"],
            "solid": accent_steps["600"]["hex"],
            "solid_hover": accent_steps["700"]["hex"],
            "text": neutral_steps["900"]["hex"],
            "text_secondary": neutral_steps["700"]["hex"],
            "link": accent_steps["600"]["hex"],
            "link_hover": accent_steps["700"]["hex"],
            "accent": accent_steps["600"]["hex"],
        },
        "qualitative_30": {
            "name": "china_selected_30",
            "hex": colors_30,
            "type": "qualitative",
            "_note": "30 traditional Chinese colors, organized by hue families for maximum distinguishability."
        },
        "sequential": {
            "hex": [accent_steps[k]["hex"] for k in ["100", "200", "300", "500", "700", "900"]],
        },
        "diverging": {
            "steps": [
                danger_steps["700"]["hex"],
                danger_steps["500"]["hex"],
                danger_steps["300"]["hex"],
                danger_steps["100"]["hex"],
                neutral_steps["100"]["hex"],
                success_steps["100"]["hex"],
                success_steps["300"]["hex"],
                success_steps["500"]["hex"],
                success_steps["700"]["hex"],
            ]
        },
        "verification": {
            "contrast_ratios": {
                "text_on_page": round(contrast(neutral_steps["900"]["hex"], neutral_steps["50"]["hex"]), 2),
                "text_on_component": round(contrast(neutral_steps["900"]["hex"], neutral_steps["200"]["hex"]), 2),
                "solid_on_page": round(contrast(accent_steps["600"]["hex"], neutral_steps["50"]["hex"]), 2),
                "link_on_page": round(contrast(accent_steps["600"]["hex"], neutral_steps["50"]["hex"]), 2),
            }
        }
    }

    return standard

def main():
    output_dir = Path("visual_standards")
    output_dir.mkdir(exist_ok=True)

    name = "china_selected_30"
    data = build_china_selected_30()

    # Write JSON
    json_path = output_dir / f"{name}.json"
    with open(json_path, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✓ {json_path}")

    # Generate SVG
    svg_path = output_dir / f"{name}_sheet.svg"
    make_svg_sheet(name, data, svg_path)
    print(f"✓ {svg_path}")

    # Move to src/plotoolkits/data/
    import shutil
    shutil.move(str(json_path), f"src/plotoolkits/data/{name}.json")
    shutil.move(str(svg_path), f"src/plotoolkits/data/{name}_sheet.svg")
    print(f"✓ Moved {name} to src/plotoolkits/data/")

if __name__ == "__main__":
    main()
