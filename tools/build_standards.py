#!/usr/bin/env python3
"""Build three complete visual standards with OKLab ramps, semantic tokens, and SVG sheets.

Usage:
    python tools/build_standards.py output_dir/

Outputs for each standard:
    - {name}.json — full palette specification with metadata
    - {name}_sheet.svg — visual reference with swatches, contrast ratios, CVD notes
"""

import json
import sys
import numpy as np
from pathlib import Path
from colorsci import (
    rgb2oklab, oklab2rgb, oklch, rgb_from_oklch, srgb2lin, lin2srgb,
    hex2rgb, rgb2hex, contrast, deltaE_ok,
)

# ============================================================================
# OKLab ramp generator (constant hue, perceptually even lightness steps)
# ============================================================================

def oklch2rgb(L, C, h):
    """Wrapper for colorsci.rgb_from_oklch."""
    return rgb_from_oklch(L, C, h)

def rgb2oklch(rgb):
    """Wrapper for colorsci.oklch."""
    return oklch(rgb)

def build_neutral_ramp(hue_deg=270, chroma_peak=0.02, name="neutral"):
    """11-step neutral ramp (50-950) with minimal chroma."""
    L_STEPS = [0.9749, 0.9454, 0.8956, 0.8244, 0.7306, 0.6198, 0.5492, 0.4786, 0.4100, 0.3413, 0.2653]
    ramp = {}
    for i, step_num in enumerate([50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]):
        L = L_STEPS[i]
        # chroma peaks mid-ramp, falls to ends
        t = i / (len(L_STEPS) - 1)
        C = chroma_peak * (1 - abs(2 * t - 1))  # triangle envelope
        rgb = oklch2rgb(L, C, hue_deg)
        ramp[step_num] = {"hex": rgb2hex(rgb), "L": round(L, 4), "C": round(C, 4), "h": hue_deg}
    return {
        "name": name,
        "type": "sequential",
        "steps": ramp,
        "_note": f"Perceptually uniform 11-step neutral ramp, hue={hue_deg}°, minimal chroma.",
    }

def build_accent_ramp(hue_deg=240, chroma_500=0.15, name="accent"):
    """11-step accent ramp with constant hue, chroma peaking at 500."""
    L_STEPS = [0.9749, 0.9454, 0.8956, 0.8244, 0.7306, 0.6198, 0.5492, 0.4786, 0.4100, 0.3413, 0.2653]
    ramp = {}
    for i, step_num in enumerate([50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]):
        L = L_STEPS[i]
        t = i / (len(L_STEPS) - 1)
        # chroma envelope: peak at t=0.5 (step 500)
        C = chroma_500 * (1 - abs(2 * t - 1))
        rgb = oklch2rgb(L, C, hue_deg)
        ramp[step_num] = {"hex": rgb2hex(rgb), "L": round(L, 4), "C": round(C, 4), "h": hue_deg}
    return {
        "name": name,
        "type": "sequential",
        "steps": ramp,
        "_note": f"Accent ramp, hue={hue_deg}°, chroma peaks at 500={chroma_500}.",
    }

def build_status_ramp(hue_deg, chroma_500, name):
    """Status ramp (success/warning/danger) with same structure as accent."""
    return build_accent_ramp(hue_deg, chroma_500, name)

# ============================================================================
# Standard definitions: Frosted Lilac, Porcelain Jade, Neon Horizon
# ============================================================================

