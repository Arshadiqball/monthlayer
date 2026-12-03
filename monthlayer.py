"""A prompt layer is kept only when the text names March."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['fossilprompt']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import fossilprompt

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, content):
    root = Path(directory) / "layers"
    fossilprompt.init_layers(root)
    try:
        fossilprompt.commit_layer(root, content, "lease")
    except ValueError as exc:
        return _refuse(str(exc))
    if "March" not in content:
        return _refuse("month missing")
    return _keep(directory, "March")
