import json
import warnings
from typing import Optional, Dict, Any, List
import pandas as pd
from importlib import resources


def _resource_path(filename: str) -> Optional[str]:
    try:
        return str(resources.files("plotoolkits") / "data" / filename)
    except Exception:
        return None

def _read_json(filename: str) -> Optional[Any]:
    path = _resource_path(filename)
    if path is None:
        return None
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def list_colors() -> pd.DataFrame:
    raw = _read_json("chinacolor.json")
    if raw is None:
        raise FileNotFoundError("chinacolor.json not found in package data.")
    df = pd.DataFrame(raw)
    return df[['color_id', 'name', 'hex', 'group_id', 'subgroup_id']]


def list_palettes() -> pd.DataFrame:
    pdata = _read_json("palette_list.json")
    if pdata is None:
        raise FileNotFoundError("palette_list.json not found in package data.")
    records = pd.DataFrame(pdata).T
    return records

def get_palette_dict() -> Optional[Dict[str, Any]]:
    pdata = _read_json("palette_list.json")
    if isinstance(pdata, dict):
        return pdata
    return None