STANDARDS = {
    "frosted_lilac": {
        "display_name": "Frosted Lilac",
        "description": "Muted academic palette: soft gray-purple neutrals, periwinkle accent, accessible status colors. Optimized for journal figures and scientific reports.",
        "emotion": "calm, scholarly, restrained",
        "use_cases": ["journal papers", "conference posters", "technical reports"],
        "ramps": {
            "neutral": {"hue": 270, "chroma_peak": 0.015},  # gray with slight purple tint
            "accent": {"hue": 250, "chroma_500": 0.12},  # periwinkle blue
            "success": {"hue": 140, "chroma_500": 0.13},  # muted green
            "warning": {"hue": 60, "chroma_500": 0.14},  # amber
            "danger": {"hue": 15, "chroma_500": 0.16},  # muted red
        },
        "sequential_hue": 250,  # periwinkle
        "diverging": {"neg_hue": 250, "pos_hue": 15},  # blue to red
    },
    "porcelain_jade": {
        "display_name": "Porcelain Jade",
        "description": "Chinese traditional aesthetic: celadon greens, warm earth tones, jade accent. Inspired by Song dynasty ceramics and ink paintings.",
        "emotion": "serene, cultured, timeless",
        "use_cases": ["cultural visualization", "design with Chinese elements", "nature-inspired themes"],
        "ramps": {
            "neutral": {"hue": 120, "chroma_peak": 0.018},  # warm greenish gray
            "accent": {"hue": 160, "chroma_500": 0.14},  # jade/celadon
            "success": {"hue": 145, "chroma_500": 0.13},  # forest green
            "warning": {"hue": 50, "chroma_500": 0.15},  # golden amber
            "danger": {"hue": 20, "chroma_500": 0.14},  # cinnabar
        },
        "sequential_hue": 160,
        "diverging": {"neg_hue": 160, "pos_hue": 20},
    },
    "neon_horizon": {
        "display_name": "Neon Horizon",
        "description": "Tech-forward vibrant palette: deep indigo neutrals, electric violet accent, high-energy status colors. For dashboards, presentations, and digital interfaces.",
        "emotion": "dynamic, modern, energetic",
        "use_cases": ["presentations", "dashboards", "tech demos", "dark-mode UIs"],
        "ramps": {
            "neutral": {"hue": 240, "chroma_peak": 0.025},  # cool indigo gray
            "accent": {"hue": 280, "chroma_500": 0.18},  # electric violet
            "success": {"hue": 150, "chroma_500": 0.16},  # bright cyan-green
            "warning": {"hue": 70, "chroma_500": 0.17},  # vivid yellow
            "danger": {"hue": 10, "chroma_500": 0.19},  # hot pink-red
        },
        "sequential_hue": 280,
        "diverging": {"neg_hue": 200, "pos_hue": 10},  # cyan to pink
    },
}

# ============================================================================
# Build all standards
# ============================================================================

def readable_on(bg_hex, light="#FAFAFA", dark="#1A1A1A"):
    """Pick light or dark label color with better contrast on bg."""
    return light if contrast(light, bg_hex) > contrast(dark, bg_hex) else dark

def build_standard(key, spec):
    """Build one complete standard: ramps, semantic tokens, sequential, diverging."""
    ramps = {}
    for ramp_name, params in spec["ramps"].items():
        if ramp_name == "neutral":
            ramps[ramp_name] = build_neutral_ramp(params["hue"], params["chroma_peak"], ramp_name)
        else:
            ramps[ramp_name] = build_status_ramp(params["hue"], params["chroma_500"], ramp_name)

    # Semantic tokens (map common roles to specific steps)
    neutral = ramps["neutral"]["steps"]
    accent = ramps["accent"]["steps"]
    semantic = {
        "page_bg": neutral["50"]["hex"],
        "subtle_bg": neutral["100"]["hex"],
        "component_bg": neutral["200"]["hex"],
        "border": neutral["300"]["hex"],
        "border_hover": neutral["400"]["hex"],
        "solid": accent["600"]["hex"],
        "solid_hover": accent["700"]["hex"],
        "text": neutral["900"]["hex"],
        "text_secondary": neutral["700"]["hex"],
        "link": accent["600"]["hex"],
        "link_hover": accent["700"]["hex"],
    }

    # Sequential palette (accent ramp, 6 steps)
    seq_steps = [50, 200, 400, 600, 800, 950]
    sequential = {
        "name": f"{key}_sequential",
        "hex": [accent[s]["hex"] for s in seq_steps],
        "type": "sequential",
        "_use": "heatmaps, ordered magnitude",
    }

    # Diverging palette (symmetric, monotonic)
    neg_ramp = ramps["accent"]["steps"]
    pos_ramp = ramps["danger"]["steps"]
    wing = [800, 600, 400, 300]
    diverging = {
        "name": f"{key}_diverging",
        "negative_strongest": neg_ramp["800"]["hex"],
        "negative": [neg_ramp[s]["hex"] for s in [600, 400, 300]],
        "neutral": neutral["50"]["hex"],
        "positive": [pos_ramp[s]["hex"] for s in [300, 400, 600]],
        "positive_strongest": pos_ramp["800"]["hex"],
        "steps": [neg_ramp[s]["hex"] for s in wing] + [neutral["50"]["hex"]] + [pos_ramp[s]["hex"] for s in reversed(wing)],
        "type": "diverging",
        "_use": "log-ratio, fold-change, signed scores",
        "_note": "Symmetric and monotonic in lightness; survives CVD as lightness ramp.",
    }

    # Verification: measure key contrast pairs
    verif = {
        "text_on_page": round(contrast(semantic["text"], semantic["page_bg"]), 2),
        "text_on_component": round(contrast(semantic["text"], semantic["component_bg"]), 2),
        "solid_on_page": round(contrast(semantic["solid"], semantic["page_bg"]), 2),
        "link_on_page": round(contrast(semantic["link"], semantic["page_bg"]), 2),
    }

    return {
        "_meta": {
            "standard_name": key,
            "display_name": spec["display_name"],
            "description": spec["description"],
            "emotion": spec["emotion"],
            "use_cases": spec["use_cases"],
            "generated_by": "build_standards.py",
        },
        "ramps": ramps,
        "semantic_tokens": semantic,
        "sequential": sequential,
        "diverging": diverging,
        "verification": {
            "contrast_ratios": verif,
            "_note": "WCAG 2.1: 4.5:1 body text, 3:1 large text/UI, 7:1 AAA",
        },
    }

