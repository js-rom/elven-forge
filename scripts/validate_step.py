#!/usr/bin/env python3
"""Validate a step artifact against its declared checks.

Rules live in flows/step-checks.json, with artifact-level checks reused from
flows/shared.checks.json via {use: <artifact id>}.

Usage:
  python .agents/scripts/validate_step.py --step 2 --file draft.md
  python .agents/scripts/validate_step.py --phase inception --step 9 --file draft.md
  python .agents/scripts/validate_step.py --step 14B          # resolves the persisted Test Plan
  python .agents/scripts/validate_step.py --step 2 --list-checks

Stdlib only. Exit codes: 0 = pass (warnings allowed), 1 = errors.
"""

from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from pathlib import Path
from urllib.parse import unquote

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402
from migrate_state import parse_artifacts, parse_scalar, read_state, read_state_fields  # noqa: E402
from _metrics import record_event  # noqa: E402
import ui_figma  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parents[2]
AGENTS_DIR = REPO_ROOT / ".agents"
STEP_CHECKS = AGENTS_DIR / "flows" / "step-checks.json"
SHARED_CHECKS = AGENTS_DIR / "flows" / "shared.checks.json"

LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
UC_RE = re.compile(r"\bUC\d{2}\b")


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def resolve_state(domain: str | None, state: Path | None) -> Path:
    if state:
        return state
    return paths.domain_dir(domain) / "state.yaml"


def resolve_path(root: Path, raw_path: str, fields: dict) -> Path | None:
    path = parse_scalar(raw_path)
    iteration = parse_value(fields.get("iteration", ""))
    number = re.sub(r"^[A-Za-z]+", "", iteration)
    path = path.replace("{{#}}", number.zfill(2))
    path = path.replace("{{Iteration}}", iteration).replace("{Iteration}", iteration)
    if "{{" in path or "{" in path:
        return None
    return root / path


def parse_value(raw: str) -> str:
    return parse_scalar(raw).strip().strip('"')


def artifact_path(root: Path, lines: list[str], artifact_id: str, fields: dict) -> Path | None:
    for artifact in parse_artifacts(lines):
        if artifact["id"] == artifact_id:
            return resolve_path(root, artifact["keys"].get("path", ""), fields)
    return None


def expand_checks(step_spec: dict, shared: dict) -> tuple[list[dict], list[str]]:
    checks: list[dict] = []
    errors: list[str] = []
    for check in step_spec.get("checks", []):
        if "use" in check:
            artifact = check["use"]
            entry = shared.get("artifacts", {}).get(artifact)
            if not entry:
                errors.append(f"shared checks not found for artifact '{artifact}'")
                continue
            for item in entry.get("checks", []):
                if check.get("bind"):
                    item = {**item, "artifact": check["bind"]}
                checks.append(item)
        else:
            checks.append(check)
    return checks, errors


def check_headings(text: str, spec: dict) -> list[str]:
    levels = spec.get("levels") or [int(spec.get("level", 2))]
    optional = {heading.lower() for heading in spec.get("optional", [])}

    def present(name: str) -> bool:
        # re.escape may emit an escaped hyphen ("\-"); replace the whole token so
        # the dash variant class does not end up behind a stray backslash.
        escaped = re.sub(r"\\?-|[—–]", "[-—–]", re.escape(name))
        for level in levels:
            prefix = "#" * int(level)
            if re.search(rf"(?mi)^{re.escape(prefix)}\s+{escaped}\s*$", text):
                return True
        return False

    errors = []
    for heading in spec.get("require", []):
        if heading.lower() in optional:
            continue
        if not present(heading):
            errors.append(f"missing heading {levels} '{heading}'")
    for group in spec.get("any_of", []):
        if not any(present(heading) for heading in group):
            errors.append(f"missing one of the headings: {group}")
    return errors


def check_plantuml(text: str, spec: dict) -> list[str]:
    count = len(re.findall(r"```plantuml", text)) + len(re.findall(r"@startuml", text))
    minimum = int(spec.get("min", 1))
    if count < minimum:
        return [f"expected at least {minimum} PlantUML block(s), found {count}"]
    return []


def check_pattern(text: str, spec: dict) -> list[str]:
    regex = spec.get("regex", "")
    minimum = int(spec.get("min", 0 if "max" in spec else 1))
    count = len(re.findall(regex, text))
    if count < minimum:
        return [f"pattern '{regex}' matched {count} times, expected at least {minimum}"]
    maximum = spec.get("max")
    if maximum is not None and count > int(maximum):
        return [f"pattern '{regex}' matched {count} times, expected at most {int(maximum)}"]
    return []


def check_table_columns(text: str, spec: dict) -> list[str]:
    required = spec.get("require", [])
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if all(column in cells for column in required):
            return []
    return [f"no table contains all columns: {required}"]


def check_optional_section(text: str, spec: dict) -> list[str]:
    heading = spec.get("heading", "")
    if not re.search(rf"(?mi)^##\s+{re.escape(heading)}\s*$", text):
        return []
    errors = []
    if spec.get("columns"):
        errors.extend(check_table_columns(text, {"require": spec["columns"]}))
    if spec.get("column") and spec.get("values"):
        errors.extend(check_values(text, {**spec, "section": heading}, "allowed"))
    return errors


def check_links(text: str, file: Path, spec: dict) -> list[str]:
    errors = []
    for match in LINK_RE.finditer(text):
        target = match.group(1).strip().strip("<>").split(" ", 1)[0]
        if not target or target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target = target.split("#", 1)[0]
        resolved = (file.parent / unquote(target)).resolve()
        if not resolved.exists():
            line = text[: match.start()].count("\n") + 1
            errors.append(f"line {line}: broken link '{target}'")
    return errors


def check_trace(text: str, from_text: str, spec: dict) -> tuple[list[str], list[str]]:
    source = set(UC_RE.findall(from_text))
    target = set(UC_RE.findall(text))
    missing = sorted(source - target)
    if not source:
        return [], ["trace source has no UC identifiers"]
    if not missing:
        return [], []
    message = f"missing trace for {missing}"
    if spec.get("strict"):
        return [message], []
    return [], [message]


def check_all_persisted(artifacts: list[dict], spec: dict) -> tuple[list[str], list[str]]:
    errors = []
    warnings = []
    statuses = [(item["id"], parse_value(item["keys"].get("status", ""))) for item in artifacts]
    approved = [name for name, status in statuses if status == "approved"]
    if approved:
        errors.append(f"artifacts approved but not persisted: {approved}")
    if not any(status == "persisted" for _, status in statuses):
        warnings.append("no artifact is persisted")
    return errors, warnings


