#!/usr/bin/env python3
"""Freeze and verify the approved UI design artifacts.

- Step 5 (OK 5.VAADIN): `--record` after the design artifacts are approved.
- 14B / 14D: `--verify` blocks any silent change to the design that the
  implementation was supposed to follow.
- Design delta: `--record --reopen --reason "..."` with the user's approval.

The baseline covers the Design System, the Visual Specs, the Interaction Specs,
the UI Technology Mapping and the approved screen assets. Re-recording an
existing baseline fails unless `--reopen` is given with a reason; the reason is
appended to the baseline history.

Domains without UI artifacts verify as `ui_scope: false` so the guard never
blocks a non-UI iteration.

Stdlib only. Exit codes: 0 = ok, 1 = changed/missing baseline, 2 = usage.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
from migrate_state import read_state, read_state_fields  # noqa: E402
from _metrics import record_event  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
SKIP_PARTS = {"target", ".git", "node_modules", "__pycache__", ".idea"}
UI_ROOT = Path("03 Design") / "UI"
UI_FILE = UI_ROOT / "design-system.yaml"
UI_FOLDERS = (
    UI_ROOT / "Visual Specs",
    UI_ROOT / "Interaction Specs",
    UI_ROOT / "Technology Mapping",
    UI_ROOT / "screens",
    UI_ROOT / "figma",
)
BASELINE_NAME = "ui-baseline.json"


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def read_field(lines: list[str], name: str) -> str:
    for line in lines:
        match = re.match(rf"^{re.escape(name)}:\s*(.*)$", line)
        if match:
            return match.group(1).split("#", 1)[0].strip().strip('"')
    return ""


def resolve_state(domain: str | None, state: Path | None) -> Path:
    if state:
        return state
    return paths.state_path(domain)


def ui_file_list(ui_root: Path) -> list[Path]:
    files: list[Path] = []
    design_system = ui_root / UI_FILE
    if design_system.is_file():
        files.append(design_system)
    for folder in UI_FOLDERS:
        root = ui_root / folder
        if not root.is_dir():
            continue
        files.extend(path for path in sorted(root.rglob("*")) if path.is_file())
    return files


def hash_ui(ui_root: Path) -> dict[str, str]:
    files: dict[str, str] = {}
    for path in ui_file_list(ui_root):
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        relative = path.relative_to(ui_root).as_posix()
        files[relative] = "sha256:" + hashlib.sha256(path.read_bytes()).hexdigest()
    return files


def verify_baseline(path: Path, files: dict[str, str]) -> dict:
    if not path.is_file():
        return {
            "ok": False,
            "errors": [f"baseline not found: {path}; record it after OK 5.VAADIN"],
            "added": [],
            "removed": [],
            "changed": [],
        }
    baseline = load_json(path).get("files", {})
    added = sorted(set(files) - set(baseline))
    removed = sorted(set(baseline) - set(files))
    changed = sorted(key for key in set(files) & set(baseline) if files[key] != baseline[key])
    errors = []
    if added:
        errors.append(f"added UI files: {added}")
    if removed:
        errors.append(f"removed UI files: {removed}")
    if changed:
        errors.append(f"changed UI files: {changed}")
    return {"ok": not errors, "errors": errors, "added": added, "removed": removed, "changed": changed}


def record_baseline(
    path: Path,
    files: dict[str, str],
    iteration: str,
    reopen_reason: str | None = None,
    step: str | None = None,
) -> dict:
    history: list[dict] = []
    if path.is_file():
        try:
            history = list(load_json(path).get("reopen", []))
        except (OSError, ValueError):
            history = []
    if reopen_reason:
        history.append(
            {
                "at": datetime.now().isoformat(timespec="seconds"),
                "step": step,
                "reason": reopen_reason,
            }
        )
    payload = {
        "iteration": iteration,
        "kind": "ui",
        "recorded_at": datetime.now().isoformat(timespec="seconds"),
        "files": files,
    }
    if history:
        payload["reopen"] = history
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    return payload


def baseline_path(state_path: Path, fields: dict) -> Path:
    iteration = fields.get("iteration", "").strip().strip('"')
    journal = fields.get("journal", "").strip().strip('"') or f"journal/{iteration}"
    return state_path.parent / journal / BASELINE_NAME


def verify_state(state_path: Path, fields: dict) -> dict:
    """Verify the UI baseline for a state file. Used by gate.py as a precondition."""
    root = paths.artifacts_root(state_path.parent)
    files = hash_ui(root)
    if not files:
        return {"ok": True, "ui_scope": False, "errors": [], "added": [], "removed": [], "changed": []}
    result = verify_baseline(baseline_path(state_path, fields), files)
    result["ui_scope"] = True
    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Freeze and verify the approved UI design artifacts.")
    parser.add_argument("--domain")
    parser.add_argument("--state", type=Path)
    parser.add_argument("--iteration")
    parser.add_argument("--journal-dir", type=Path)
    parser.add_argument("--root", type=Path, help="artifacts root override")
    parser.add_argument("--record", action="store_true")
    parser.add_argument("--verify", action="store_true")
    parser.add_argument("--reopen", action="store_true", help="re-record an existing baseline deliberately")
    parser.add_argument("--reason", help="why the UI baseline is reopened")
    parser.add_argument("--phase", default="elaboration")
    parser.add_argument("--step")
    args = parser.parse_args(argv)

    if args.record == args.verify:
        parser.error("use exactly one of --record or --verify")
    if args.reopen and not args.record:
        parser.error("--reopen requires --record")
    if args.reopen and not (args.reason or "").strip():
        parser.error("--reopen requires a non-empty --reason")

    state_path = resolve_state(args.domain, args.state)
    if not state_path.is_file():
        print(json.dumps({"ok": False, "errors": [f"missing {state_path}"]}, indent=2))
        return 1

    state = read_state(state_path)
    fields = read_state_fields(state["lines"])
    iteration = args.iteration or read_field(state["lines"], "iteration")
    step = args.step or read_field(state["lines"], "current_step")
    root = (args.root or paths.artifacts_root(state_path.parent)).resolve()
    files = hash_ui(root)
    if not files:
        print(
            json.dumps(
                {
                    "ok": True,
                    "ui_scope": False,
                    "iteration": iteration,
                    "artifacts_root": str(root),
                    "note": "no UI artifacts found; nothing to freeze",
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    path = args.journal_dir / BASELINE_NAME if args.journal_dir else baseline_path(state_path, fields)
    if args.record:
        if path.is_file() and not args.reopen:
            print(
                json.dumps(
                    {
                        "ok": False,
                        "baseline": str(path),
                        "errors": [f"baseline already exists: {path}; re-record with --reopen --reason"],
                    },
                    indent=2,
                )
            )
            return 1
        payload = record_baseline(
            path,
            files,
            iteration,
            args.reason.strip() if args.reopen else None,
            step,
        )
        record_event(
            state_path,
            {
                "tool": "ui_guard",
                "phase": args.phase,
                "step": step,
                "iteration": iteration,
                "kind": "ui",
                "ok": True,
                "reopen": bool(args.reopen),
            },
        )
        print(
            json.dumps(
                {
                    "ok": True,
                    "ui_scope": True,
                    "recorded": str(path),
                    "files": len(files),
                    "reopened": bool(args.reopen),
                    "reopen_count": len(payload.get("reopen", [])),
                },
                indent=2,
                ensure_ascii=False,
            )
        )
        return 0

    result = verify_baseline(path, files)
    result.update({"ui_scope": True, "iteration": iteration, "baseline": str(path), "files": len(files)})
    if not result["ok"]:
        record_event(
            state_path,
            {
                "tool": "ui_guard",
                "phase": args.phase,
                "step": step,
                "iteration": iteration,
                "kind": "ui",
                "ok": False,
                "errors": len(result["errors"]),
            },
        )
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