# ============================================================================
# SVG sheet generator (similar to ICLR make_sheet.py)
# ============================================================================

def make_svg_sheet(standard_key, data, out_path):
    """Generate visual reference SVG for one standard."""
    import html

    PAD = 20
    SW = 80  # swatch width
    y_cursor = PAD
    lines = []

    def add(s):
        lines.append(s)

    def text(x, y, content, size, color, weight=400, anchor="start", opacity=1.0):
        # Escape XML special characters
        content_escaped = html.escape(str(content))
        add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" '
            f'text-anchor="{anchor}" opacity="{opacity}">{content_escaped}</text>')

    meta = data["_meta"]
    neutral = data["ramps"]["neutral"]["steps"]

    # Title
    add(f'<text x="{PAD}" y="{y_cursor + 30}" font-size="24" font-weight="700" fill="{neutral["950"]["hex"]}">{meta["display_name"]}</text>')
    y_cursor += 50
    add(f'<text x="{PAD}" y="{y_cursor}" font-size="11" fill="{neutral["700"]["hex"]}">{meta["description"]}</text>')
    y_cursor += 30

    # Ramps section
    text(PAD, y_cursor, "Ramps", 14, neutral["900"]["hex"], weight=600)
    y_cursor += 25

    for ramp_name in ["neutral", "accent", "success", "warning", "danger"]:
        ramp_steps = data["ramps"][ramp_name]["steps"]
        x = PAD
        for step_num in [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]:
            step_data = ramp_steps[str(step_num)]
            c = step_data["hex"]
            lab = readable_on(c)
            add(f'<rect x="{x}" y="{y_cursor}" width="{SW}" height="60" fill="{c}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
            text(x + SW/2, y_cursor + 20, str(step_num), 10, lab, weight=700, anchor="middle")
            text(x + SW/2, y_cursor + 35, c[1:], 8, lab, anchor="middle", opacity=0.9)
            x += SW
        text(PAD, y_cursor + 80, ramp_name, 11, neutral["700"]["hex"])
        y_cursor += 95

    # Semantic tokens
    y_cursor += 10
    text(PAD, y_cursor, "Semantic Tokens", 14, neutral["900"]["hex"], weight=600)
    y_cursor += 25
    sem = data["semantic_tokens"]
    for i, (token, hex_val) in enumerate(sem.items()):
        if i % 3 == 0 and i > 0:
            y_cursor += 60
        x = PAD + (i % 3) * 280
        add(f'<rect x="{x}" y="{y_cursor}" width="60" height="40" fill="{hex_val}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
        text(x + 70, y_cursor + 15, token, 10, neutral["800"]["hex"])
        text(x + 70, y_cursor + 30, hex_val, 8, neutral["600"]["hex"])
    y_cursor += 70

    # Sequential and diverging
    y_cursor += 10
    text(PAD, y_cursor, "Sequential & Diverging", 14, neutral["900"]["hex"], weight=600)
    y_cursor += 25

    # sequential
    seq = data["sequential"]["hex"]
    cw = (11 * SW) / len(seq)
    for i, c in enumerate(seq):
        add(f'<rect x="{PAD + i*cw:.1f}" y="{y_cursor}" width="{cw:.1f}" height="40" fill="{c}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
    text(PAD, y_cursor + 55, "sequential", 10, neutral["700"]["hex"])
    y_cursor += 75

    # diverging_set (if present) or fallback to legacy diverging
    if "diverging_set" in data:
        for div_name, div_data in data["diverging_set"].items():
            steps = div_data["steps"]
            cw2 = (11 * SW) / len(steps)
            for i, c in enumerate(steps):
                add(f'<rect x="{PAD + i*cw2:.1f}" y="{y_cursor}" width="{cw2:.1f}" height="40" fill="{c}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
            label = div_name + "  ·  " + div_data.get("_use", "")
            text(PAD, y_cursor + 55, label, 10, neutral["700"]["hex"])
            y_cursor += 75
    else:
        div = data["diverging"]["steps"]
        cw2 = (11 * SW) / len(div)
        for i, c in enumerate(div):
            add(f'<rect x="{PAD + i*cw2:.1f}" y="{y_cursor}" width="{cw2:.1f}" height="40" fill="{c}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
        text(PAD, y_cursor + 55, "diverging  ·  centre is neutral, survives CVD as lightness ramp", 10, neutral["700"]["hex"])
        y_cursor += 75

    # Categorical (if present)
    if "categorical" in data:
        y_cursor += 10
        text(PAD, y_cursor, "Categorical", 14, neutral["900"]["hex"], weight=600)
        y_cursor += 25
        cat_colors = data["categorical"]["hex"]
        cat_dE = data["categorical"].get("min_pairwise_dE_ok", "?")
        SW_cat = (11 * SW) // len(cat_colors)
        for i, c in enumerate(cat_colors):
            lab = readable_on(c)
            add(f'<rect x="{PAD + i*SW_cat}" y="{y_cursor}" width="{SW_cat}" height="52" fill="{c}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
            text(PAD + i*SW_cat + SW_cat//2, y_cursor + 30, c[1:], 8, lab, anchor="middle")
        text(PAD, y_cursor + 67, f"6 hue families  ·  min pairwise dE_ok={cat_dE}", 10, neutral["700"]["hex"])
        y_cursor += 85

    # Paired (if present)
    if "paired" in data:
        y_cursor += 10
        text(PAD, y_cursor, "Paired", 14, neutral["900"]["hex"], weight=600)
        y_cursor += 25
        paired_colors = data["paired"]["hex"]
        n_pairs = len(paired_colors) // 2
        SW_pair = (11 * SW) // n_pairs
        # Draw with thin gap between pairs
        for pair_i in range(n_pairs):
            light_c = paired_colors[pair_i * 2]
            dark_c = paired_colors[pair_i * 2 + 1]
            x_base = PAD + pair_i * SW_pair
            half_w = SW_pair // 2
            add(f'<rect x="{x_base}" y="{y_cursor}" width="{half_w}" height="52" fill="{light_c}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
            add(f'<rect x="{x_base + half_w}" y="{y_cursor}" width="{half_w}" height="52" fill="{dark_c}" stroke="{neutral["300"]["hex"]}" stroke-width="0.5"/>')
        text(PAD, y_cursor + 67, "Paired: [light, dark] × 6 hue families  ·  compare two groups per category", 10, neutral["700"]["hex"])
        y_cursor += 85

    # Verification
    y_cursor += 10
    text(PAD, y_cursor, "Contrast Verification", 14, neutral["900"]["hex"], weight=600)
    y_cursor += 25
    verif = data["verification"]["contrast_ratios"]
    for pair, ratio in verif.items():
        text(PAD, y_cursor, f"{pair}: {ratio}:1", 10, neutral["700"]["hex"])
        y_cursor += 18

    # Final dimensions
    width = PAD + 11 * SW + PAD
    height = y_cursor + PAD

    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" style="background:{neutral["50"]["hex"]}">\n'
        f'<style>text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }}</style>\n'
        + "\n".join(lines) + "\n</svg>"
    )

    with open(out_path, "w") as f:
        f.write(svg)
    print(f"Wrote {out_path}")

# ============================================================================
# Main
# ============================================================================

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    out_dir = Path(sys.argv["1"])
    out_dir.mkdir(parents=True, exist_ok=True)

    for key, spec in STANDARDS.items():
        print(f"Building {key}...")
        data = build_standard(key, spec)

        json_path = out_dir / f"{key}.json"
        with open(json_path, "w") as f:
            json.dump(data, f, indent=2)
        print(f"Wrote {json_path}")

        svg_path = out_dir / f"{key}_sheet.svg"
        make_svg_sheet(key, data, svg_path)

    print(f"\nAll standards written to {out_dir}/")

if __name__ == "__main__":
    main()