def check_evidence(domain_dir: Path, step: str, spec: dict, fields: dict) -> list[str]:
    journal = parse_value(fields.get("journal", "")) or f"journal/{parse_value(fields.get('iteration', ''))}"
    journal_root = domain_dir / journal
    index = journal_root / "index.json"
    if not index.is_file():
        return [f"journal index not found: {index.relative_to(domain_dir)}"]
    entries = json.loads(index.read_text(encoding="utf-8")).get("entries", [])
    selected = [entry for entry in entries if str(entry.get("step")) == str(step)]
    if not selected:
        selected = entries
    selected = sorted(selected, key=lambda item: item["file"])[-3:]
    text = ""
    for entry in selected:
        path = journal_root / entry["file"]
        if path.is_file():
            payload = json.loads(path.read_text(encoding="utf-8"))
            text += payload.get("raw", "") + "\n"
    regex = spec.get("regex", "")
    if not re.search(regex, text, re.IGNORECASE):
        return [f"journal evidence does not match '{regex}'"]
    return []


def check_state_field(lines: list[str], spec: dict) -> list[str]:
    field = spec.get("field", "")
    expected = spec.get("equals", "")
    for line in lines:
        match = re.match(rf"^{re.escape(field)}:\s*(.*)$", line)
        if match:
            value = match.group(1).split("#", 1)[0].strip().strip('"')
            if value != expected:
                return [f"state field '{field}' is '{value}', expected '{expected}'"]
            return []
    return [f"state field '{field}' not found"]


def section_tables(text: str, heading: str):
    lines = text.splitlines()
    target = re.sub(r"[—–-]", "-", heading).strip().lower()
    start = None
    for index, line in enumerate(lines):
        match = re.match(r"^##\s+(.+?)\s*$", line)
        if match and re.sub(r"[—–-]", "-", match.group(1)).strip().lower() == target:
            start = index + 1
            break
    if start is None:
        return []
    end = len(lines)
    for index in range(start, len(lines)):
        if re.match(r"^##\s+", lines[index]):
            end = index
            break

    blocks: list[list[str]] = []
    current: list[str] = []
    for line in lines[start:end]:
        if line.strip().startswith("|"):
            current.append(line)
        elif current:
            blocks.append(current)
            current = []
    if current:
        blocks.append(current)

    def cells(line: str) -> list[str]:
        parts = re.split(r"(?<!\\)\|", line.strip().strip("|"))
        return [part.strip().replace("\\|", "|") for part in parts]

    tables = []
    for block in blocks:
        if len(block) < 2:
            continue
        header = cells(block[0])
        rows = []
        for line in block[1:]:
            row = cells(line)
            if all(re.fullmatch(r":?-{2,}:?", cell) for cell in row):
                continue
            rows.append(row)
        tables.append((header, rows))
    return tables


def section_table(text: str, heading: str):
    tables = section_tables(text, heading)
    return tables[0] if tables else None


def column_index(header: list[str], name: str):
    for index, cell in enumerate(header):
        if cell.strip().lower() == name.strip().lower():
            return index
    return None


def check_table_rows(text: str, spec: dict) -> list[str]:
    tables = section_tables(text, spec.get("section", ""))
    if not tables:
        return [f"section '{spec.get('section')}' or its table not found"]
    columns = spec.get("columns", [])
    allow_dash = {item.lower() for item in spec.get("allow_dash", [])}
    errors = []
    for table_index, (header, rows) in enumerate(tables, start=1):
        for index, row in enumerate(rows, start=1):
            for column in columns:
                position = column_index(header, column)
                if position is None:
                    errors.append(f"table {table_index}: column '{column}' not found")
                    continue
                value = row[position].strip() if position < len(row) else ""
                if value == "":
                    errors.append(f"table {table_index} row {index}: empty '{column}'")
                elif value == "-" and column.lower() not in allow_dash:
                    errors.append(f"table {table_index} row {index}: '-' not allowed in '{column}'")
                elif value.startswith("<") and value.endswith(">"):
                    errors.append(f"table {table_index} row {index}: placeholder in '{column}'")
                elif value.upper() in ("TBD", "PENDING", "PLANNED"):
                    errors.append(f"table {table_index} row {index}: unresolved value '{value}' in '{column}'")
    return errors


def check_values(text: str, spec: dict, mode: str) -> list[str]:
    tables = section_tables(text, spec.get("section", ""))
    if not tables:
        return [f"section '{spec.get('section')}' or its table not found"]
    values = {str(item).strip().lower() for item in spec.get("values", [])}
    errors = []
    found_column = False
    for table_index, (header, rows) in enumerate(tables, start=1):
        position = column_index(header, spec.get("column", ""))
        if position is None:
            continue
        found_column = True
        for index, row in enumerate(rows, start=1):
            value = row[position].strip().strip("`") if position < len(row) else ""
            normalized = value.lower()
            if mode == "allowed" and normalized not in values:
                errors.append(
                    f"table {table_index} row {index}: '{value}' is not allowed; expected one of {sorted(values)}"
                )
            if mode == "forbidden" and normalized in values:
                errors.append(f"table {table_index} row {index}: forbidden value '{value}'")
    if not found_column:
        errors.append(f"column '{spec.get('column')}' not found in section '{spec.get('section')}'")
    return errors


def check_registry(text: str, spec: dict) -> list[str]:
    """Validate a registry table: stable ids, unique, ascending and allowed status values."""
    section = spec.get("section", "Invariants")
    table = section_table(text, section)
    if table is None:
        return [f"section '{section}' or its table not found"]
    header, rows = table
    column = spec.get("column", "#")
    position = column_index(header, column)
    if position is None:
        return [f"column '{column}' not found in section '{section}'"]
    pattern = re.compile(spec.get("id_pattern", r"I(\d+)"))
    ids: list[str] = []
    for index, row in enumerate(rows, start=1):
        raw = row[position].strip().strip("`") if position < len(row) else ""
        match = pattern.fullmatch(raw)
        if not match:
            return [f"row {index}: invalid id '{raw}'"]
        ids.append(match.group(1))
    if not ids:
        return [f"section '{section}' has no rows"]
    duplicates = sorted({item for item in ids if ids.count(item) > 1})
    if duplicates:
        return [f"duplicate ids: {', '.join(str(item) for item in duplicates)}"]

    def order(value: str) -> tuple[int, str]:
        match = re.match(r"0*(\d+)(.*)$", value)
        return (int(match.group(1)), match.group(2)) if match else (0, value)

    if spec.get("ascending", True) and ids != sorted(ids, key=order):
        return ["ids are not in ascending order"]

    status_column = spec.get("status_column")
    if status_column:
        status_position = column_index(header, status_column)
        if status_position is None:
            return [f"column '{status_column}' not found in section '{section}'"]
        allowed = {str(value).strip().lower() for value in spec.get("status_values", [])}
        if allowed:
            for index, row in enumerate(rows, start=1):
                value = row[status_position].strip().strip("`") if status_position < len(row) else ""
                if value.lower() not in allowed:
                    return [f"row {index}: status '{value}' is not allowed"]

    retired_section = spec.get("retired_section")
    if retired_section:
        retired = section_table(text, retired_section)
        if retired is not None:
            retired_header, retired_rows = retired
            retired_position = column_index(retired_header, "#")
            if retired_position is not None:
                reused = []
                for row in retired_rows:
                    raw = row[retired_position].strip().strip("`") if retired_position < len(row) else ""
                    match = pattern.fullmatch(raw)
                    if match and match.group(1) in ids:
                        reused.append(raw)
                if reused:
                    return [f"retired ids reused in the active table: {', '.join(reused)}"]
    return []


