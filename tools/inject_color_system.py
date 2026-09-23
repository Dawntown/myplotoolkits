#!/usr/bin/env python3
"""Inject categorical, paired, and diverging_set into visual standards.

Categorical: use source hex directly (already verified min dE >= 8.6).
  Do NOT re-derive darks via make_dark() — OKLab gamut clipping collapses
  warm hues (red h=28 and orange h=45 converge at L=0.48 in sRGB).

Paired: [make_light(rep), rep, make_light(rep), rep, ...] — same hue family,
  pastel light + saturated source as the dark half.

Diverging_set: primary diverging from the standard's own accent/danger ramps,
  plus extra cross-family diverging pairs from journal family colors.
"""

import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from colorsci import hex2rgb, oklch, rgb_from_oklch, rgb2hex, contrast, deltaE_ok

LIGHT_L = 0.86

with open("/home/xiaocheng/projects/myplotoolkits/src/plotoolkits/data/family_journal.json") as f:
    journal = json.load(f)["palettes"]


def make_light(hex_src, light_L=LIGHT_L, chroma_scale=0.45):
    L0, C0, h = oklch(hex2rgb(hex_src))
    C_use = max(C0, 0.06)
    return rgb2hex(rgb_from_oklch(light_L, C_use * chroma_scale, h))


def make_diverging(neg_steps, pos_steps, neutral_hex):
    wing = ["800", "600", "400", "300"]
    neg = [neg_steps[k]["hex"] for k in wing]
    pos = [pos_steps[k]["hex"] for k in reversed(wing)]
    return neg + [neutral_hex] + pos


def build_extra_div(neg_hexes, pos_hexes, neutral_hex):
    # Sort dark→light for neg wing, use first 4
    wing_n = sorted(neg_hexes, key=lambda h: oklch(hex2rgb(h))[0])[:4]
    wing_p = sorted(pos_hexes, key=lambda h: oklch(hex2rgb(h))[0])[:4]
    return wing_n + [neutral_hex] + list(reversed(wing_p))


def inject(data, reps, family_name, neg_ramp, pos_ramp, extra_divs=None):
    neutral_hex = data["ramps"]["neutral"]["steps"]["100"]["hex"]

    # Categorical: source reps directly
    categorical = list(reps)
    min_dE = min(
        deltaE_ok(categorical[i], categorical[j])
        for i in range(len(categorical)) for j in range(i+1, len(categorical))
    )

    # Paired: [light, dark, light, dark, ...] using source as the dark
    paired = []
    for h in reps:
        paired.append(make_light(h))
        paired.append(h)

    # Primary diverging
    neg_steps = data["ramps"][neg_ramp]["steps"]
    pos_steps = data["ramps"][pos_ramp]["steps"]
    div_set = {
        f"{neg_ramp}_vs_{pos_ramp}": {
            "steps": make_diverging(neg_steps, pos_steps, neutral_hex),
            "_use": f"{neg_ramp} (negative) vs {pos_ramp} (positive)",
            "_note": "Symmetric and monotonic in lightness; survives CVD as lightness ramp.",
        }
    }

    # Extra cross-family diverging
    if extra_divs:
        for label, (neg_h, pos_h) in extra_divs.items():
            div_set[label] = {
                "steps": build_extra_div(neg_h, pos_h, neutral_hex),
                "_use": label.replace("_", " "),
                "_note": "Symmetric and monotonic in lightness.",
            }

    data["categorical"] = {
        "hex": categorical,
        "family": family_name,
        "type": "qualitative",
        "min_pairwise_dE_ok": round(min_dE, 1),
        "_use": "Use in this order. Add shape/hatch channel for >6 series.",
    }
    data["paired"] = {
        "hex": paired,
        "type": "qualitative",
        "_use": "Light/dark of same hue. Compare two groups within each category (e.g. method A vs B across 6 conditions).",
        "_note": "Interleaved [light1, dark1, light2, dark2, ...]. Light at even indices, dark at odd.",
    }
    data["diverging_set"] = div_set
    if "diverging" in data:
        data["diverging"]["_superseded_by"] = "diverging_set"
    return data


def j(name, idx):
    return journal[name]["hex"][idx]


# ── china_heritage ────────────────────────────────────────────────────────────
# china_main colors, verified min dE_ok = 5.6 (gray-blue vs purple — they share
# low chroma which limits separation; acceptable given 6 distinct hue zones)
china_reps = ["#9AA7B1", "#5DA39D", "#EF845D", "#6F94CD", "#DD6B7B", "#A67EB7"]

