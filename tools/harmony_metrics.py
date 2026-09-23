#!/usr/bin/env python3
"""Calculate harmony metrics for color palettes.

Harmony is measured by:
1. Perceptual spacing uniformity (variance of consecutive dE_ok distances)
2. Chroma uniformity (variance of chroma across colors)
3. Lightness span (range of lightness values)
4. Average pairwise dE_ok (distinguishability)

A harmonious palette has:
- Even perceptual spacing (low variance)
- Similar chroma levels (low variance)
- Good lightness span (diverse but not extreme)
- Sufficient distinguishability (dE_ok > 2.0 between pairs)
"""

import numpy as np
from colorsci import hex2rgb, rgb2oklab, oklch, deltaE_ok

def compute_harmony_score(hex_colors):
    """Compute harmony metrics for a list of hex colors.

    Returns dict with:
        spacing_uniformity: 1 / (1 + variance of consecutive dE_ok) — higher is better
        chroma_uniformity: 1 / (1 + variance of chroma) — higher is better
        lightness_span: range of L values (0-1) — moderate is best
        avg_distinguishability: mean pairwise dE_ok — higher is better
        harmony_score: weighted composite score (0-1)
    """
    if len(hex_colors) < 2:
        return {"error": "need at least 2 colors"}

    # Convert to OKLab
    labs = [rgb2oklab(hex2rgb(c)) for c in hex_colors]
    Ls = [lab[0] for lab in labs]

    # Get chroma values
    chromas = [oklch(hex2rgb(c))[1] for c in hex_colors]

    # 1. Spacing uniformity: variance of consecutive dE_ok
    consecutive_dEs = []
    for i in range(len(hex_colors) - 1):
        dE = deltaE_ok(hex_colors[i], hex_colors[i+1])
        consecutive_dEs.append(dE)

    if len(consecutive_dEs) > 1:
        spacing_var = np.var(consecutive_dEs)
        spacing_uniformity = 1.0 / (1.0 + spacing_var)
    else:
        spacing_uniformity = 1.0

    # 2. Chroma uniformity: variance of chroma
    chroma_var = np.var(chromas)
    chroma_uniformity = 1.0 / (1.0 + chroma_var * 100)  # scale up variance for sensitivity

    # 3. Lightness span
    lightness_span = max(Ls) - min(Ls)
    # Ideal span is around 0.4-0.7 (diverse but not extreme)
    # Penalize both too narrow and too wide
    if lightness_span < 0.3:
        span_score = lightness_span / 0.3
    elif lightness_span > 0.8:
        span_score = 1.0 - (lightness_span - 0.8) / 0.2
    else:
        span_score = 1.0
    span_score = max(0, span_score)

    # 4. Average distinguishability
    pairwise_dEs = []
    for i in range(len(hex_colors)):
        for j in range(i+1, len(hex_colors)):
            dE = deltaE_ok(hex_colors[i], hex_colors[j])
            pairwise_dEs.append(dE)

    avg_dE = np.mean(pairwise_dEs)
    # Good distinguishability is dE > 10, excellent > 20
    distinguishability_score = min(1.0, avg_dE / 20.0)

    # Composite harmony score (weighted)
    harmony_score = (
        0.35 * spacing_uniformity +
        0.25 * chroma_uniformity +
        0.20 * span_score +
        0.20 * distinguishability_score
    )

    return {
        "spacing_uniformity": round(spacing_uniformity, 3),
        "chroma_uniformity": round(chroma_uniformity, 3),
        "lightness_span": round(lightness_span, 3),
        "span_score": round(span_score, 3),
        "avg_distinguishability": round(avg_dE, 1),
        "dist_score": round(distinguishability_score, 3),
        "harmony_score": round(harmony_score, 3),
        "_consecutive_dEs": [round(d, 1) for d in consecutive_dEs],
        "_chromas": [round(c, 3) for c in chromas],
        "_lightnesses": [round(L, 3) for L in Ls],
    }

if __name__ == "__main__":
    # Test with example palettes
    test_palettes = {
        "uniform": ["#FF0000", "#FF3300", "#FF6600", "#FF9900", "#FFCC00", "#FFFF00"],
        "random": ["#FF0000", "#00FF00", "#0000FF", "#FFFF00", "#FF00FF", "#00FFFF"],
        "narrow": ["#888888", "#999999", "#AAAAAA", "#BBBBBB"],
    }

    for name, colors in test_palettes.items():
        score = compute_harmony_score(colors)
        print(f"{name:10s} harmony={score['harmony_score']:.3f} | spacing={score['spacing_uniformity']:.3f} chroma={score['chroma_uniformity']:.3f} span={score['lightness_span']:.3f} dE={score['avg_distinguishability']:.1f}")