FOLDER_PROFILES = {
    "process-view": {
        "title": r"(?m)^# .+ Process View$",
        "require": ["Purpose", "Diagram", "Notes"],
        "plantuml": 1,
    },
    "architecture-delta": {
        "title": r"(?m)^# [EC]\d+ Architecture Delta",
        "require": [
            "Scope and Architecture Drivers",
            "Significant Decisions",
            "Architecture Overview",
            "4+1 Views",
            "Style and Pattern",
            "MVC and Presentation",
            "Package Principles",
            "Quality Attributes",
            "Risks",
            "Validation and Evolution",
            "Traceability",
        ],
        "plantuml": 0,
    },
}


def check_folder(folder: Path, profile: str) -> list[str]:
    """Validate every file of a folder artifact against a profile."""
    spec = FOLDER_PROFILES.get(profile)
    if not spec:
        return [f"unknown folder profile '{profile}'"]
    files = sorted(folder.glob("*.md"))
    if not files:
        return [f"no files found in {folder}"]
    errors: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        titles = re.findall(spec["title"], text)
        if len(titles) != 1:
            errors.append(f"{path.name}: expected exactly one title, found {len(titles)}")
        for heading in spec["require"]:
            if not re.search(rf"(?m)^## .*{re.escape(heading)}", text):
                errors.append(f"{path.name}: missing subsection '{heading}'")
        if spec["plantuml"] and len(re.findall(r"```plantuml", text)) != spec["plantuml"]:
            errors.append(f"{path.name}: expected {spec['plantuml']} plantuml block(s)")
        if re.search(r"(?m)^## \d+(?:\.\d+)?\. ", text):
            errors.append(f"{path.name}: numbered subsection headings are not allowed")
    return errors


def check_history_folder(folder: Path) -> list[str]:
    """Validate every per-iteration history file in the folder."""
    files = sorted(folder.glob("*.md"))
    if not files:
        return [f"no history files found in {folder}"]
    required = [
        ("Scope and Objectives or Inputs", r"(?m)^## (?:Scope and Objectives|Inputs)$"),
        ("FURPS+ factor tables", r"(?m)^## .*FURPS\+"),
        ("Prioritized factors", r"(?m)^## .*Prioritized"),
        ("Over/Under engineering check", r"(?m)^## .*Over/Under"),
        ("Technical memo set", r"(?m)^## .*Technical Memo Set"),
        ("Summary", r"(?m)^## .*Summary$"),
    ]
    errors: list[str] = []
    for path in files:
        text = path.read_text(encoding="utf-8")
        titles = re.findall(r"(?m)^# ([EC])(\d+) Architectural Analysis", text)
        if len(titles) != 1:
            errors.append(
                f"{path.name}: expected exactly one '# E##/C## Architectural Analysis' title, found {len(titles)}"
            )
            continue
        title_prefix, title_number = titles[0]
        match = re.match(r"^([EC])0*(\d+) ", path.name)
        if not match or match.group(1) != title_prefix or int(match.group(2)) != int(title_number):
            errors.append(
                f"{path.name}: filename iteration does not match the title "
                f"{title_prefix}{title_number}"
            )
        for label, pattern in required:
            if not re.search(pattern, text):
                errors.append(f"{path.name}: missing subsection '{label}'")
        if re.search(r"(?m)^## \d+(?:\.\d+)?\. ", text):
            errors.append(f"{path.name}: numbered subsection headings are not allowed")
    return errors


UI_ROOT = Path("03 Design") / "UI"
UI_SPECS_DIR = UI_ROOT / "Visual Specs"
UI_MAPPING_DIR = UI_ROOT / "Technology Mapping"
UI_DESIGN_SYSTEM = UI_ROOT / "design-system.yaml"
UI_DESIGN_KEYS = ("name", "version", "typography", "spacing", "componentRules",
                  "responsiveRules", "accessibilityRules")
UI_SPEC_KEYS = ("state_id", "assets", "component_states", "layout_notes",
                "accessibility_notes")
DEBT_RE = re.compile(r"^DEBT-E\d+-UI-\d+$")
TEST_ID_RE = re.compile(r"^T-\d+$")
UI_TEST_RE = re.compile(
    r"(?i)(?:[\w./\\-]*[/\\]ui[/\\][\w./\\-]*\.java|[\w./\\-]*View(?:Browserless)?Test\.java)"
)
EVIDENCE_SPLIT_RE = re.compile(r"\s*(?:[;,<]|br>)\s*")


