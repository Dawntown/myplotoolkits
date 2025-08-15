from __future__ import annotations
from typing import List, Optional, Dict, Any, Union
import warnings
import math
import pandas as pd
from .datasets import list_colors, get_palette_dict
from matplotlib.colors import LinearSegmentedColormap, to_hex
import matplotlib.pyplot as plt


def _load_palette_list_object() -> Optional[Any]:
    # 优先 JSON
    pdata = get_palette_dict()
    if isinstance(pdata, dict):
        return pdata
    return None


def _as_record(name_key: Optional[str], x: Any) -> Optional[Dict[str, Any]]:
    try:
        if isinstance(x, dict):
            get = x.get
        else:
            get = lambda k: getattr(x, k, None)
        return {
            "ElementName": name_key,
            "palette_name": get("palette_name"),
            "palette_name_e": get("palette_name_e"),
            "type": get("type"),
            "color_count": get("color_count"),
            "hex": get("hex"),
        }
    except Exception:
        return None


def _iter_palette_items(obj) -> List[Dict[str, Any]]:
    out: List[Dict[str, Any]] = []
    if obj is None:
        return out
    if isinstance(obj, dict):
        for k, x in obj.items():
            rec = _as_record(k, x)
            if rec:
                out.append(rec)
    elif isinstance(obj, list):
        for x in obj:
            rec = _as_record(None, x)
            if rec:
                out.append(rec)
    elif isinstance(obj, pd.DataFrame):
        cols = {c.lower(): c for c in obj.columns}
        def pick(name):
            key = name.lower()
            return obj[cols[key]] if key in cols else None
        rec_df = pd.DataFrame({
            "ElementName": pick("name"),
            "palette_name": pick("palette_name"),
            "palette_name_e": pick("palette_name_e"),
            "type": pick("type"),
            "color_count": pick("color_count"),
            "hex": pick("hex"),
        })
        for _, row in rec_df.iterrows():
            out.append({
                "ElementName": row.get("ElementName"),
                "palette_name": row.get("palette_name"),
                "palette_name_e": row.get("palette_name_e"),
                "type": row.get("type"),
                "color_count": row.get("color_count"),
                "hex": row.get("hex"),
            })
    return [r for r in out if r]


def _find_palette(palette: Union[int, str]) -> Dict[str, Any]:
    obj = _load_palette_list_object()
    items = _iter_palette_items(obj)
    if not items:
        raise RuntimeError("failed to load built-in palette list")

    if isinstance(palette, int):
        if palette < 1 or palette > len(items):
            raise ValueError(f"index out of range: {palette} (valid range 1-{len(items)})")
        return items[palette - 1]

    t = str(palette).strip().lower()
    for rec in items:
        if rec.get("ElementName") and str(rec["ElementName"]).lower() == t:
            return rec
    for rec in items:
        if rec.get("palette_name") and str(rec["palette_name"]).lower() == t:
            return rec
    for rec in items:
        if rec.get("palette_name_e") and str(rec["palette_name_e"]).lower() == t:
            return rec

    raise ValueError(f"palette not found: {palette}")


def _sample_continuous(hex_list: List[str], n: int) -> List[str]:
    cmap = LinearSegmentedColormap.from_list("ctc_tmp", hex_list, N=max(256, n))
    vals = [i / (n - 1 if n > 1 else 1) for i in range(n)]
    return [to_hex(cmap(v)) for v in vals]


