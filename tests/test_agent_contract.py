from __future__ import annotations

import json
from pathlib import Path

import pytest


ROOT = Path(__file__).parents[1]


def test_agent_example_and_schema_are_valid_json():
    example = json.loads((ROOT / "AI_PLOT_SPEC.example.json").read_text())
    schema = json.loads((ROOT / "plotoolkits_call.schema.json").read_text())
    assert example["preview"]["dpi"] < example["export"]["dpi"]
    assert schema["properties"]["export"]["properties"]["figures_dir"]


def test_agent_example_matches_schema_when_jsonschema_is_available():
    jsonschema = pytest.importorskip("jsonschema")
    example = json.loads((ROOT / "AI_PLOT_SPEC.example.json").read_text())
    schema = json.loads((ROOT / "plotoolkits_call.schema.json").read_text())
    jsonschema.validate(example, schema)
