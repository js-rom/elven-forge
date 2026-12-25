#!/usr/bin/env python3
"""Offline tooling for the Figma-backed UI Design flow (step 5 v2).

Figma is the single editable source for the Design System and the state
visuals. The files under `03 Design/UI/` are derived snapshots used by
`validate_step.py`, journals and downstream agents without network access:

  figma/tokens.figma.json                   library variables snapshot
  design-system.yaml                        generated Design System snapshot
  screens/<UC> - <state>/figma.png          state render (download_assets)
  screens/<UC> - <state>/figma.metadata.xml state metadata (get_metadata)
  screens/<UC> - <state>/figma.variables.json
  screens/<UC> - <state>/figma.snapshot.json normalized state snapshot
  Visual Specs/<UC folder>/_figma-manifest.json
  Visual Specs/<UC folder>/<UC label> - State <state>.yaml  (generated)

Commands:
  build     build manifest + Visual Specs from figma.snapshot.json files
  validate  validate every v2 use case found under the UI root

Stdlib only. Exit codes: 0 = ok, 1 = errors.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path

sys.dont_write_bytecode = True

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figma_tokens  # noqa: E402

UI_SUBDIR = Path("03 Design") / "UI"
TOKENS_REL = UI_SUBDIR / "figma" / "tokens.figma.json"
DESIGN_SYSTEM_REL = UI_SUBDIR / "design-system.yaml"
SCREENS_REL = UI_SUBDIR / "screens"
GENERATED_MARKER = "# GENERATED FROM FIGMA - DO NOT EDIT"
MANIFEST_NAME = "_figma-manifest.json"
SNAPSHOT_NAME = "figma.snapshot.json"
STATE_FILE_SUFFIX = ".yaml"
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
UC_RE = re.compile(r"^UC\d{2}$")
INVALID_FILENAME_RE = re.compile(r'[<>:"/\\|?*\x00-\x1f]')

RAW_DEFAULTS = {
    "render": "figma.png",
    "metadata": "figma.metadata.xml",
    "variables": "figma.variables.json",
    "context": "figma.context.md",
}
REQUIRED_RAW = ("render", "metadata")
SPEC_KEYS = ("state_id", "view_id", "use_case", "component_ids", "figma_node", "assets")


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def quote(value: object) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def is_v2_text(text: str) -> bool:
    return bool(re.search(r"(?m)^\s*source_of_truth:\s*figma\s*$", text))


def has_generated_marker(text: str) -> bool:
    head = "\n".join(text.splitlines()[:6])
    return GENERATED_MARKER in head


def resolve_ui_root(ui_root: str | Path | None, domain: str | None = None) -> Path:
    if ui_root:
        return Path(ui_root)
    import paths  # local import keeps module usable from validate_step

    return paths.artifacts_root(paths.domain_dir(domain)) / UI_SUBDIR


# --------------------------------------------------------------------------- #
# Validation helpers shared with validate_step.py
# --------------------------------------------------------------------------- #

def load_tokens(ui_root: Path) -> tuple[dict[str, dict], list[str]]:
    snapshot, errors = figma_tokens.load_snapshot(ui_root)
    return figma_tokens.variable_index(snapshot), errors


def validate_design_system(ui_root: Path, text: str) -> list[str]:
    errors: list[str] = []
    if not has_generated_marker(text):
        errors.append("design-system.yaml: missing '" + GENERATED_MARKER + "' header")
    if not is_v2_text(text):
        errors.append("design-system.yaml: missing 'source_of_truth: figma'")
    tokens_file = figma_tokens.snapshot_path(ui_root)
    if not tokens_file.is_file():
        errors.append("design-system.yaml: cannot verify source_hash; tokens snapshot missing")
        return errors
    match = re.search(r"(?m)^\s*source_hash:\s*\"?([0-9a-f]{64})\"?\s*$", text)
    if not match:
        errors.append("design-system.yaml: missing source_hash")
    elif match.group(1) != sha256_file(tokens_file):
        errors.append("design-system.yaml: source_hash does not match tokens.figma.json")
    return errors


def uc_dirs(ui_root: Path, use_case: str) -> list[Path]:
    root = ui_root / "Visual Specs"
    if not root.is_dir():
        return []
    pattern = re.compile(rf"^{re.escape(use_case)}(?!\d)")
    return sorted(path for path in root.iterdir() if path.is_dir() and pattern.match(path.name))


def find_manifest(ui_root: Path, use_case: str) -> tuple[Path | None, list[str]]:
    found = [
        folder / MANIFEST_NAME
        for folder in uc_dirs(ui_root, use_case)
        if (folder / MANIFEST_NAME).is_file()
    ]
    if len(found) > 1:
        names = ", ".join(str(item) for item in found)
        return None, [f"{use_case}: multiple manifests found ({names})"]
    return (found[0] if found else None), []


def load_manifest_file(path: Path) -> tuple[dict | None, list[str]]:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return None, [f"{path.name}: cannot read manifest: {exc}"]
    return data, validate_manifest_shape(data, path.name)


def validate_manifest_shape(data: object, label: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return [f"{label}: manifest root must be an object"]
    if data.get("source_of_truth") != "figma":
        errors.append(f"{label}: source_of_truth must be 'figma'")
    if data.get("schema") != 2:
        errors.append(f"{label}: schema must be 2")
    if not UC_RE.fullmatch(str(data.get("use_case") or "")):
        errors.append(f"{label}: use_case must look like UC17")
    states = data.get("states")
    if not isinstance(states, dict) or not states:
        errors.append(f"{label}: missing states")
        return errors
    for state_id, state in states.items():
        if not isinstance(state, dict):
            errors.append(f"{label}: state '{state_id}' must be an object")
            continue
        for key in ("node_id", "frame_name", "state_type", "spec"):
            if not str(state.get(key) or "").strip():
                errors.append(f"{label}: state '{state_id}' missing {key}")
        layers = state.get("layers")
        if not isinstance(layers, list) or not layers:
            errors.append(f"{label}: state '{state_id}' has no layers")
        else:
            seen_ids: set[str] = set()
            seen_nodes: set[str] = set()
            for index, layer in enumerate(layers, start=1):
                if not isinstance(layer, dict):
                    errors.append(f"{label}: {state_id} layer {index} must be an object")
                    continue
                layer_id = str(layer.get("id") or "").strip()
                node_id = str(layer.get("node_id") or "").strip()
                if not layer_id:
                    errors.append(f"{label}: {state_id} layer {index} has no id")
                elif layer_id in seen_ids:
                    errors.append(f"{label}: {state_id} duplicate layer id '{layer_id}'")
                seen_ids.add(layer_id)
                if not node_id:
                    errors.append(f"{label}: {state_id} layer {index} has no node_id")
                elif node_id in seen_nodes:
                    errors.append(f"{label}: {state_id} duplicate layer node '{node_id}'")
                seen_nodes.add(node_id)
        assets = state.get("assets")
        hashes = state.get("sha256")
        if not isinstance(assets, dict) or not isinstance(hashes, dict):
            errors.append(f"{label}: state '{state_id}' needs assets and sha256 objects")
    return errors


def artifacts_root_for(ui_root: Path) -> Path:
    resolved = ui_root.resolve()
    if resolved.name == "UI" and resolved.parent.name == "03 Design":
        return resolved.parent.parent
    return resolved


def resolve_ui_path(ui_root: Path, base_file: Path, raw: str) -> Path:
    raw_path = Path(raw)
    if raw_path.is_absolute():
        return raw_path
    candidates = [
        (ui_root / raw_path).resolve(),
        (artifacts_root_for(ui_root) / raw_path).resolve(),
        (base_file.parent / raw_path).resolve(),
    ]
    for candidate in candidates:
        if candidate.exists():
            return candidate
    return candidates[0]


def parse_spec_summary(text: str) -> dict:
    def take(pattern: str) -> str:
        match = re.search(pattern, text, re.MULTILINE)
        return match.group(1).strip() if match else ""

    assets: dict[str, str] = {}
    for key in ("screenshot", "figma_node", "figma_file_key", "metadata", "variables", "context"):
        value = take(rf'^\s*{re.escape(key)}:\s*"?([^"\n]+)"?\s*$')
        if value:
            assets[key] = value
    return {
        "state_id": take(r"^\s*state_id:\s*\"?([A-Za-z0-9_-]+)\"?"),
        "view_id": take(r"^\s*view_id:\s*\"?([A-Za-z0-9_-]+)\"?"),
        "use_case": take(r"^\s*use_case:\s*.*?\b(UC\d{2})\b"),
        "component_ids": re.findall(r"(?m)^\s*-\s*\{\s*id:\s*([A-Za-z0-9_-]+)", text),
        "figma_node": assets.get("figma_node", ""),
        "assets": assets,
    }


def validate_manifest_assets(ui_root: Path, manifest_path: Path, manifest: dict) -> list[str]:
    errors: list[str] = []
    tokens, token_errors = load_tokens(ui_root)
    if token_errors:
        errors.extend(token_errors)
    for state_id, state in (manifest.get("states") or {}).items():
        if not isinstance(state, dict):
            continue
        assets = state.get("assets") if isinstance(state.get("assets"), dict) else {}
        hashes = state.get("sha256") if isinstance(state.get("sha256"), dict) else {}
        for asset_key, asset_rel in assets.items():
            path = resolve_ui_path(ui_root, manifest_path, str(asset_rel))
            if not path.is_file():
                errors.append(f"{manifest_path.name}: missing asset for {state_id}: {asset_rel}")
                continue
            expected = str(hashes.get(asset_key) or "")
            if not expected:
                errors.append(f"{manifest_path.name}: {state_id} missing sha256 for {asset_key}")
            elif sha256_file(path) != expected:
                errors.append(
                    f"{manifest_path.name}: {state_id} asset '{asset_key}' changed since sync"
                )
        spec_rel = str(state.get("spec") or "")
        spec_path = resolve_ui_path(ui_root, manifest_path, spec_rel) if spec_rel else None
        if spec_path is None or not spec_path.is_file():
            errors.append(f"{manifest_path.name}: missing Visual Spec for {state_id}: {spec_rel}")
        else:
            expected = str(hashes.get("spec") or "")
            if expected and sha256_file(spec_path) != expected:
                errors.append(
                    f"{manifest_path.name}: Visual Spec for {state_id} changed since sync"
                )
        if tokens:
            for ref in state.get("variables_used") or []:
                if ref not in tokens:
                    errors.append(
                        f"{manifest_path.name}: {state_id} variable '{ref}' not in tokens snapshot"
                    )
        elif state.get("variables_used"):
            errors.append(f"{manifest_path.name}: {state_id} uses variables but tokens snapshot is missing")
    return errors


def validate_spec_against_manifest(
    ui_root: Path,
    spec_path: Path,
    spec: dict,
    manifest: dict,
    token_refs: dict[str, dict],
) -> list[str]:
    """Cross-check one v2 Visual Spec (parsed summary) against the manifest."""
    errors: list[str] = []
    name = spec_path.name
    state_id = spec.get("state_id", "")
    states = manifest.get("states") or {}
    state = states.get(state_id)
    if not isinstance(state, dict):
        return [f"{name}: state '{state_id}' is not in {MANIFEST_NAME}"]
    if spec.get("figma_node") != state.get("node_id"):
        errors.append(
            f"{name}: assets.figma_node '{spec.get('figma_node')}' does not match manifest "
            f"node '{state.get('node_id')}'"
        )
    assets = spec.get("assets") or {}
    manifest_assets = state.get("assets") if isinstance(state.get("assets"), dict) else {}
    for spec_key, manifest_key in (
        ("screenshot", "screenshot"),
        ("metadata", "metadata"),
        ("variables", "variables"),
        ("context", "context"),
    ):
        spec_rel = assets.get(spec_key, "")
        manifest_rel = str(manifest_assets.get(manifest_key) or "")
        if spec_key == "context" and not spec_rel and not manifest_rel:
            continue
        if spec_key == "variables" and not spec_rel and not manifest_rel:
            continue
        if not spec_rel:
            errors.append(f"{name}: missing assets.{spec_key}")
            continue
        path = resolve_ui_path(ui_root, spec_path, spec_rel)
        if not path.is_file():
            errors.append(f"{name}: asset not found: {spec_rel}")
        if not manifest_rel:
            errors.append(f"{name}: manifest has no {spec_key} asset for state '{state_id}'")
        elif Path(manifest_rel).as_posix() != Path(spec_rel).as_posix():
            errors.append(
                f"{name}: assets.{spec_key} '{spec_rel}' does not match manifest '{manifest_rel}'"
            )
    layers = state.get("layers") if isinstance(state.get("layers"), list) else []
    node_by_component = {
        str(layer.get("id")): str(layer.get("node_id"))
        for layer in layers
        if isinstance(layer, dict)
    }
    spec_components = list(spec.get("component_ids") or [])
    if len(spec_components) != len(set(spec_components)):
        errors.append(f"{name}: duplicate component_states ids")
    missing_layers = [item for item in spec_components if item not in node_by_component]
    extra_layers = [item for item in node_by_component if item not in set(spec_components)]
    for item in missing_layers:
        errors.append(f"{name}: component '{item}' has no layer in the Figma frame")
    for item in extra_layers:
        errors.append(f"{name}: Figma layer '{item}' is missing from component_states")
    if layers and token_refs:
        for ref in state.get("variables_used") or []:
            if ref not in token_refs:
                errors.append(f"{name}: variable '{ref}' is not in the Design System tokens snapshot")
    return errors


# --------------------------------------------------------------------------- #
# Snapshot -> manifest + generated Visual Spec YAML
# --------------------------------------------------------------------------- #

def sanitize_filename(value: str) -> str:
    return INVALID_FILENAME_RE.sub("-", value).strip() or "uc"


def emit_spec_yaml(ui_root: Path, snapshot: dict, folder: str, assets: dict[str, str]) -> str:
    state_id = str(snapshot["state_id"]).strip()
    use_case_label = str(snapshot.get("use_case_name") or snapshot["use_case"]).strip()
    lines = [
        GENERATED_MARKER,
        f"# Source: screens/{folder}/{SNAPSHOT_NAME}",
        "state_visual_spec:",
        "  source_of_truth: figma",
        f"  view_id: {quote(snapshot.get('view_id', ''))}",
        f"  use_case: {quote(use_case_label)}",
        f"  state_id: {state_id}",
        f"  state_type: {str(snapshot.get('state_type') or 'other').strip()}",
        f"  intent: {quote(snapshot.get('intent', ''))}",
    ]

    def emit_list(key: str, values: object) -> None:
        items = [str(item) for item in values] if isinstance(values, list) else []
        if not items:
            lines.append(f"  {key}: []")
            return
        lines.append(f"  {key}:")
        for item in items:
            lines.append(f"    - {quote(item)}")

    emit_list("source_transitions", snapshot.get("source_transitions"))
    lines.append("  assets:")
    spec_assets = dict(assets)
    if snapshot.get("file_key"):
        spec_assets["figma_file_key"] = str(snapshot.get("file_key"))
    for key in ("screenshot", "figma_node", "figma_file_key", "metadata", "variables", "context"):
        if spec_assets.get(key):
            lines.append(f"    {key}: {quote(spec_assets[key])}")
    lines.append("  component_states:")
    for layer in snapshot.get("layers") or []:
        fields = [
            f"id: {layer['id']}",
            f"role: {str(layer.get('role') or 'display').strip()}",
            f"visible: {str(bool(layer.get('visible', True))).lower()}",
            f"enabled: {str(bool(layer.get('enabled', True))).lower()}",
            f"status: {str(layer.get('status') or 'default').strip()}",
        ]
        message = str(layer.get("message") or "").strip()
        if message:
            fields.append(f"message: {quote(message)}")
        if "focused" in layer:
            fields.append(f"focused: {str(bool(layer.get('focused'))).lower()}")
        lines.append("    - { " + ", ".join(fields) + " }")
    emit_list("layout_notes", snapshot.get("layout_notes"))
    emit_list("token_expectations", snapshot.get("token_expectations"))
    emit_list("accessibility_notes", snapshot.get("accessibility_notes"))
    emit_list("delta_from_base", snapshot.get("delta_from_base"))
    lines.append("")
    return "\n".join(lines)


def load_snapshots(ui_root: Path, only_use_case: str | None = None) -> tuple[dict[str, list[tuple[Path, dict]]], list[str]]:
    groups: dict[str, list[tuple[Path, dict]]] = {}
    errors: list[str] = []
    screens = ui_root / "screens"
    if not screens.is_dir():
        return groups, [f"missing screens folder: {screens}"]
    for snap_path in sorted(screens.glob(f"*/{SNAPSHOT_NAME}")):
        try:
            snapshot = json.loads(snap_path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            errors.append(f"{snap_path}: cannot read snapshot: {exc}")
            continue
        if not isinstance(snapshot, dict):
            errors.append(f"{snap_path}: snapshot root must be an object")
            continue
        use_case = str(snapshot.get("use_case") or "").strip()
        if not UC_RE.fullmatch(use_case):
            errors.append(f"{snap_path}: use_case must look like UC17")
            continue
        if only_use_case and use_case != only_use_case:
            continue
        groups.setdefault(use_case, []).append((snap_path, snapshot))
    return groups, errors


def build_use_case(
    ui_root: Path,
    use_case: str,
    snapshots: list[tuple[Path, dict]],
    uc_folder: str | None,
) -> tuple[dict, list[str]]:
    errors: list[str] = []
    tokens, token_errors = load_tokens(ui_root)
    errors.extend(token_errors)
    use_case_name = ""
    for _, snapshot in snapshots:
        use_case_name = str(snapshot.get("use_case_name") or "").strip()
        if use_case_name:
            break
    if uc_folder:
        folder = Path(uc_folder)
        if not folder.is_absolute():
            folder = ui_root / folder
    else:
        candidates = uc_dirs(ui_root, use_case)
        if len(candidates) > 1:
            names = ", ".join(item.name for item in candidates)
            return {}, [f"{use_case}: several Visual Specs folders found ({names}); pass --uc-folder"]
        if candidates:
            folder = candidates[0]
        else:
            folder = ui_root / "Visual Specs" / sanitize_filename(use_case_name or use_case)
    folder.mkdir(parents=True, exist_ok=True)
    states: dict[str, dict] = {}
    for snap_path, snapshot in sorted(snapshots, key=lambda item: str(item[1].get("state_id", ""))):
        state_id = str(snapshot.get("state_id") or "").strip()
        if not ID_RE.fullmatch(state_id):
            errors.append(f"{snap_path}: missing or invalid state_id")
            continue
        if state_id in states:
            errors.append(f"{snap_path}: duplicate state_id '{state_id}' for {use_case}")
            continue
        node_id = str(snapshot.get("node_id") or "").strip()
        if not node_id:
            errors.append(f"{snap_path}: missing node_id")
        layers_in = snapshot.get("layers")
        layers: list[dict] = []
        if not isinstance(layers_in, list) or not layers_in:
            errors.append(f"{snap_path}: missing layers")
        else:
            seen: set[str] = set()
            for index, layer in enumerate(layers_in, start=1):
                if not isinstance(layer, dict):
                    errors.append(f"{snap_path}: layer {index} must be an object")
                    continue
                layer_id = str(layer.get("id") or "").strip()
                layer_node = str(layer.get("node_id") or "").strip()
                if not ID_RE.fullmatch(layer_id):
                    errors.append(f"{snap_path}: layer {index} has invalid id '{layer_id}'")
                elif layer_id in seen:
                    errors.append(f"{snap_path}: duplicate layer id '{layer_id}'")
                seen.add(layer_id)
                if not layer_node:
                    errors.append(f"{snap_path}: layer '{layer_id or index}' has no node_id")
                item = {"id": layer_id, "node_id": layer_node}
                for key in ("name", "role", "component", "tier", "status", "message"):
                    if snapshot_layer_value(layer, key) not in (None, ""):
                        item[key] = layer[key]
                for key in ("visible", "enabled", "focused"):
                    if key in layer:
                        item[key] = bool(layer[key])
                layers.append(item)
            if len(seen) != len({str(layer.get("node_id")) for layer in layers if isinstance(layer, dict)}):
                errors.append(f"{snap_path}: layer node_id values must be unique")
        folder_name = snap_path.parent.name
        raw_cfg = snapshot.get("raw") if isinstance(snapshot.get("raw"), dict) else {}
        assets: dict[str, str] = {}
        hashes: dict[str, str] = {}
        artifacts_root = artifacts_root_for(ui_root)
        rel_dir = (SCREENS_REL / folder_name).as_posix()
        for raw_key in ("render", "metadata", "variables", "context"):
            filename = str(raw_cfg.get(raw_key) or RAW_DEFAULTS[raw_key]).strip()
            raw_path = snap_path.parent / filename
            if not raw_path.is_file():
                if raw_key in REQUIRED_RAW:
                    errors.append(f"{snap_path}: missing {filename}")
                continue
            asset_key = "screenshot" if raw_key == "render" else raw_key
            try:
                asset_rel = raw_path.resolve().relative_to(artifacts_root).as_posix()
            except ValueError:
                asset_rel = f"{rel_dir}/{filename}"
            assets[asset_key] = asset_rel
            hashes[asset_key] = sha256_file(raw_path)
        assets["figma_node"] = node_id
        spec_text = emit_spec_yaml(ui_root, snapshot, folder_name, dict(assets))
        label = sanitize_filename(str(snapshot.get("use_case_name") or use_case))
        spec_path = folder / f"{label} - State {state_id}{STATE_FILE_SUFFIX}"
        spec_path.write_text(spec_text, encoding="utf-8", newline="\n")
        try:
            spec_rel = spec_path.resolve().relative_to(artifacts_root).as_posix()
        except ValueError:
            spec_rel = spec_path.relative_to(ui_root).as_posix()
        hashes["spec"] = sha256_text(spec_text)
        variables_used = [str(ref) for ref in snapshot.get("variables_used") or []]
        if tokens:
            for ref in variables_used:
                if ref not in tokens:
                    errors.append(f"{snap_path}: variable '{ref}' not in tokens snapshot")
        elif variables_used:
            errors.append(f"{snap_path}: variables_used requires tokens.figma.json")
        states[state_id] = {
            "node_id": node_id,
            "frame_name": str(snapshot.get("frame_name") or state_id),
            "state_type": str(snapshot.get("state_type") or "other"),
            "spec": spec_rel,
            "assets": {key: value for key, value in assets.items() if key != "figma_node"},
            "sha256": hashes,
            "variables_used": variables_used,
            "layers": layers,
        }
    if not snapshots:
        errors.append(f"{use_case}: no snapshots found")
    manifest = {
        "source_of_truth": "figma",
        "schema": 2,
        "use_case": use_case,
        "view_id": str(next((s.get("view_id") for _, s in snapshots if s.get("view_id")), "") or ""),
        "file_key": str(next((s.get("file_key") for _, s in snapshots if s.get("file_key")), "") or ""),
        "captured_at": datetime.now().isoformat(timespec="seconds"),
        "states": states,
    }
    if not errors:
        manifest_path = folder / MANIFEST_NAME
        manifest_path.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
            newline="\n",
        )
    return manifest, errors


def snapshot_layer_value(layer: dict, key: str) -> object:
    value = layer.get(key)
    if value is None:
        return None
    return str(value).strip()


def command_build(args: argparse.Namespace) -> int:
    ui_root = resolve_ui_root(args.ui_root, args.domain)
    groups, errors = load_snapshots(ui_root, args.use_case)
    if not groups and not errors:
        errors.append(f"no {SNAPSHOT_NAME} files found under {ui_root / 'screens'}")
    summary: list[dict] = []
    for use_case, snapshots in sorted(groups.items()):
        manifest, uc_errors = build_use_case(ui_root, use_case, snapshots, args.uc_folder)
        errors.extend(uc_errors)
        if manifest and not uc_errors:
            summary.append(
                {
                    "use_case": use_case,
                    "states": sorted(manifest["states"].keys()),
                    "manifest": (ui_root / "Visual Specs").as_posix(),
                    "captured_at": manifest["captured_at"],
                }
            )
    payload = {
        "ok": not errors,
        "errors": errors,
        "use_cases": summary,
        "date": date.today().isoformat(),
    }
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if not errors else 1


def command_validate(args: argparse.Namespace) -> int:
    ui_root = resolve_ui_root(args.ui_root, args.domain)
    errors: list[str] = []
    tokens, token_errors = load_tokens(ui_root)
    errors.extend(token_errors)
    design_system = ui_root / "design-system.yaml"
    if design_system.is_file():
        text = design_system.read_text(encoding="utf-8", errors="replace")
        if is_v2_text(text):
            errors.extend(validate_design_system(ui_root, text))
    manifests = sorted((ui_root / "Visual Specs").rglob(MANIFEST_NAME))
    if not manifests:
        errors.append(f"no {MANIFEST_NAME} found under {ui_root / 'Visual Specs'}")
    for manifest_path in manifests:
        manifest, manifest_errors = load_manifest_file(manifest_path)
        errors.extend(manifest_errors)
        if manifest is None:
            continue
        errors.extend(validate_manifest_assets(ui_root, manifest_path, manifest))
        for state_id, state in (manifest.get("states") or {}).items():
            if not isinstance(state, dict):
                continue
            spec_rel = str(state.get("spec") or "")
            spec_path = resolve_ui_path(ui_root, manifest_path, spec_rel) if spec_rel else None
            if spec_path is None or not spec_path.is_file():
                continue
            text = spec_path.read_text(encoding="utf-8", errors="replace")
            if not has_generated_marker(text):
                errors.append(f"{spec_path.name}: missing '{GENERATED_MARKER}' header")
            if not is_v2_text(text):
                errors.append(f"{spec_path.name}: missing 'source_of_truth: figma'")
            errors.extend(
                validate_spec_against_manifest(
                    ui_root, spec_path, parse_spec_summary(text), manifest, tokens
                )
            )
    print(
        json.dumps(
            {
                "ok": not errors,
                "errors": errors,
                "manifests": len(manifests),
                "ui_root": str(ui_root),
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0 if not errors else 1


# --------------------------------------------------------------------------- #
# Design System snapshot generator (tokens + library snapshots -> YAML)
# --------------------------------------------------------------------------- #

def yaml_string(value: object) -> str:
    return json.dumps(str(value), ensure_ascii=False)


def yaml_key(value: str) -> str:
    if re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.\-/ ]*", value) and not value.endswith(" "):
        return value
    return yaml_string(value)


def load_library_snapshot(ui_root: Path) -> tuple[dict | None, list[str]]:
    path = ui_root / "figma" / "library.snapshot.json"
    if not path.is_file():
        return None, [f"missing Figma library snapshot: {path}"]
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        return None, [f"figma/library.snapshot.json: cannot read snapshot: {exc}"]
    errors: list[str] = []
    if not isinstance(data, dict):
        return None, ["figma/library.snapshot.json: root must be an object"]
    if data.get("source_of_truth") != "figma":
        errors.append("figma/library.snapshot.json: source_of_truth must be 'figma'")
    if not str(data.get("file_key") or "").strip():
        errors.append("figma/library.snapshot.json: missing file_key")
    if not isinstance(data.get("pages"), list) or not data.get("pages"):
        errors.append("figma/library.snapshot.json: missing pages")
    if not isinstance(data.get("components"), list):
        errors.append("figma/library.snapshot.json: missing components")
    if not isinstance(data.get("foundations"), list):
        errors.append("figma/library.snapshot.json: missing foundations")
    return data, errors


def collection_values(tokens_doc: dict, name: str) -> dict[str, str]:
    for collection in tokens_doc.get("collections") or []:
        if isinstance(collection, dict) and collection.get("name") == name:
            result: dict[str, str] = {}
            for variable in collection.get("variables") or []:
                if isinstance(variable, dict) and variable.get("name"):
                    result[str(variable["name"])] = str(variable.get("value", ""))
            return result
    return {}


def px(value: str) -> str:
    raw = str(value).strip()
    if re.fullmatch(r"-?\d+(?:\.\d+)?", raw):
        return f"{raw}px"
    return raw


def css_prefix_for(collection_name: str) -> str:
    short = collection_name[len(figma_tokens.COLLECTION_PREFIX):] if collection_name.startswith(figma_tokens.COLLECTION_PREFIX) else collection_name
    return figma_tokens.CSS_PREFIXES.get(short, f"--ds-{short}-")


def parse_foundations(library_doc: dict) -> dict:
    items = [item for item in library_doc.get("foundations") or [] if isinstance(item, dict)]
    title = ""
    sections: list[dict] = []
    current: dict | None = None
    for item in items:
        text = str(item.get("text") or "").strip()
        if not text:
            continue
        if item.get("heading"):
            current = {"heading": text, "lines": []}
            sections.append(current)
        elif current is None:
            if not title:
                title = text
        else:
            current["lines"].append(text)
    by_heading = {section["heading"].split("·")[0].strip().lower(): section for section in sections}
    structure_lines = (by_heading.get("structure") or {}).get("lines") or []
    tier_rules: dict[str, str] = {}
    for line in structure_lines:
        for tier, prefix in (("primitive", "01 Primitives"), ("composite", "02 Composites")):
            if line.startswith(prefix):
                _, _, rule = line.partition(" · ")
                if rule:
                    tier_rules[tier] = rule.strip()
    accessibility_lines = list((by_heading.get("accessibility") or {}).get("lines") or [])
    return {
        "title": title,
        "sections": sections,
        "tier_rules": tier_rules,
        "accessibility": accessibility_lines,
    }


def render_design_system(ui_root: Path, tokens_doc: dict, library_doc: dict) -> str:
    tokens_file = figma_tokens.snapshot_path(ui_root)
    digest = sha256_file(tokens_file)
    lines: list[str] = [
        GENERATED_MARKER,
        f"# Source of truth: Figma design {yaml_string(library_doc.get('file_name', ''))} (library pages 00/01/02)",
        "# Generated from figma/tokens.figma.json + figma/library.snapshot.json; never edit by hand.",
        "source_of_truth: figma",
        f"source_hash: {yaml_string(digest)}",
        f"captured_at: {yaml_string(tokens_doc.get('captured_at') or library_doc.get('captured_at') or '')}",
        'name: "Professional Time Tracking"',
        'displayName: "Professional Time Tracking"',
        'version: "6"',
        'revision: "C1.0"',
    ]

    lines.append("figma:")
    lines.append(f"  file_key: {yaml_string(library_doc.get('file_key', tokens_doc.get('file_key', '')))}")
    lines.append(f"  file_name: {yaml_string(library_doc.get('file_name', ''))}")
    lines.append("  pages:")
    for page in library_doc.get("pages") or []:
        lines.append(f"    - {yaml_string(page)}")
    lines.append("  collections:")
    for collection in tokens_doc.get("collections") or []:
        name = str(collection.get("name", ""))
        variables = collection.get("variables") or []
        lines.append(f"    - name: {yaml_string(name)}")
        lines.append(f"      variables: {len(variables)}")
        lines.append(f"      css_prefix: {yaml_string(css_prefix_for(name))}")

    color_values = collection_values(tokens_doc, "ds-color")
    spacing_values = collection_values(tokens_doc, "ds-spacing")
    radius_values = collection_values(tokens_doc, "ds-radius")
    typography_values = collection_values(tokens_doc, "ds-typography")
    elevation_values = collection_values(tokens_doc, "ds-elevation")
    breakpoint_values = collection_values(tokens_doc, "ds-breakpoints")
    typography_styles: dict[str, dict[str, str]] = {}
    for key in sorted(typography_values):
        if not key.endswith("-size"):
            continue
        base = key[: -len("-size")]
        typography_styles[base] = {
            "size": px(typography_values.get(key, "")),
            "weight": typography_values.get(f"{base}-weight", ""),
            "line_height": typography_values.get(f"{base}-line-height", ""),
        }
    style_order = ["h1", "h2", "h3", "body-lg", "body-md", "label-md", "label-sm", "tabular-nums"]
    ordered_styles = [name for name in style_order if name in typography_styles]
    ordered_styles += [name for name in typography_styles if name not in ordered_styles]

    lines.append("tokens:")
    lines.append("  color:")
    lines.append('    collection: "ds-color"')
    lines.append(f"    count: {len(color_values)}")
    lines.append("    values:")
    for key in sorted(color_values):
        lines.append(f"      {yaml_key(key)}: {yaml_string(color_values[key])}")
    lines.append("  typography:")
    lines.append('    collection: "ds-typography"')
    lines.append("    font_family: " + yaml_string(typography_values.get("font-family-base", "")))
    lines.append("    styles:")
    for style in ordered_styles:
        info = typography_styles[style]
        lines.append(f"      {yaml_key(style)}:")
        lines.append(f"        size: {px(info['size'])}")
        lines.append(f"        weight: {yaml_string(info['weight'])}")
        lines.append(f"        line_height: {yaml_string(info['line_height'])}")
    for key, coll_name, values, formatter in (
        ("spacing", "ds-spacing", spacing_values, px),
        ("radius", "ds-radius", radius_values, px),
        ("elevation", "ds-elevation", elevation_values, lambda value: value),
        ("breakpoints", "ds-breakpoints", breakpoint_values, px),
    ):
        lines.append(f"  {key}:")
        lines.append(f'    collection: "{coll_name}"')
        lines.append("    values:")
        for name in sorted(values):
            lines.append(f"      {yaml_key(name)}: {yaml_string(formatter(values[name]))}")

    lines.append("typography:")
    lines.append('  collection: "ds-typography"')
    lines.append("  font_family: " + yaml_string(typography_values.get("font-family-base", "")))
    lines.append("  styles:")
    for style in ordered_styles:
        info = typography_styles[style]
        lines.append(f"    {yaml_key(style)}:")
        lines.append(f"      size: {px(info['size'])}")
        lines.append(f"      weight: {yaml_string(info['weight'])}")
        lines.append(f"      line_height: {yaml_string(info['line_height'])}")
    lines.append("spacing:")
    lines.append('  collection: "ds-spacing"')
    lines.append("  values:")
    for name in sorted(spacing_values):
        lines.append(f"    {yaml_key(name)}: {yaml_string(px(spacing_values[name]))}")
    lines.append("radius:")
    lines.append('  collection: "ds-radius"')
    lines.append("  values:")
    for name in sorted(radius_values):
        lines.append(f"    {yaml_key(name)}: {yaml_string(px(radius_values[name]))}")
    lines.append("elevation:")
    lines.append('  collection: "ds-elevation"')
    lines.append("  values:")
    for name in sorted(elevation_values):
        lines.append(f"    {yaml_key(name)}: {yaml_string(elevation_values[name])}")
    lines.append("breakpoints:")
    lines.append('  collection: "ds-breakpoints"')
    lines.append("  values:")
    for name in sorted(breakpoint_values):
        lines.append(f"    {yaml_key(name)}: {yaml_string(px(breakpoint_values[name]))}")

    parsed_foundations = parse_foundations(library_doc)
    components = [c for c in (library_doc.get("components") or []) if isinstance(c, dict)]

    def emit_component(component: dict) -> None:
        lines.append(f"    - name: {yaml_string(component.get('name', ''))}")
        lines.append(f"      page: {yaml_string(component.get('page', ''))}")
        lines.append(f"      kind: {yaml_string(component.get('kind', 'component'))}")
        variants = [str(item) for item in component.get("variants") or []]
        if variants:
            lines.append("      variants: [" + ", ".join(yaml_string(item) for item in variants) + "]")
        else:
            lines.append("      variants: []")
        uses = [str(item) for item in component.get("uses") or []]
        if uses:
            lines.append("      uses: [" + ", ".join(yaml_string(item) for item in uses) + "]")
        else:
            lines.append("      uses: []")
        lines.append(f"      description: {yaml_string(component.get('description', ''))}")

    lines.append("componentRules:")
    lines.append('  source: "Figma library pages 01 Primitives / 02 Composites"')
    lines.append("  tiers:")
    tier_rules = parsed_foundations["tier_rules"]
    lines.append(f"    primitive: {yaml_string(tier_rules.get('primitive', 'Primitive/<Name> uses variables and icons only; never embeds composites.'))}")
    lines.append(f"    composite: {yaml_string(tier_rules.get('composite', 'Composite/<Name> uses variables plus primitive instances (no cycles).'))}")
    lines.append("  primitives:")
    for component in sorted((c for c in components if c.get("tier") == "primitive"), key=lambda c: str(c.get("name"))):
        emit_component(component)
    lines.append("  composites:")
    for component in sorted((c for c in components if c.get("tier") == "composite"), key=lambda c: str(c.get("name"))):
        emit_component(component)

    lines.append("responsiveRules:")
    lines.append('  source: "Figma ds-breakpoints variables"')
    lines.append("  breakpoints:")
    for name in sorted(breakpoint_values):
        lines.append(f"    {yaml_key(name)}: {yaml_string(px(breakpoint_values[name]))}")

    lines.append("accessibilityRules:")
    lines.append('  source: "Figma 00 Foundations"')
    rules = parsed_foundations["accessibility"]
    if rules:
        lines.append("  rules:")
        for rule in rules:
            lines.append(f"    - {yaml_string(rule)}")
    else:
        lines.append("  rules: []")

    lines.append("foundations:")
    if parsed_foundations["title"]:
        lines.append(f"  title: {yaml_string(parsed_foundations['title'])}")
    lines.append("  sections:")
    for section in parsed_foundations["sections"]:
        lines.append(f"    - heading: {yaml_string(section['heading'])}")
        section_lines = section.get("lines") or []
        if section_lines:
            lines.append("      lines:")
            for item in section_lines:
                lines.append(f"        - {yaml_string(item)}")
        else:
            lines.append("      lines: []")
    lines.append("")
    return "\n".join(lines)


def command_design_system(args: argparse.Namespace) -> int:
    ui_root = resolve_ui_root(args.ui_root, args.domain)
    tokens_doc, errors = figma_tokens.load_snapshot(ui_root)
    library_doc, library_errors = load_library_snapshot(ui_root)
    errors += library_errors
    if errors or tokens_doc is None or library_doc is None:
        print(json.dumps({"ok": False, "errors": errors}, indent=2, ensure_ascii=False))
        return 1
    output = render_design_system(ui_root, tokens_doc, library_doc)
    out_path = ui_root / "design-system.yaml"
    out_path.write_text(output, encoding="utf-8", newline="\n")
    print(
        json.dumps(
            {
                "ok": True,
                "out": str(out_path),
                "variables": sum(len(c.get("variables") or []) for c in tokens_doc.get("collections") or []),
                "components": len(library_doc.get("components") or []),
            },
            indent=2,
            ensure_ascii=False,
        )
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Figma UI Design v2 offline tooling.")
    sub = parser.add_subparsers(dest="command", required=True)
    build = sub.add_parser("build", help="build manifest and Visual Specs from snapshots")
    build.add_argument("--ui-root")
    build.add_argument("--domain")
    build.add_argument("--use-case")
    build.add_argument("--uc-folder", help="Visual Specs folder (relative to the UI root)")
    build.set_defaults(func=command_build)
    validate = sub.add_parser("validate", help="validate every v2 use case")
    validate.add_argument("--ui-root")
    validate.add_argument("--domain")
    validate.set_defaults(func=command_validate)
    design_system = sub.add_parser(
        "design-system", help="generate design-system.yaml from tokens + library snapshots"
    )
    design_system.add_argument("--ui-root")
    design_system.add_argument("--domain")
    design_system.set_defaults(func=command_design_system)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