def ctc_palette(
    type: str = "built_in",
    palette_name: Optional[Union[int, str]] = None,
    n: Optional[int] = None,
    direction: int = 1,
    color_pick: Optional[Dict[str, Any]] = None,
    show_colors: bool = False,
    palette_title: Optional[str] = None,
) -> List[str]:
    if type not in ("built_in", "custom"):
        raise ValueError("type must be 'built_in' or 'custom'")

    if type == "built_in":
        if palette_name is None:
            raise ValueError("built_in mode requires palette_name")
        rec = _find_palette(palette_name)
        base_colors = list(rec.get("hex") or [])
        base_colors = [str(c).upper() for c in base_colors]
        base_count = int(rec.get("color_count") or len(base_colors))
        ptype = str(rec.get("type") or "").lower()

        palette = base_colors
        if n is not None:
            if n > base_count:
                if ptype in ("sequential", "diverging"):
                    palette = _sample_continuous(base_colors, n)
                else:
                    palette = (base_colors * math.ceil(n / max(1, len(base_colors))))[:n]
            else:
                if ptype in ("sequential", "qualitative"):
                    palette = base_colors[:n]
                elif ptype == "diverging":
                    mid = math.ceil(base_count / 2)
                    left = base_colors[:mid][::-1]
                    right = base_colors[mid:]
                    merged = left + right
                    palette = merged[:n]
        if direction == -1:
            palette = list(reversed(palette))

        if show_colors:
            _show_palette(palette, title=palette_title or f"{rec.get('palette_name','')}/{rec.get('palette_name_e','')}")
        return palette

    df = list_colors()
    sel: List[str] = []
    if color_pick and color_pick.get("color_id"):
        ids = set(int(i) for i in color_pick["color_id"])
        sel.extend(df[df["color_id"].isin(ids)]["hex"].tolist())

    if color_pick and color_pick.get("group_info"):
        gi = color_pick["group_info"]
        groups = gi.get("group", [])
        subgroups = gi.get("subgroup", [])
        for idx, g in enumerate(groups):
            subs = subgroups[idx] if idx < len(subgroups) else [1, 2, 3, 4]
            if subs == -1 or subs == [-1]:
                subs = [4, 3, 2, 1]
            for s in subs:
                sel.extend(
                    df[(df["group_id"] == int(g)) & (df["color_id"] == int(s))]["hex"].tolist()
                )

    order_rule = (color_pick or {}).get("order", 1)
    if order_rule == 0:
        sel = sorted(set(sel))
    elif order_rule == -1:
        sel = list(dict.fromkeys(sel))[::-1]
    else:
        sel = list(dict.fromkeys(sel))

    if direction == -1:
        sel = sel[::-1]
    if show_colors:
        _show_palette(sel, title=palette_title or "custom")
    return sel


def _show_palette(colors: List[str], title: Optional[str] = None):
    fig, ax = plt.subplots(figsize=(max(4, len(colors) * 0.4), 1.2))
    ax.imshow([list(range(len(colors)))], cmap=LinearSegmentedColormap.from_list("ctc_show", colors), aspect="auto")
    ax.set_yticks([])
    ax.set_xticks([])
    if title:
        ax.set_title(title, fontsize=10)
    plt.tight_layout()
    plt.show()


def mpl_cmap(palette_name: Union[int, str], direction: int = 1) -> LinearSegmentedColormap:
    colors = ctc_palette(type="built_in", palette_name=palette_name, direction=direction)
    return LinearSegmentedColormap.from_list(f"ctc_{palette_name}", colors)


def sns_palette(palette_name: Union[int, str], n: Optional[int] = None, direction: int = 1) -> List[str]:
    try:
        import seaborn as sns  # noqa: F401
    except Exception:
        warnings.warn("seaborn not installed, will only return color list")
    colors = ctc_palette(type="built_in", palette_name=palette_name, n=n, direction=direction)
    return colors


def find_closest_color(color: str, topk: int = 1, return_name: bool = False) -> List[str]:
    df = list_colors()
    df["hex"] = df["hex"].str.upper()
    df["distance"] = df["hex"].apply(lambda x: color_distance(x, color))
    df = df.sort_values(by="distance", ascending=True)
    if return_name:
        return df[["hex", "name"]].head(topk).to_dict(orient="records")
    return df["hex"].head(topk).tolist()

def color_distance(color1: str, color2: str) -> float:
    return sum((int(color1[i:i+2], 16) - int(color2[i:i+2], 16)) ** 2 for i in range(1, 7, 2)) ** 0.5