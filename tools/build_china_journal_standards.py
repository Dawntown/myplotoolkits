#!/usr/bin/env python3
"""Build visual standards from existing palette families.

Creates 4 new standards:
1. China Heritage — merges china_main + china_light into neutral/accent ramps
2. China Selected 30 — uses china_selected_30 as accent colors
3. Nature Warm — merges nature_red + nature_orange
4. Nature Cool — merges nature_blue + nature_teal
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from colorsci import hex2rgb, rgb2hex, oklch, rgb2oklab, contrast, rgb_from_oklch
from build_standards import make_svg_sheet

def analyze_palette(hex_colors):
    """Get L, C, h stats for a palette."""
    lchs = [oklch(hex2rgb(h)) for h in hex_colors]
    Ls = [lch[0] for lch in lchs]
    Cs = [lch[1] for lch in lchs]
    hs = [lch[2] for lch in lchs]
    return {
        "L_range": (min(Ls), max(Ls)),
        "C_range": (min(Cs), max(Cs)),
        "h_avg": sum(hs) / len(hs),
        "colors": [{"hex": h, "L": lch[0], "C": lch[1], "h": lch[2]} for h, lch in zip(hex_colors, lchs)]
    }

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

def build_china_heritage():
    """Build China Heritage standard from china_main + china_light."""
    # Neutral: use china_light's muted tones as base (hue ~200°, low chroma)
    # Accent: use china_main's vibrant tones (mixed hues)

    # For neutral, pick a median hue from china_light (around 200-250°)
    neutral_hue = 220
    neutral_steps = generate_11_step_ramp(neutral_hue, chroma_peak=0.03, L_range=(0.975, 0.265))

    # For accent, pick the teal from china_main (#5DA39D, hue 189°)
    accent_hue = 189
    accent_steps = generate_11_step_ramp(accent_hue, chroma_peak=0.08, L_range=(0.975, 0.265))

    # Status colors from china_main colors
    # success: greenish (#5DA39D derivative)
    success_steps = generate_11_step_ramp(180, chroma_peak=0.07, L_range=(0.975, 0.265))
    # warning: orange (#EF845D derivative)
    warning_steps = generate_11_step_ramp(40, chroma_peak=0.10, L_range=(0.975, 0.265))
    # danger: red (#DD6B7B derivative)
    danger_steps = generate_11_step_ramp(13, chroma_peak=0.12, L_range=(0.975, 0.265))

    standard = {
        "_meta": {
            "standard_name": "china_heritage",
            "display_name": "China Heritage",
            "description": "Traditional Chinese aesthetic: soft celadon neutrals, jade-teal accent. Merges china_main + china_light.",
            "emotion": "elegant, cultural, harmonious",
            "use_cases": ["cultural reports", "Chinese elements", "heritage visualization"],
            "generated_by": "build_china_journal_standards.py"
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

def build_nature_warm():
    """Build Nature Warm standard from nature_red + nature_orange."""
    # Neutral: warm gray (hue ~40°, minimal chroma)
    neutral_hue = 40
    neutral_steps = generate_11_step_ramp(neutral_hue, chroma_peak=0.02, L_range=(0.975, 0.265))

    # Accent: orange-red blend (hue ~35°)
    accent_hue = 35
    accent_steps = generate_11_step_ramp(accent_hue, chroma_peak=0.13, L_range=(0.975, 0.265))

    # Status
    success_steps = generate_11_step_ramp(140, chroma_peak=0.08, L_range=(0.975, 0.265))
    warning_steps = generate_11_step_ramp(60, chroma_peak=0.11, L_range=(0.975, 0.265))
    danger_steps = generate_11_step_ramp(25, chroma_peak=0.14, L_range=(0.975, 0.265))

    standard = {
        "_meta": {
            "standard_name": "nature_warm",
            "display_name": "Nature Warm",
            "description": "Nature Portfolio warm palette: terracotta neutrals, coral-orange accent. Merges nature_red + nature_orange.",
            "emotion": "energetic, approachable, warm",
            "use_cases": ["life sciences", "health visualization", "warm-toned figures"],
            "generated_by": "build_china_journal_standards.py"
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

def build_nature_cool():
    """Build Nature Cool standard from nature_blue + nature_teal."""
    # Neutral: cool gray (hue ~240°)
    neutral_hue = 240
    neutral_steps = generate_11_step_ramp(neutral_hue, chroma_peak=0.02, L_range=(0.975, 0.265))

    # Accent: blue-teal blend (hue ~230°)
    accent_hue = 230
    accent_steps = generate_11_step_ramp(accent_hue, chroma_peak=0.10, L_range=(0.975, 0.265))

    # Status
    success_steps = generate_11_step_ramp(160, chroma_peak=0.08, L_range=(0.975, 0.265))
    warning_steps = generate_11_step_ramp(80, chroma_peak=0.10, L_range=(0.975, 0.265))
    danger_steps = generate_11_step_ramp(20, chroma_peak=0.13, L_range=(0.975, 0.265))

    standard = {
        "_meta": {
            "standard_name": "nature_cool",
            "display_name": "Nature Cool",
            "description": "Nature Portfolio cool palette: slate-blue neutrals, ocean accent. Merges nature_blue + nature_teal.",
            "emotion": "professional, trustworthy, calm",
            "use_cases": ["physical sciences", "data visualization", "cool-toned figures"],
            "generated_by": "build_china_journal_standards.py"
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
    import sys
    if len(sys.argv) < 2:
        print("Usage: python build_china_journal_standards.py <output_dir>")
        sys.exit(1)

    output_dir = Path(sys.argv[1])
    output_dir.mkdir(exist_ok=True)

    standards = [
        ("china_heritage", build_china_heritage()),
        ("nature_warm", build_nature_warm()),
        ("nature_cool", build_nature_cool()),
    ]

    for name, data in standards:
        # Write JSON
        json_path = output_dir / f"{name}.json"
        with open(json_path, "w") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"✓ {json_path}")

        # Generate SVG
        svg_path = output_dir / f"{name}_sheet.svg"
        make_svg_sheet(name, data, svg_path)
        print(f"✓ {svg_path}")

if __name__ == "__main__":
    main()
