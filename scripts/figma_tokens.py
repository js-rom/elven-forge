#!/usr/bin/env python3
"""Validate and emit the Figma token snapshot for UI Design v2.

The Figma library is the single source of truth for design tokens. The local
snapshot (`03 Design/UI/figma/tokens.figma.json`) is read-only evidence used by
`validate_step.py` offline and by the theme generator in 14B.

Commands:
  validate --ui-root <dir>            check the snapshot structure
  css --ui-root <dir> --out <file>    emit the `--ds-*` custom properties

Snapshot shape:
  {
    "source_of_truth": "figma",
    "file_key": "<library file key>",
    "captured_at": "YYYY-MM-DD",
    "collections": [
      {
        "name": "ds-color",
        "modes": ["Light"],
        "variables": [
          {"name": "primary", "type": "COLOR", "value": "#00288E", "description": "..."}
        ]
      }
    ]
  }

A variable reference is `<collection>/<variable.name>`, for example
`ds-color/primary`. CSS custom property names are derived from the collection:
ds-color -> --ds-<name>, ds-spacing -> --ds-space-<name>, ds-radius ->
--ds-radius-<name>, ds-elevation -> --ds-shadow-<name>, ds-typography ->
--ds-font-<name>, ds-breakpoints -> --ds-bp-<name>.

Stdlib only. Exit codes: 0 = ok, 1 = errors.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.dont_write_bytecode = True

UI_SUBDIR = Path("03 Design") / "UI"
SNAPSHOT_REL = UI_SUBDIR / "figma" / "tokens.figma.json"
TOKEN_REF_RE = re.compile(r"^[a-z0-9][a-z0-9-]*/[a-z0-9][a-z0-9-]*$")
COLLECTION_PREFIX = "ds-"
CSS_PREFIXES = {
    "color": "--ds-",
    "spacing": "--ds-space-",
    "radius": "--ds-radius-",
    "elevation": "--ds-shadow-",
    "typography": "--ds-font-",
    "breakpoints": "--ds-bp-",
}
HEX_COLOR_RE = re.compile(r"^#[0-9A-Fa-f]{6}(?:[0-9A-Fa-f]{2})?$")


def resolve_ui_root(ui_root: str | Path | None, domain: str | None = None) -> Path:
    if ui_root:
        return Path(ui_root)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import paths  # noqa: E402

    return paths.artifacts_root(paths.domain_dir(domain)) / UI_SUBDIR


def snapshot_path(ui_root: Path) -> Path:
    return ui_root / "figma" / "tokens.figma.json"


def validate_snapshot(snapshot: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(snapshot, dict):
        return ["tokens.figma.json: root must be an object"]
    if snapshot.get("source_of_truth") != "figma":
        errors.append("tokens.figma.json: source_of_truth must be 'figma'")
    if not str(snapshot.get("file_key") or "").strip():
        errors.append("tokens.figma.json: missing file_key")
    collections = snapshot.get("collections")
    if not isinstance(collections, list) or not collections:
        errors.append("tokens.figma.json: missing collections")
        return errors
    seen_collections: set[str] = set()
    seen_refs: set[str] = set()
    for c_index, collection in enumerate(collections, start=1):
        if not isinstance(collection, dict):
            errors.append(f"tokens.figma.json: collection {c_index} must be an object")
            continue
        name = str(collection.get("name") or "").strip()
        if not name:
            errors.append(f"tokens.figma.json: collection {c_index} has no name")
            continue
        if name in seen_collections:
            errors.append(f"tokens.figma.json: duplicate collection '{name}'")
        seen_collections.add(name)
        variables = collection.get("variables")
        if not isinstance(variables, list) or not variables:
            errors.append(f"tokens.figma.json: collection '{name}' has no variables")
            continue
        for v_index, variable in enumerate(variables, start=1):
            if not isinstance(variable, dict):
                errors.append(f"tokens.figma.json: {name} variable {v_index} must be an object")
                continue
            var_name = str(variable.get("name") or "").strip()
            value = str(variable.get("value") or "").strip()
            v_type = str(variable.get("type") or "").strip()
            if not var_name:
                errors.append(f"tokens.figma.json: {name} variable {v_index} has no name")
                continue
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", var_name):
                errors.append(
                    f"tokens.figma.json: {name}/{var_name} must be kebab-case"
                )
            if not value:
                errors.append(f"tokens.figma.json: {name}/{var_name} has no value")
            if not v_type:
                errors.append(f"tokens.figma.json: {name}/{var_name} has no type")
            if v_type == "COLOR" and value and not HEX_COLOR_RE.fullmatch(value):
                errors.append(
                    f"tokens.figma.json: {name}/{var_name} COLOR value '{value}' is not #RRGGBB"
                )
            ref = f"{name}/{var_name}"
            if not TOKEN_REF_RE.fullmatch(ref):
                errors.append(f"tokens.figma.json: invalid variable reference '{ref}'")
            if ref in seen_refs:
                errors.append(f"tokens.figma.json: duplicate variable reference '{ref}'")
            seen_refs.add(ref)
    return errors


def load_snapshot(ui_root: Path) -> tuple[dict | None, list[str]]:
    path = snapshot_path(ui_root)
    if not path.is_file():
        return None, [f"missing Figma token snapshot: {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return None, [f"tokens.figma.json: cannot read snapshot: {exc}"]
    return data, validate_snapshot(data)


def variable_index(snapshot: dict | None) -> dict[str, dict]:
    index: dict[str, dict] = {}
    if not isinstance(snapshot, dict):
        return index
    for collection in snapshot.get("collections") or []:
        if not isinstance(collection, dict):
            continue
        c_name = str(collection.get("name") or "").strip()
        for variable in collection.get("variables") or []:
            if not isinstance(variable, dict):
                continue
            v_name = str(variable.get("name") or "").strip()
            if c_name and v_name:
                index[f"{c_name}/{v_name}"] = variable
    return index


def css_var_name(collection: str, name: str) -> str:
    short = collection[len(COLLECTION_PREFIX):] if collection.startswith(COLLECTION_PREFIX) else collection
    short = short.strip("-")
    prefix = CSS_PREFIXES.get(short)
    if prefix is None:
        prefix = f"--ds-{short}-" if short else "--ds-"
    return f"{prefix}{name}"


def render_css(snapshot: dict) -> str:
    lines = [
        "/* GENERATED FROM FIGMA - DO NOT EDIT.",
        " * Source: 03 Design/UI/figma/tokens.figma.json",
        f" * Library file key: {snapshot.get('file_key', '')}",
        " * Regenerate with: python .agents/scripts/figma_tokens.py css --out <file>",
        " */",
        ":root {",
    ]
    for collection in snapshot.get("collections") or []:
        c_name = str(collection.get("name") or "").strip()
        lines.append(f"  /* {c_name} */")
        for variable in collection.get("variables") or []:
            v_name = str(variable.get("name") or "").strip()
            value = str(variable.get("value") or "").strip()
            lines.append(f"  {css_var_name(c_name, v_name)}: {value};")
    lines.append("}")
    lines.append("")
    return "\n".join(lines)


def command_validate(args: argparse.Namespace) -> int:
    ui_root = resolve_ui_root(args.ui_root, args.domain)
    snapshot, errors = load_snapshot(ui_root)
    payload = {
        "ok": not errors,
        "errors": errors,
        "ui_root": str(ui_root),
        "variables": len(variable_index(snapshot)),
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if not errors else 1


def command_css(args: argparse.Namespace) -> int:
    ui_root = resolve_ui_root(args.ui_root, args.domain)
    snapshot, errors = load_snapshot(ui_root)
    if errors:
        print(json.dumps({"ok": False, "errors": errors}, indent=2, ensure_ascii=False))
        return 1
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render_css(snapshot), encoding="utf-8", newline="\n")
    print(
        json.dumps(
            {
                "ok": True,
                "out": str(out),
                "variables": len(variable_index(snapshot)),
                "captured_at": date.today().isoformat(),
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Figma token snapshot helper for UI Design v2.")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="validate tokens.figma.json")
    validate.add_argument("--ui-root")
    validate.add_argument("--domain")
    validate.set_defaults(func=command_validate)
    css = sub.add_parser("css", help="emit --ds-* custom properties from the snapshot")
    css.add_argument("--ui-root")
    css.add_argument("--domain")
    css.add_argument("--out", required=True)
    css.set_defaults(func=command_css)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
