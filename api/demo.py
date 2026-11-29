"""Public demo mode: read-only API, no LLM calls, MLflow runs served from a snapshot.

Enabled with TALENTLENS_DEMO_MODE=1 (set on the hosted demo only).
"""
import json
import os
from pathlib import Path

DEMO_MODE = os.getenv("TALENTLENS_DEMO_MODE", "0") == "1"
DISABLED_MSG = (
    "This is the public read-only demo, so the AI agent and HITL overrides are turned off. "
    "Run TalentLens locally from the GitHub repo to use them."
)
_SNAPSHOT = Path(__file__).parent / "demo_snapshots" / "model_runs.json"


def model_runs_snapshot():
    return json.loads(_SNAPSHOT.read_text())