ch_extra = {
    "teal_vs_rose": (
        [j("nature_teal",0), j("nature_teal",2), j("nature_teal",4), j("nature_teal",5)],
        [j("nature_red",0), j("nature_red",2), j("nature_red",4), j("nature_red",5)],
    ),
    "blue_vs_orange": (
        [j("nature_blue",0), j("nature_blue",2), j("nature_blue",4), j("nature_blue",5)],
        [j("nature_orange",0), j("nature_orange",2), j("nature_orange",4), j("nature_orange",5)],
    ),
}

path = "/home/xiaocheng/projects/myplotoolkits/src/plotoolkits/data/china_heritage.json"
with open(path) as f:
    data = json.load(f)
data = inject(data, china_reps, "china_heritage", "accent", "danger", ch_extra)
with open(path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"✓ china_heritage:  categorical min dE={data['categorical']['min_pairwise_dE_ok']}")


# ── nature_warm ───────────────────────────────────────────────────────────────
# 6 maximally-spread hues across the full 360° wheel, using journal family reps.
# red(28°) orange(45°) gold(84°) green(142°) teal(222°) purple(327°)
# Min pairwise dE_ok = 8.6 (verified; orange vs gold at ΔH=39°)
warm_reps = [
    j("nature_red",1),      # #862E27 h=28°
    j("nature_orange",1),   # #A24E24 h=45°
    j("nature_gold",1),     # #8C6E2B h=84°
    j("nature_green",1),    # #366632 h=142°
    j("nature_teal",1),     # #275B6C h=222°
    j("nature_purple",1),   # #662C66 h=327°
]

nw_extra = {
    "red_vs_green": (
        [j("nature_red",0), j("nature_red",2), j("nature_red",4), j("nature_red",5)],
        [j("nature_green",0), j("nature_green",2), j("nature_green",4), j("nature_green",5)],
    ),
    "orange_vs_teal": (
        [j("nature_orange",0), j("nature_orange",2), j("nature_orange",4), j("nature_orange",5)],
        [j("nature_teal",0), j("nature_teal",2), j("nature_teal",4), j("nature_teal",5)],
    ),
    "gold_vs_purple": (
        [j("nature_gold",0), j("nature_gold",2), j("nature_gold",4), j("nature_gold",5)],
        [j("nature_purple",0), j("nature_purple",2), j("nature_purple",4), j("nature_purple",5)],
    ),
}

path = "/home/xiaocheng/projects/myplotoolkits/src/plotoolkits/data/nature_warm.json"
with open(path) as f:
    data = json.load(f)
data = inject(data, warm_reps, "nature_warm", "accent", "success", nw_extra)
with open(path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"✓ nature_warm:     categorical min dE={data['categorical']['min_pairwise_dE_ok']}")


# ── nature_cool ───────────────────────────────────────────────────────────────
# blue(258°) teal(222°) green(142°) purple(327°) red(28°) gold(84°)
# Min pairwise dE_ok = 8.6 (blue vs teal, ΔH=36°), verified
cool_reps = [
    j("nature_blue",1),     # #1B4581 h=258°
    j("nature_teal",1),     # #275B6C h=222°
    j("nature_green",1),    # #366632 h=142°
    j("nature_purple",1),   # #662C66 h=327°
    j("nature_red",1),      # #862E27 h=28°
    j("nature_gold",1),     # #8C6E2B h=84°
]

nc_extra = {
    "blue_vs_red": (
        [j("nature_blue",0), j("nature_blue",2), j("nature_blue",4), j("nature_blue",5)],
        [j("nature_red",0), j("nature_red",2), j("nature_red",4), j("nature_red",5)],
    ),
    "teal_vs_orange": (
        [j("nature_teal",0), j("nature_teal",2), j("nature_teal",4), j("nature_teal",5)],
        [j("nature_orange",0), j("nature_orange",2), j("nature_orange",4), j("nature_orange",5)],
    ),
    "purple_vs_gold": (
        [j("nature_purple",0), j("nature_purple",2), j("nature_purple",4), j("nature_purple",5)],
        [j("nature_gold",0), j("nature_gold",2), j("nature_gold",4), j("nature_gold",5)],
    ),
}

path = "/home/xiaocheng/projects/myplotoolkits/src/plotoolkits/data/nature_cool.json"
with open(path) as f:
    data = json.load(f)
data = inject(data, cool_reps, "nature_cool", "accent", "danger", nc_extra)
with open(path, "w") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"✓ nature_cool:     categorical min dE={data['categorical']['min_pairwise_dE_ok']}")
