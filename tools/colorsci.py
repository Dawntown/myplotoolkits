"""Color science for the palette: OKLab/OKLCH conversion, WCAG contrast,
and perceptual spacing diagnostics on the colors extracted from Fig1.

Everything is computed in OKLab because HSL lightness is not perceptual;
evenly spaced HSL steps bunch at one end.
"""
import numpy as np

D65 = np.array([0.95047, 1.0, 1.08883])


def hex2rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=float) / 255.0


def rgb2hex(c):
    return "#" + "".join(f"{int(round(np.clip(v, 0, 1) * 255)):02X}" for v in c)


def srgb2lin(c):
    c = np.asarray(c, dtype=float)
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def lin2srgb(c):
    c = np.asarray(c, dtype=float)
    return np.where(c <= 0.0031308, c * 12.92, 1.055 * np.power(np.clip(c, 0, None), 1 / 2.4) - 0.055)


def rgb2oklab(rgb):
    lin = srgb2lin(rgb)
    M1 = np.array([[0.4122214708, 0.5363325363, 0.0514459929],
                   [0.2119034982, 0.6806995451, 0.1073969566],
                   [0.0883024619, 0.2817188376, 0.6299787005]])
    lms = M1 @ lin
    lms_ = np.cbrt(lms)
    M2 = np.array([[0.2104542553, 0.7936177850, -0.0040720468],
                   [1.9779984951, -2.4285922050, 0.4505937099],
                   [0.0259040371, 0.7827717662, -0.8086757660]])
    return M2 @ lms_


def oklab2rgb(lab):
    M2i = np.linalg.inv(np.array([[0.2104542553, 0.7936177850, -0.0040720468],
                                  [1.9779984951, -2.4285922050, 0.4505937099],
                                  [0.0259040371, 0.7827717662, -0.8086757660]]))
    M1i = np.linalg.inv(np.array([[0.4122214708, 0.5363325363, 0.0514459929],
                                  [0.2119034982, 0.6806995451, 0.1073969566],
                                  [0.0883024619, 0.2817188376, 0.6299787005]]))
    lms_ = M2i @ np.asarray(lab, dtype=float)
    return lin2srgb(M1i @ (lms_ ** 3))


def oklch(rgb):
    L, a, b = rgb2oklab(rgb)
    C = np.hypot(a, b)
    h = np.degrees(np.arctan2(b, a)) % 360
    return L, C, h


def rgb_from_oklch(L, C, h):
    hr = np.radians(h)
    return oklab2rgb([L, C * np.cos(hr), C * np.sin(hr)])


def rel_lum(rgb):
    lin = srgb2lin(rgb)
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(h1, h2):
    l1, l2 = rel_lum(hex2rgb(h1)), rel_lum(hex2rgb(h2))
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def deltaE_ok(h1, h2):
    """Euclidean distance in OKLab, scaled to approximate CIE dE (x100)."""
    return float(np.linalg.norm(rgb2oklab(hex2rgb(h1)) - rgb2oklab(hex2rgb(h2))) * 100)


# Colors extracted from Fig1.pdf by exact-RGB census (see census.py).
EXTRACTED_SRC = {
    "bg_white":        "#FFFFFF",
    "text_near_black": "#000000",
    "text_body":       "#414141",
    "gray_mid":        "#7D7D7D",
    "gray_light":      "#C8C8C8",
    "panel_gray":      "#F0F0F0",
    "fill_blue_1":     "#F0F5FA",
    "fill_blue_2":     "#C8DCF0",
    "fill_blue_3":     "#D2E1F5",
    "fill_blue_4":     "#BED7F0",
    "fill_blue_5":     "#C8E1F0",
    "fill_blue_6":     "#D2E6F5",
    "fill_blue_7":     "#DCEBF5",
    "fill_blue_8":     "#9BC3E6",
    "accent_navy":     "#1E5078",
    "deep_navy":       "#001E5F",
    "indigo_deep":     "#0F195A",
    "red_semantic":    "#B43C32",
    "red_saturated":   "#FF0000",
    "green_semantic":  "#00AF50",
}

if __name__ == '__main__':

    # ── colors extracted from Fig1.pdf (exact census values) ─────────────────────

    print("=== OKLCH of extracted colors ===")
    print(f"{'name':<18}{'hex':<9}{'L':>7}{'C':>7}{'h':>8}")
    print("-" * 50)
    for name, hx in EXTRACTED.items():
        L, C, h = oklch(hex2rgb(hx))
        print(f"{name:<18}{hx:<9}{L:7.4f}{C:7.4f}{h:8.1f}")

    print("\n\n=== PROBLEM: the light-blue fill family ===")
    fills = ["fill_blue_1", "fill_blue_2", "fill_blue_3", "fill_blue_4",
             "fill_blue_5", "fill_blue_6", "fill_blue_7", "fill_blue_8"]
    print("Perceptual lightness spread and pairwise distances (dE_ok, x100):")
    Lvals = [oklch(hex2rgb(EXTRACTED_SRC[f]))[0] for f in fills]
    print(f"  L range: {min(Lvals):.4f} .. {max(Lvals):.4f}   spread = {max(Lvals)-min(Lvals):.4f}")
    print(f"  L stdev: {np.std(Lvals):.5f}")
    print(f"\n{'pair':<40}{'dE_ok':>8}  verdict")
    for i in range(len(fills)):
        for j in range(i + 1, len(fills)):
            d = deltaE_ok(EXTRACTED_SRC[fills[i]], EXTRACTED_SRC[fills[j]])
            if d < 2.0:
                print(f"{fills[i]+' vs '+fills[j]:<40}{d:8.2f}  INDISTINGUISHABLE")

    print("\n\n=== contrast of key pairs (WCAG 2.1) ===")
    pairs = [("text_body", "bg_white"), ("gray_mid", "bg_white"),
             ("accent_navy", "bg_white"), ("red_semantic", "bg_white"),
             ("green_semantic", "bg_white"), ("bg_white", "accent_navy"),
             ("bg_white", "red_semantic"), ("bg_white", "green_semantic"),
             ("deep_navy", "fill_blue_2"), ("text_body", "fill_blue_2"),
             ("accent_navy", "fill_blue_2"), ("red_saturated", "bg_white"),
             ("red_semantic", "green_semantic")]
    for a, b in pairs:
        r = contrast(EXTRACTED_SRC[a], EXTRACTED_SRC[b])
        tag = "AAA" if r >= 7 else "AA" if r >= 4.5 else "AA-large" if r >= 3 else "FAIL"
        print(f"  {a:<16} on {b:<14} {r:6.2f}:1   {tag}")

    print("\n\n=== red saturation vs perceived lightness ===")
    for nm in ["red_semantic", "red_saturated", "green_semantic", "accent_navy"]:
        L, C, h = oklch(hex2rgb(EXTRACTED_SRC[nm]))
        print(f"  {nm:<16} {EXTRACTED_SRC[nm]}  L={L:.4f}  C={C:.4f}")
    print("\n  red_saturated and red_semantic at the same L would read as equal weight.")
    Ls = oklch(hex2rgb(EXTRACTED_SRC["red_saturated"]))[0]
    Lb = oklch(hex2rgb(EXTRACTED_SRC["red_semantic"]))[0]
    print(f"  L difference = {abs(Ls-Lb):.4f} -> the pure red reads lighter and louder.")

