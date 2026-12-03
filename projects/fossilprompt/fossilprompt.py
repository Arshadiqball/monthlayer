"""fossilprompt — check out an older prompt layer and run a fixture on it."""
from __future__ import annotations

import os
import subprocess
from pathlib import Path


def _git(root: Path, *args: str) -> str:
    env = os.environ.copy()
    env["GIT_AUTHOR_NAME"] = "uai"
    env["GIT_AUTHOR_EMAIL"] = "uai@example.com"
    env["GIT_COMMITTER_NAME"] = "uai"
    env["GIT_COMMITTER_EMAIL"] = "uai@example.com"
    result = subprocess.run(
        ["git", *args], cwd=root, check=True, env=env, capture_output=True, text=True
    )
    return result.stdout


def init_layers(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True)
    _git(root, "init")
    (root / "PROMPT.md").write_text("initial\n", encoding="utf-8")
    _git(root, "add", "PROMPT.md")
    _git(root, "commit", "-m", "initial")


def commit_layer(root: Path, content: str, message: str) -> str:
    if not content.strip() or not message.strip():
        raise ValueError("content and message required")
    current = (root / "PROMPT.md").read_text(encoding="utf-8")
    if current == content:
        raise ValueError("layer is unchanged")
    (root / "PROMPT.md").write_text(content, encoding="utf-8")
    _git(root, "add", "PROMPT.md")
    _git(root, "commit", "-m", message)
    return _git(root, "rev-parse", "HEAD").strip()


def checkout_layer(root: Path, rev: str) -> str:
    text = _git(root, "show", f"{rev}:PROMPT.md")
    (root / "PROMPT.md").write_text(text, encoding="utf-8")
    return text


def run_fixture(prompt: str, fixture) -> str:
    return fixture(prompt)