def table_cells(line: str) -> list[str]:
    return [part.strip().replace("\\|", "|") for part in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def parse_table_block(block: str) -> tuple[list[str], list[list[str]]] | None:
    lines = [line for line in block.splitlines() if line.strip().startswith("|")]
    if len(lines) < 2:
        return None
    header = table_cells(lines[0])
    rows = []
    for line in lines[1:]:
        row = table_cells(line)
        if all(re.fullmatch(r":?-{2,}:?", cell) for cell in row):
            continue
        rows.append(row)
    return header, rows


def section_block(text: str, heading: str) -> str | None:
    pattern = rf"(?mi)^##\s+(?:\d+[.)]?\s*)?{re.escape(heading)}\s*$"
    match = re.search(pattern, text)
    if not match:
        return None
    tail = text[match.end():]
    end = re.search(r"(?m)^##\s+", tail)
    return tail[:end.start()] if end else tail


def read_ui_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(encoding="cp1252")


def load_visual_specs(ui_root: Path) -> list[dict]:
    root = ui_root / UI_SPECS_DIR
    specs: list[dict] = []
    if not root.is_dir():
        return specs
    for path in sorted(root.rglob("*.yaml")):
        text = read_ui_text(path)
        summary = ui_figma.parse_spec_summary(text)
        specs.append(
            {
                "path": path,
                "text": text,
                "state_id": summary["state_id"] or path.stem,
                "view_id": summary["view_id"],
                "use_case": summary["use_case"],
                "component_ids": summary["component_ids"],
                "v2": ui_figma.is_v2_text(text),
                "figma_node": summary["figma_node"],
                "assets": summary["assets"],
            }
        )
    return specs


def mapping_rows(path: Path) -> tuple[list[dict], list[str], bool]:
    """Return (rows, errors, has_section) for one UI Technology Mapping file."""
    text = read_ui_text(path)
    block = section_block(text, "Implementation Non-Negotiables")
    if block is None:
        return [], [], False
    table = parse_table_block(block)
    if table is None:
        return [], [f"{path.name}: 'Implementation Non-Negotiables' has no table"], True
    header, body = table
    state_col = column_index(header, "State")
    component_col = column_index(header, "Component state")
    marker_col = column_index(header, "DOM marker")
    figma_col = column_index(header, "Figma node")
    if state_col is None or component_col is None or marker_col is None:
        return [], [
            f"{path.name}: 'Implementation Non-Negotiables' needs columns "
            "'State', 'Component state', 'DOM marker'"
        ], True
    uc_match = re.search(r"UC(\d{2})", path.name)
    rows: list[dict] = []
    errors: list[str] = []
    for index, row in enumerate(body, start=1):
        state = row[state_col].strip() if state_col < len(row) else ""
        component = row[component_col].strip() if component_col < len(row) else ""
        marker = row[marker_col].strip() if marker_col < len(row) else ""
        figma_node = (
            row[figma_col].strip() if figma_col is not None and figma_col < len(row) else ""
        )
        if not state or not component or not marker:
            errors.append(f"{path.name}: row {index} has an empty state, component or DOM marker")
            continue
        rows.append(
            {
                "file": path,
                "use_case": f"UC{uc_match.group(1)}" if uc_match else "",
                "state": state,
                "component": component,
                "marker": marker,
                "figma_node": figma_node,
            }
        )
    return rows, errors, True


def ui_mapping_rows(ui_root: Path) -> tuple[list[dict], list[str]]:
    rows: list[dict] = []
    errors: list[str] = []
    root = ui_root / UI_MAPPING_DIR
    if not root.is_dir():
        return rows, errors
    for path in sorted(root.glob("*.md")):
        file_rows, file_errors, has_section = mapping_rows(path)
        if not has_section:
            continue
        # Legacy mappings may declare the section without the inventory table.
        # Step 5 enforces it when that mapping is approved or revised; the
        # fidelity check only consumes mappings that already carry the contract.
        if file_errors or not file_rows:
            continue
        rows.extend(file_rows)
    return rows, errors


def ui_design_check(ui_root: Path, mappings: list[Path]) -> list[str]:
    errors: list[str] = []
    figma_root = ui_root / UI_ROOT
    design_system = ui_root / UI_DESIGN_SYSTEM
    if not design_system.is_file():
        errors.append(f"missing Design System: {design_system}")
    else:
        text = read_ui_text(design_system)
        for key in UI_DESIGN_KEYS:
            if not re.search(rf"(?m)^{re.escape(key)}:", text):
                errors.append(f"design-system.yaml: missing key '{key}'")
        if ui_figma.is_v2_text(text):
            errors.extend(ui_figma.validate_design_system(figma_root, text))

    if not mappings:
        return errors + ["pass --file with the UI Technology Mapping being approved"]

    specs = load_visual_specs(ui_root)
    for mapping in mappings:
        uc_match = re.search(r"UC(\d{2})", mapping.name)
        use_case = f"UC{uc_match.group(1)}" if uc_match else ""
        selected = [spec for spec in specs if not use_case or spec["use_case"] == use_case]
        if not selected:
            errors.append(f"{mapping.name}: no Visual Specs for {use_case or 'this mapping'}")
            continue
        v2_specs = [spec for spec in selected if spec.get("v2")]
        manifest: dict | None = None
        token_refs: dict[str, dict] = {}
        if v2_specs:
            manifest_path, manifest_errors = ui_figma.find_manifest(figma_root, use_case)
            errors.extend(manifest_errors)
            token_refs, token_errors = ui_figma.load_tokens(figma_root)
            errors.extend(token_errors)
            if manifest_path is None:
                errors.append(
                    f"{use_case}: missing {ui_figma.MANIFEST_NAME} for Figma Visual Specs"
                )
            else:
                loaded, shape_errors = ui_figma.load_manifest_file(manifest_path)
                errors.extend(shape_errors)
                if loaded is not None:
                    manifest = loaded
                    errors.extend(
                        ui_figma.validate_manifest_assets(figma_root, manifest_path, manifest)
                    )
                    manifest_states = set((manifest.get("states") or {}).keys())
                    spec_states = {spec["state_id"] for spec in v2_specs}
                    for state in sorted(spec_states - manifest_states):
                        errors.append(
                            f"{use_case}: state '{state}' has a Visual Spec but no manifest entry"
                        )
                    for state in sorted(manifest_states - spec_states):
                        errors.append(
                            f"{use_case}: manifest state '{state}' has no Visual Spec"
                        )

        for spec in selected:
            name = spec["path"].name
            for key in UI_SPEC_KEYS:
                if not re.search(rf"(?m)^\s*{re.escape(key)}\s*:", spec["text"]):
                    errors.append(f"{name}: missing key '{key}'")
            if not spec["component_ids"]:
                errors.append(f"{name}: no component_states ids")
            if spec.get("v2"):
                if not ui_figma.has_generated_marker(spec["text"]):
                    errors.append(
                        f"{name}: missing '{ui_figma.GENERATED_MARKER}' header"
                    )
                if manifest is not None:
                    errors.extend(
                        ui_figma.validate_spec_against_manifest(
                            figma_root, spec["path"], spec, manifest, token_refs
                        )
                    )
                else:
                    screenshot = (spec.get("assets") or {}).get("screenshot", "")
                    if screenshot:
                        path = ui_figma.resolve_ui_path(figma_root, spec["path"], screenshot)
                        if not path.is_file():
                            errors.append(f"{name}: asset not found: {screenshot}")
                continue
            for key in ("screenshot", "html_mock"):
                match = re.search(rf"(?m)^\s*{key}:\s*\"?([^\"\n]+)\"?\s*$", spec["text"])
                if not match:
                    errors.append(f"{name}: missing assets.{key}")
                    continue
                asset = (ui_root / match.group(1).strip()).resolve()
                if not asset.exists():
                    asset = (spec["path"].parent / match.group(1).strip()).resolve()
                if not asset.exists():
                    errors.append(f"{name}: asset not found: {match.group(1).strip()}")

        rows, row_errors, has_section = mapping_rows(mapping)
        if not has_section:
            errors.append(f"{mapping.name}: missing '## Implementation Non-Negotiables'")
            continue
        errors.extend(row_errors)
        expected = {(spec["state_id"], component)
                    for spec in selected
                    for component in spec["component_ids"]}
        mapped = {(row["state"], row["component"]) for row in rows}
        for state, component in sorted(expected - mapped):
            errors.append(f"{mapping.name}: no non-negotiable row for {state}/{component}")
        for state, component in sorted(mapped - expected):
            errors.append(f"{mapping.name}: unknown component state {state}/{component}")
        if v2_specs:
            block = section_block(read_ui_text(mapping), "Implementation Non-Negotiables")
            table = parse_table_block(block) if block else None
            header = table[0] if table else []
            if column_index(header, "Figma node") is None:
                errors.append(
                    f"{mapping.name}: 'Implementation Non-Negotiables' needs a 'Figma node' column"
                )
            if manifest is not None:
                rows_by_pair = {(row["state"], row["component"]): row for row in rows}
                manifest_states_data = manifest.get("states") or {}
                for spec in v2_specs:
                    state_entry = manifest_states_data.get(spec["state_id"]) or {}
                    layers = state_entry.get("layers") or []
                    node_by_component = {
                        str(layer.get("id")): str(layer.get("node_id"))
                        for layer in layers
                        if isinstance(layer, dict)
                    }
                    for component in spec["component_ids"]:
                        row = rows_by_pair.get((spec["state_id"], component))
                        if row is None:
                            continue
                        actual = str(row.get("figma_node") or "").strip()
                        expected_node = node_by_component.get(component, "")
                        if not actual:
                            errors.append(
                                f"{mapping.name}: {spec['state_id']}/{component} has no Figma node"
                            )
                        elif expected_node and actual != expected_node:
                            errors.append(
                                f"{mapping.name}: {spec['state_id']}/{component} Figma node "
                                f"'{actual}' does not match manifest '{expected_node}'"
                            )
    return errors


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
PNG_SIZE_RE = re.compile(r"^\s*(\d+)\s*[xX×]\s*(\d+)\s*$")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
VISUAL_REVIEW_COLUMNS = [
    "State", "Mock", "Capture", "Mock size", "Capture size",
    "Verdict", "Reviewer", "Date", "Notes",
]


def png_size(path: Path) -> tuple[int, int] | None:
    try:
        with path.open("rb") as handle:
            header = handle.read(24)
    except OSError:
        return None
    if len(header) < 24 or header[:8] != PNG_SIGNATURE:
        return None
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def parse_png_size_cell(raw: str) -> tuple[int, int] | None:
    match = PNG_SIZE_RE.fullmatch((raw or "").strip())
    if not match:
        return None
    return int(match.group(1)), int(match.group(2))


def resolve_asset_path(token: str, artifact_file: Path, artifacts_root: Path) -> Path | None:
    raw = (token or "").strip().strip("`")
    if not raw or raw == "-":
        return None
    link = re.fullmatch(r"\[[^\]]*\]\(([^)]+)\)", raw)
    if link:
        raw = link.group(1)
    raw = unquote(raw).strip().strip("<>")
    for base in (artifact_file.parent, artifacts_root):
        candidate = (base / raw).resolve()
        if candidate.is_file():
            return candidate
    return None


def ui_evidence_dir(artifacts_root: Path, fields: dict) -> Path | None:
    iteration = parse_value(fields.get("iteration", ""))
    if not iteration:
        return None
    return artifacts_root / "05 Test" / "evidence" / iteration / "ui"


def ui_evidence_states(evidence_dir: Path | None) -> list[str]:
    if evidence_dir is None or not evidence_dir.is_dir():
        return []
    return sorted(path.stem for path in evidence_dir.glob("*.png"))


def parse_visual_review_section(
        text: str,
        section: str,
        artifact_file: Path,
        artifacts_root: Path,
        columns: list[str],
        allowed_verdicts: set[str],
        require_all_match: bool,
        expected_states: list[str] | None) -> tuple[dict[str, dict], list[str]]:
    errors: list[str] = []
    tables = section_tables(text, section)
    if not tables:
        return {}, [f"section '{section}' or its table not found"]
    header, rows = tables[0]
    missing_columns = [column for column in columns if column_index(header, column) is None]
    if missing_columns:
        return {}, [f"section '{section}' is missing columns: {missing_columns}"]

    positions = {column: column_index(header, column) for column in columns}
    rows_by_state: dict[str, dict] = {}
    placeholder_values = {"TBD", "PENDING", "PLANNED"}

    def cell(row: list[str], column: str) -> str:
        position = positions[column]
        return row[position].strip() if position is not None and position < len(row) else ""

    for index, row in enumerate(rows, start=1):
        state = cell(row, "State")
        if not state:
            errors.append(f"row {index}: empty State")
            continue
        if state in rows_by_state:
            errors.append(f"row {index}: duplicate visual review state '{state}'")
            continue

        values = {column: cell(row, column) for column in columns}
        for column in ("Mock", "Capture", "Mock size", "Capture size", "Verdict", "Reviewer", "Date"):
            value = values[column]
            if not value:
                errors.append(f"{state}: empty {column}")
            elif value.startswith("<") and value.endswith(">"):
                errors.append(f"{state}: placeholder in {column}")
            elif value.upper() in placeholder_values:
                errors.append(f"{state}: unresolved value '{value}' in {column}")

        verdict = values["Verdict"].upper()
        if verdict and verdict not in allowed_verdicts:
            errors.append(f"{state}: verdict '{verdict}' not in {sorted(allowed_verdicts)}")
        elif require_all_match and verdict and verdict != "MATCH":
            errors.append(
                f"{state}: visual review verdict '{verdict}' blocks the gate; "
                "route to 14B, re-capture and re-review"
            )

        reviewer = values["Reviewer"]
        if reviewer and (reviewer.startswith("<") and reviewer.endswith(">")
                         or reviewer.upper() in placeholder_values):
            errors.append(f"{state}: invalid Reviewer '{reviewer}'")
        date = values["Date"]
        if date and not ISO_DATE_RE.fullmatch(date):
            errors.append(f"{state}: Date '{date}' must use YYYY-MM-DD")

        mock_path = resolve_asset_path(values["Mock"], artifact_file, artifacts_root)
        capture_path = resolve_asset_path(values["Capture"], artifact_file, artifacts_root)
        if values["Mock"] and mock_path is None:
            errors.append(f"{state}: mock file not found: {values['Mock']}")
        if values["Capture"] and capture_path is None:
            errors.append(f"{state}: capture file not found: {values['Capture']}")

        declared_mock = parse_png_size_cell(values["Mock size"])
        declared_capture = parse_png_size_cell(values["Capture size"])
        if values["Mock size"] and declared_mock is None:
            errors.append(f"{state}: invalid Mock size '{values['Mock size']}' (expected WIDTHxHEIGHT)")
        if values["Capture size"] and declared_capture is None:
            errors.append(f"{state}: invalid Capture size '{values['Capture size']}' (expected WIDTHxHEIGHT)")

        actual_mock = png_size(mock_path) if mock_path else None
        actual_capture = png_size(capture_path) if capture_path else None
        if mock_path and actual_mock is None:
            errors.append(f"{state}: mock is not a readable PNG: {values['Mock']}")
        if capture_path and actual_capture is None:
            errors.append(f"{state}: capture is not a readable PNG: {values['Capture']}")
        if declared_mock and actual_mock and declared_mock != actual_mock:
            errors.append(
                f"{state}: Mock size {declared_mock[0]}x{declared_mock[1]} does not match "
                f"actual {actual_mock[0]}x{actual_mock[1]}"
            )
        if declared_capture and actual_capture and declared_capture != actual_capture:
            errors.append(
                f"{state}: Capture size {declared_capture[0]}x{declared_capture[1]} does not match "
                f"actual {actual_capture[0]}x{actual_capture[1]}"
            )
        if actual_mock and actual_capture and actual_mock != actual_capture:
            errors.append(
                f"{state}: capture {actual_capture[0]}x{actual_capture[1]} does not match "
                f"mock {actual_mock[0]}x{actual_mock[1]}"
            )

        rows_by_state[state] = {
            "row": row,
            "verdict": verdict,
            "mock_path": mock_path,
            "capture_path": capture_path,
        }

    if expected_states is not None:
        expected = set(expected_states)
        seen = set(rows_by_state)
        for state in sorted(expected - seen):
            errors.append(f"state '{state}': missing from UI Visual Review")
        for state in sorted(seen - expected):
            errors.append(f"state '{state}': has a visual review row but no capture PNG in the iteration evidence")
    return rows_by_state, errors


def ui_visual_review_check(
        text: str, artifacts_root: Path, spec: dict, file: Path, fields: dict) -> list[str]:
    section = spec.get("section", "UI Visual Review (14C)")
    evidence_dir = ui_evidence_dir(artifacts_root, fields)
    expected_states = ui_evidence_states(evidence_dir)
    has_section = bool(section_tables(text, section))
    if not expected_states and not has_section:
        return []
    columns = spec.get("columns", VISUAL_REVIEW_COLUMNS)
    allowed = {str(value).strip().upper() for value in spec.get("verdicts", ["MATCH", "DIVERGENT"])}
    _rows, errors = parse_visual_review_section(
        text, section, file, artifacts_root, columns, allowed,
        bool(spec.get("require_all_match", True)),
        expected_states if expected_states or has_section else None,
    )
    return errors


def ui_fidelity_check(
        text: str,
        ui_root: Path,
        spec: dict,
        file: Path,
        fields: dict | None = None,
        review_text: str | None = None,
        review_file: Path | None = None) -> list[str]:
    errors: list[str] = []
    section = spec.get("section", "")
    tables = section_tables(text, section)
    if not tables:
        return [f"section '{section}' or its table not found"]

    marker_rows, marker_errors = ui_mapping_rows(ui_root)
    if marker_errors:
        return marker_errors
    if not marker_rows:
        if UI_TEST_RE.search(text):
            return [
                "UI tests are in scope but no UI Technology Mapping declares "
                "'Implementation Non-Negotiables'; route to step 5"
            ]
        return []
    expected = {(row["state"], row["component"]) for row in marker_rows}
    if not expected:
        return ["no component states declared in Implementation Non-Negotiables"]

    header, rows = tables[0]
    required = spec.get("columns", ["State", "Component state", "Evidence", "Verdict"])
    missing_columns = [column for column in required if column_index(header, column) is None]
    if missing_columns:
        return [f"section '{section}' is missing columns: {missing_columns}"]

    state_col = column_index(header, "State")
    component_col = column_index(header, "Component state")
    evidence_col = column_index(header, "Evidence")
    verdict_col = column_index(header, "Verdict")
    marker_col = column_index(header, "DOM marker")
    debt_col = column_index(header, "Debt")
    route_col = column_index(header, "Route")
    test_col = column_index(header, "Test ID")
    allowed = {value.upper() for value in spec.get("verdicts", [])}

    markers = {row["marker"] for row in marker_rows}
    found: dict[tuple[str, str], list[str]] = {}
    for row in rows:
        state = row[state_col].strip() if state_col < len(row) else ""
        components = row[component_col].strip() if component_col < len(row) else ""
        for component in re.split(r"\s*,\s*", components):
            component = component.strip()
            if not state or not component:
                continue
            found.setdefault((state, component), row)

    missing = [pair for pair in expected if pair not in found]
    unknown = [pair for pair in found if pair not in expected]
    for state, component in missing:
        errors.append(f"missing component state: {state}/{component}")
    for state, component in unknown:
        errors.append(f"unknown component state: {state}/{component}")

    screenshot_states: set[str] = set()
    for (state, component), row in sorted(found.items()):
        verdict = row[verdict_col].strip().upper() if verdict_col is not None and verdict_col < len(row) else ""
        if verdict not in allowed:
            errors.append(f"{state}/{component}: verdict '{verdict or 'empty'}' not in {sorted(allowed)}")
        if verdict == "DEFERRED":
            debt = row[debt_col].strip() if debt_col is not None and debt_col < len(row) else ""
            route = row[route_col].strip() if route_col is not None and route_col < len(row) else ""
            if not DEBT_RE.fullmatch(debt):
                errors.append(f"{state}/{component}: deferred without a DEBT-E##-UI-## id")
            if not route:
                errors.append(f"{state}/{component}: deferred without a route")
        if marker_col is not None:
            marker = row[marker_col].strip() if marker_col < len(row) else ""
            if not marker:
                errors.append(f"{state}/{component}: empty DOM marker")
            elif markers and marker not in markers:
                errors.append(f"{state}/{component}: DOM marker '{marker}' is not declared in the mapping")
        if test_col is not None:
            test_id = row[test_col].strip() if test_col < len(row) else ""
            if not TEST_ID_RE.fullmatch(test_id):
                errors.append(f"{state}/{component}: invalid Test ID '{test_id}'")
        evidence = row[evidence_col].strip() if evidence_col is not None and evidence_col < len(row) else ""
        if not evidence:
            errors.append(f"{state}/{component}: empty Evidence")
            continue
        for token in EVIDENCE_SPLIT_RE.split(evidence):
            token = token.strip().strip("`")
            if not token or token == "-":
                continue
            if TEST_ID_RE.fullmatch(token) or re.fullmatch(r"A-\d+", token):
                continue
            candidate = (file.parent / unquote(token)).resolve()
            if not candidate.is_file():
                candidate = (ui_root / unquote(token)).resolve()
            if candidate.is_file():
                screenshot_states.add(state)
    if spec.get("require_visual_evidence"):
        for state in sorted({pair[0] for pair in expected} - screenshot_states):
            errors.append(f"state '{state}': no visual evidence file in Evidence")

    review_cfg = spec.get("require_visual_review")
    if review_cfg:
        review_section = (
            review_cfg.get("section", "UI Visual Review (14C)")
            if isinstance(review_cfg, dict) else "UI Visual Review (14C)"
        )
        evidence_dir = ui_evidence_dir(ui_root, fields or {})
        expected_states = ui_evidence_states(evidence_dir)
        review_present = bool(review_text and section_tables(review_text, review_section))
        if expected_states or review_present:
            if review_text is None or review_file is None:
                errors.append("Acceptance Test Plan not found for UI visual review cross-check")
            else:
                review_rows, review_errors = parse_visual_review_section(
                    review_text, review_section, review_file, ui_root,
                    VISUAL_REVIEW_COLUMNS, {"MATCH", "DIVERGENT"}, False, expected_states,
                )
                errors.extend(review_errors)
                captures_by_state: dict[str, set[Path]] = {}
                for (state, _component), row in sorted(found.items()):
                    evidence = (
                        row[evidence_col].strip()
                        if evidence_col is not None and evidence_col < len(row) else ""
                    )
                    for token in EVIDENCE_SPLIT_RE.split(evidence):
                        token = token.strip().strip("`")
                        if (not token or token == "-" or TEST_ID_RE.fullmatch(token)
                                or re.fullmatch(r"A-\d+", token)):
                            continue
                        candidate = resolve_asset_path(token, file, ui_root)
                        if candidate is not None and evidence_dir is not None:
                            try:
                                candidate.relative_to(evidence_dir.resolve())
                                captures_by_state.setdefault(state, set()).add(candidate.resolve())
                            except ValueError:
                                pass
                for state, captures in sorted(captures_by_state.items()):
                    review = review_rows.get(state)
                    if review is None:
                        errors.append(f"{state}: no UI Visual Review row for current capture")
                        continue
                    if review["verdict"] != "MATCH":
                        errors.append(
                            f"{state}: UI Visual Review verdict is '{review['verdict']}'"
                        )
                    review_capture = review.get("capture_path")
                    if review_capture is None or {item.resolve() for item in captures} != {
                            review_capture.resolve()}:
                        errors.append(
                            f"{state}: evidence capture does not match UI Visual Review capture"
                        )
    return errors


def resolve_ref(ref, root: Path, lines: list[str], fields: dict, default_file: Path | None):
    if not ref or ref == "self":
        return default_file
    match = re.fullmatch(r"\{(.+)\}", ref)
    if match:
        return artifact_path(root, lines, match.group(1), fields)
    path = Path(ref)
    return path if path.is_absolute() else (root / path)


def check_reconcile(spec: dict, root: Path, lines: list[str], fields: dict,
                    default_file: Path | None) -> list[str]:
    source_spec = spec.get("source", {})
    target_spec = spec.get("target", {})
    source_file = resolve_ref(source_spec.get("file"), root, lines, fields, default_file)
    target_file = resolve_ref(target_spec.get("file"), root, lines, fields, default_file)
    errors = []
    if source_file is None or not source_file.is_file():
        errors.append(f"reconcile source not found: {source_file}")
        return errors
    if target_file is None or not target_file.is_file():
        errors.append(f"reconcile target not found: {target_file}")
        return errors

    def values(file: Path, ref: dict) -> tuple[set[str], list[str]]:
        tables = section_tables(file.read_text(encoding="utf-8"), ref.get("section", ""))
        if not tables:
            return set(), [f"section '{ref.get('section')}' or its table not found in {file.name}"]
        found: set[str] = set()
        matched_column = False
        for header, rows in tables:
            position = column_index(header, ref.get("column", ""))
            if position is None:
                continue
            matched_column = True
            for row in rows:
                raw = row[position].strip() if position < len(row) else ""
                parts = raw.split(ref["split"]) if ref.get("split") else [raw]
                for part in parts:
                    part = part.strip().strip("`")
                    if part and part != "-":
                        found.add(part)
        if not matched_column:
            return set(), [f"column '{ref.get('column')}' not found in {file.name}"]
        return found, []

    source, source_errors = values(source_file, source_spec)
    target, target_errors = values(target_file, target_spec)
    errors.extend(source_errors)
    errors.extend(target_errors)
    if source_errors or target_errors:
        return errors

    allowed = set(spec.get("allow_missing", []))
    missing = sorted(source - target - allowed)
    extra = sorted(target - source)
    if missing:
        errors.append(f"missing in '{target_spec.get('section')}': {missing}")
    if spec.get("direction", "source_in_target") == "equal" and extra:
        errors.append(f"unexpected in '{target_spec.get('section')}': {extra}")
    return errors


def check_row_value(text: str, spec: dict) -> list[str]:
    table = section_table(text, spec.get("section", ""))
    if table is None:
        return [f"section '{spec.get('section')}' or its table not found"]
    header, rows = table
    key = column_index(header, spec.get("key_column", ""))
    value = column_index(header, spec.get("value_column", ""))
    if key is None or value is None:
        return ["key or value column not found"]
    for row in rows:
        if key < len(row) and row[key].strip().lower() == str(spec.get("key_value", "")).lower():
            actual = row[value].strip() if value < len(row) else ""
            if actual.lower() != str(spec.get("equals", "")).lower():
                return [f"'{spec.get('key_value')}' is '{actual}', expected '{spec.get('equals')}'"]
            return []
    return [f"row '{spec.get('key_value')}' not found"]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a step artifact against its checks.")
    parser.add_argument("--step", required=True)
    parser.add_argument("--phase", choices=["elaboration", "inception", "construction"])
    parser.add_argument("--file", action="append", default=[], help="artifact file to validate (repeatable)")
    parser.add_argument("--from-file", type=Path, help="trace source override")
    parser.add_argument("--to-file", type=Path, help="trace target override")
    parser.add_argument("--domain")
    parser.add_argument("--state", type=Path)
    parser.add_argument("--strict", action="store_true", help="treat warnings as errors")
    parser.add_argument("--list-checks", action="store_true")
    args = parser.parse_args(argv)

    state_path = resolve_state(args.domain, args.state)
    if not state_path.is_file():
        print(json.dumps({"ok": False, "errors": [f"missing {state_path}"]}, indent=2))
        return 1

    state = read_state(state_path)
    fields = read_state_fields(state["lines"])
    phase = args.phase or parse_value(fields.get("phase", ""))
    domain_dir = state_path.parent
    artifacts = paths.artifacts_root(domain_dir)

    rules = load_json(STEP_CHECKS)
    shared = load_json(SHARED_CHECKS)
    phase_rules = rules.get(phase, {})
    if args.step not in phase_rules:
        print(json.dumps({"ok": False, "errors": [f"no checks declared for {phase} step {args.step}"]}, indent=2))
        return 1

    step_spec = phase_rules[args.step]
    checks, errors = expand_checks(step_spec, shared)

    if args.list_checks:
        print(json.dumps({"phase": phase, "step": args.step, "checks": checks}, indent=2))
        return 0

    files: list[Path] = [Path(item) for item in args.file]
    explicit = bool(files)
    if not files and step_spec.get("artifact"):
        resolved = artifact_path(artifacts, state["lines"], step_spec["artifact"], fields)
        if resolved is None:
            errors.append(
                f"artifact '{step_spec['artifact']}' has unresolved placeholders; pass --file"
            )
        else:
            files = [resolved]

    results = []
    warnings: list[str] = []
    for check in checks:
        kind = check.get("kind")
        check_errors: list[str] = []
        check_warnings: list[str] = []

        targets = files
        if not explicit and check.get("artifact"):
            resolved = artifact_path(artifacts, state["lines"], check["artifact"], fields)
            if resolved is None:
                check_errors.append(
                    f"artifact '{check['artifact']}' has unresolved placeholders; pass --file"
                )
                targets = []
            else:
                targets = [resolved]
        elif explicit and check.get("artifact") and check["artifact"] != step_spec.get("artifact"):
            results.append(
                {"kind": kind, "ok": True, "errors": [], "warnings": [], "skipped": check["artifact"]}
            )
            continue

        if kind == "all_persisted":
            check_errors, check_warnings = check_all_persisted(parse_artifacts(state["lines"]), check)
        elif kind == "state_field":
            check_errors = check_state_field(state["lines"], check)
        elif kind == "evidence":
            check_errors = check_evidence(domain_dir, args.step, check, fields)
        elif kind == "trace":
            to_text = ""
            from_text = ""
            to_file = args.to_file or artifact_path(artifacts, state["lines"], check.get("to", ""), fields)
            from_file = args.from_file or artifact_path(artifacts, state["lines"], check.get("from", ""), fields)
            if to_file and Path(to_file).is_file():
                to_text = Path(to_file).read_text(encoding="utf-8")
            else:
                check_errors.append(f"trace target not found for '{check.get('to')}'; pass --to-file")
            if from_file and Path(from_file).is_file():
                from_text = Path(from_file).read_text(encoding="utf-8")
            else:
                check_errors.append(f"trace source not found for '{check.get('from')}'; pass --from-file")
            if to_text and from_text:
                check_errors_trace, check_warnings_trace = check_trace(to_text, from_text, check)
                check_errors.extend(check_errors_trace)
                check_warnings.extend(check_warnings_trace)
        elif kind == "reconcile_table":
            default_file = files[0] if files else None
            check_errors = check_reconcile(check, artifacts, state["lines"], fields, default_file)
        elif kind == "ui_design":
            check_errors = ui_design_check(artifacts, files)
        elif kind == "ui_fidelity":
            if not targets:
                check_errors.append("ui_fidelity needs the step artifact; pass --file")
            else:
                review_cfg = check.get("require_visual_review")
                review_text = None
                review_file = None
                if review_cfg:
                    review_artifact = (
                        review_cfg.get("artifact", "Acceptance Test Plan")
                        if isinstance(review_cfg, dict) else "Acceptance Test Plan"
                    )
                    review_path = artifact_path(artifacts, state["lines"], review_artifact, fields)
                    if review_path is not None and review_path.is_file():
                        review_file = review_path
                        review_text = review_path.read_text(encoding="utf-8")
                for file in targets:
                    if not file.is_file():
                        check_errors.append(f"file not found: {file}")
                        continue
                    check_errors.extend(
                        f"{file.name}: {item}"
                        for item in ui_fidelity_check(
                            file.read_text(encoding="utf-8"), artifacts, check, file,
                            fields=fields, review_text=review_text, review_file=review_file,
                        )
                    )
        elif kind == "ui_visual_review":
            if not targets:
                check_errors.append("ui_visual_review needs the step artifact; pass --file")
            else:
                for file in targets:
                    if not file.is_file():
                        check_errors.append(f"file not found: {file}")
                        continue
                    check_errors.extend(
                        f"{file.name}: {item}"
                        for item in ui_visual_review_check(
                            file.read_text(encoding="utf-8"), artifacts, check, file, fields,
                        )
                    )
        elif kind in ("table_rows", "allowed_values", "forbid_values", "row_value", "folder"):
            if not targets:
                check_errors.append(f"check '{kind}' needs an artifact file; pass --file")
            else:
                for file in targets:
                    if kind == "folder":
                        folder = file if file.is_dir() else file.parent
                        if not folder.is_dir():
                            check_errors.append(f"folder not found: {folder}")
                        else:
                            check_errors.extend(check_folder(folder, check.get("profile", "")))
                        continue
                    if not file.is_file():
                        check_errors.append(f"file not found: {file}")
                        continue
                    content = file.read_text(encoding="utf-8")
                    if kind == "table_rows":
                        check_errors.extend(f"{file.name}: {item}" for item in check_table_rows(content, check))
                    elif kind == "allowed_values":
                        check_errors.extend(f"{file.name}: {item}" for item in check_values(content, check, "allowed"))
                    elif kind == "forbid_values":
                        check_errors.extend(f"{file.name}: {item}" for item in check_values(content, check, "forbidden"))
                    else:
                        check_errors.extend(f"{file.name}: {item}" for item in check_row_value(content, check))
        elif not targets:
            check_errors.append(f"check '{kind}' needs an artifact file; pass --file")
        else:
            for file in targets:
                if not file.is_file():
                    check_errors.append(f"file not found: {file}")
                    continue
                text = file.read_text(encoding="utf-8")
                if kind == "headings":
                    check_errors.extend(f"{file.name}: {item}" for item in check_headings(text, check))
                elif kind == "plantuml":
                    check_errors.extend(f"{file.name}: {item}" for item in check_plantuml(text, check))
                elif kind == "pattern":
                    check_errors.extend(f"{file.name}: {item}" for item in check_pattern(text, check))
                elif kind == "table_columns":
                    check_errors.extend(f"{file.name}: {item}" for item in check_table_columns(text, check))
                elif kind == "optional_section":
                    check_errors.extend(f"{file.name}: {item}" for item in check_optional_section(text, check))
                elif kind == "links":
                    check_errors.extend(f"{file.name}: {item}" for item in check_links(text, file, check))
                elif kind == "invariants_table":
                    check_errors.extend(f"{file.name}: {item}" for item in check_registry(text, {"section": "Invariants"}))
                elif kind == "registry_table":
                    check_errors.extend(f"{file.name}: {item}" for item in check_registry(text, check))
                elif kind == "history_folder":
                    folder = file.parent
                    if not folder.is_dir():
                        check_errors.append(f"history folder not found: {folder}")
                    else:
                        check_errors.extend(check_history_folder(folder))
                else:
                    check_errors.append(f"unknown check kind '{kind}'")

        errors.extend(check_errors)
        warnings.extend(check_warnings)
        results.append({"kind": kind, "ok": not check_errors, "errors": check_errors, "warnings": check_warnings})

    if args.strict:
        errors.extend(warnings)
        warnings = []

    report = {
        "ok": not errors,
        "domain": parse_value(fields.get("domain", "")),
        "phase": phase,
        "step": args.step,
        "files": [str(item) for item in files],
        "checks": results,
        "errors": errors,
        "warnings": warnings,
    }
    record_event(
        state_path,
        {
            "tool": "validate",
            "phase": phase,
            "step": args.step,
            "iteration": parse_value(fields.get("iteration", "")),
            "domain": parse_value(fields.get("domain", "")),
            "ok": not errors,
            "errors": len(errors),
            "warnings": len(warnings),
            "checks": [item["kind"] for item in results],
        },
    )
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
