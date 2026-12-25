#!/usr/bin/env python3
"""Positive and negative tests for the Figma-backed UI Design v2 tooling.

Covers:
  1. token snapshot validation and --ds-* CSS generation
  2. snapshot -> manifest + generated Visual Specs (no html_mock required)
  3. validate_step.py --step 5 green for a Figma-backed mapping
  4. node id mismatch, missing Figma node column, tampered render/spec and
     unknown variables are rejected

Stdlib only. Exit codes: 0 = all cases pass, 1 = at least one failed.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = REPO_ROOT / ".agents" / "scripts"


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def write_bytes(path: Path, data: bytes) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=REPO_ROOT,
    )


def state_file(directory: Path) -> Path:
    text = """phase: elaboration
iteration: E99
domain: test
status: in_progress
date: 2026-12-25
current_step: 5
last_approved_step: 4
approved_steps: [1, 2, 3, 4]
pending_steps: [5]
scope: "test"
summary: "test"
journal: journal/E99
approvals: []

artifacts: {}
"""
    return write(directory / "state-v2.yaml", text)


def tokens_document() -> str:
    return json.dumps(
        {
            "source_of_truth": "figma",
            "file_key": "LIBRARYKEY1234567890ABCD",
            "captured_at": "2026-12-25",
            "collections": [
                {
                    "name": "ds-color",
                    "modes": ["Light"],
                    "variables": [
                        {"name": "primary", "type": "COLOR", "value": "#00288E"},
                        {"name": "surface", "type": "COLOR", "value": "#F7F9FB"},
                    ],
                },
                {
                    "name": "ds-spacing",
                    "modes": ["Base"],
                    "variables": [{"name": "xs", "type": "FLOAT", "value": "4px"}],
                },
            ],
        },
        indent=2,
    )


def design_system_text(tokens_hash: str) -> str:
    return (
        "# GENERATED FROM FIGMA - DO NOT EDIT\n"
        "source_of_truth: figma\n"
        f"source_hash: \"{tokens_hash}\"\n"
        "name: Test Design System\n"
        "version: \"2\"\n"
        "figma:\n"
        "  library_file_key: LIBRARYKEY1234567890ABCD\n"
        "typography:\n"
        "  - Inter\n"
        "spacing:\n"
        "  - xs: 4px\n"
        "componentRules:\n"
        "  - id: button\n"
        "responsiveRules:\n"
        "  - id: mobile\n"
        "accessibilityRules:\n"
        "  - id: contrast\n"
    )


def snapshot_document(variables: list[str] | None = None) -> str:
    return json.dumps(
        {
            "source_of_truth": "figma",
            "use_case": "UC17",
            "use_case_name": "UC17 Gestionar Control Horario del Empleado",
            "view_id": "employee_worktime_control",
            "state_id": "base",
            "state_type": "base",
            "frame_name": "UC17 · employee_worktime_control / base",
            "node_id": "10:1",
            "file_key": "SCREENSKEY1234567890ABCD",
            "intent": "Control horario cargado del empleado.",
            "source_transitions": ["open_control_horario"],
            "delta_from_base": [],
            "layout_notes": ["Timeline agrupada por dia."],
            "token_expectations": ["primary para acentos."],
            "accessibility_notes": ["Foco visible en acciones."],
            "variables_used": variables or ["ds-color/primary", "ds-spacing/xs"],
            "layers": [
                {
                    "id": "page_header",
                    "node_id": "10:2",
                    "name": "page_header",
                    "role": "display",
                    "component": "Composite/EmployeeProfileShell",
                    "tier": "composite",
                    "visible": True,
                    "enabled": True,
                    "status": "default",
                },
                {
                    "id": "proposal_button",
                    "node_id": "10:3",
                    "name": "proposal_button",
                    "role": "action",
                    "component": "Primitive/Button",
                    "tier": "primitive",
                    "visible": True,
                    "enabled": True,
                    "status": "default",
                    "message": "Proponer correccion",
                },
            ],
        },
        indent=2,
    )


def mapping_text(
    header_extra: bool = True,
    header_node: str = "10:2",
    action_node: str = "10:3",
) -> str:
    header = "| State | Component state | Figma node | DOM marker | Mock | Vaadin component |"
    divider = "| :--- | :--- | :--- | :--- | :--- | :--- |"
    if not header_extra:
        header = "| State | Component state | DOM marker | Mock | Vaadin component |"
        divider = "| :--- | :--- | :--- | :--- | :--- |"
        rows = [
            "| base | page_header | uc17-page-header | figma.png | Div |",
            "| base | proposal_button | uc17-proposal-button | figma.png | Button |",
        ]
    else:
        rows = [
            f"| base | page_header | {header_node} | uc17-page-header | figma.png | Div |",
            f"| base | proposal_button | {action_node} | uc17-proposal-button | figma.png | Button |",
        ]
    return (
        "# UC17 Gestionar Control Horario del Empleado - Vaadin Mapping\n\n"
        "## Implementation Non-Negotiables\n\n"
        + "\n".join([header, divider, *rows])
        + "\n"
    )


def main() -> int:
    cases: list[dict] = []

    def record(name: str, expected: int, proc: subprocess.CompletedProcess, note: str = "") -> None:
        ok = proc.returncode == expected
        cases.append(
            {
                "name": name,
                "ok": ok,
                "expected": expected,
                "exit": proc.returncode,
                "note": note,
                "stderr": proc.stderr.strip()[:400] if not ok else "",
                "stdout": proc.stdout.strip()[:600] if not ok else "",
            }
        )

    with tempfile.TemporaryDirectory(prefix="ui-figma-") as tmp:
        base = Path(tmp)
        ui_root = base / "03 Design" / "UI"
        tokens_path = write(ui_root / "figma" / "tokens.figma.json", tokens_document())
        state = state_file(base)
        write(ui_root / "design-system.yaml", design_system_text(sha256_file(tokens_path)))

        state_dir = ui_root / "screens" / "UC17 Control horario - base"
        write_bytes(state_dir / "figma.png", b"\x89PNG\r\n\x1a\nfake")
        write(state_dir / "figma.metadata.xml", "<node id='10:1' name='UC17 base'/>\n")
        write(state_dir / "figma.variables.json", "{\"ds-color/primary\": \"#00288E\"}\n")
        write(state_dir / "figma.snapshot.json", snapshot_document())
        uc_folder = ui_root / "Visual Specs" / "UC17 Control horario"
        uc_folder.mkdir(parents=True, exist_ok=True)

        library_snapshot = {
            "source_of_truth": "figma",
            "file_key": "LIBRARYKEY1234567890ABCD",
            "file_name": "Registro Horario",
            "captured_at": "2026-12-25",
            "pages": ["00 Foundations", "01 Primitives", "02 Composites", "Workday"],
            "foundations": [
                {"heading": False, "text": "Test Foundations"},
                {"heading": True, "text": "Tokens"},
                {"heading": False, "text": "ds-color · 2 variables"},
                {"heading": True, "text": "Structure"},
                {"heading": False, "text": "01 Primitives · variables and icons only"},
                {"heading": False, "text": "02 Composites · variables plus primitive instances"},
                {"heading": True, "text": "Accessibility"},
                {"heading": False, "text": "Contrast >= 4.5:1"},
            ],
            "components": [
                {
                    "name": "Primitive/Button",
                    "page": "01 Primitives",
                    "tier": "primitive",
                    "kind": "component_set",
                    "variants": ["Tone=Default"],
                    "uses": [],
                    "description": "Button primitive",
                }
            ],
        }
        write(
            ui_root / "figma" / "library.snapshot.json",
            json.dumps(library_snapshot, indent=2, ensure_ascii=False),
        )
        ui_root.mkdir(parents=True, exist_ok=True)
        generated_ds = run(
            "ui_figma.py", "design-system", "--ui-root", str(ui_root)
        )
        record("design system generator ok", 0, generated_ds)
        ds_text = (ui_root / "design-system.yaml").read_text(encoding="utf-8")
        generated_ds_ok = (
            "# GENERATED FROM FIGMA - DO NOT EDIT" in ds_text
            and "componentRules:" in ds_text
            and "Primitive/Button" in ds_text
            and "accessibilityRules:" in ds_text
            and "variables and icons only" in ds_text
        )
        cases.append({"name": "generated design system content", "ok": generated_ds_ok})

        record("tokens validate ok", 0, run("figma_tokens.py", "validate", "--ui-root", str(ui_root)))
        css_out = base / "tokens.css"
        css_proc = run(
            "figma_tokens.py", "css", "--ui-root", str(ui_root), "--out", str(css_out)
        )
        record("tokens css ok", 0, css_proc)
        css_text = css_out.read_text(encoding="utf-8") if css_out.is_file() else ""
        if "--ds-primary: #00288E;" not in css_text or "--ds-space-xs: 4px;" not in css_text:
            cases.append({"name": "tokens css content", "ok": False, "note": css_text[:300]})
        else:
            cases.append({"name": "tokens css content", "ok": True})

        build = run(
            "ui_figma.py", "build", "--ui-root", str(ui_root), "--use-case", "UC17"
        )
        record("manifest build ok", 0, build)
        manifest_path = uc_folder / "_figma-manifest.json"
        spec_path = (
            uc_folder / "UC17 Gestionar Control Horario del Empleado - State base.yaml"
        )
        manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.is_file() else {}
        spec_text = spec_path.read_text(encoding="utf-8") if spec_path.is_file() else ""
        generated = (
            manifest_path.is_file()
            and spec_path.is_file()
            and "# GENERATED FROM FIGMA - DO NOT EDIT" in spec_text
            and "html_mock" not in spec_text
            and manifest.get("states", {}).get("base", {}).get("layers", [{}])[0].get("id")
            == "page_header"
        )
        cases.append({"name": "manifest and generated spec", "ok": generated})

        record("ui_figma validate ok", 0, run("ui_figma.py", "validate", "--ui-root", str(ui_root)))

        mapping_path = ui_root / "Technology Mapping" / "UC17 Gestionar Control Horario del Empleado - Vaadin Mapping.md"
        write(mapping_path, mapping_text())
        record(
            "step 5 v2 complete",
            0,
            run(
                "validate_step.py",
                "--phase",
                "elaboration",
                "--step",
                "5",
                "--file",
                str(mapping_path),
                "--state",
                str(state),
            ),
        )

        record(
            "mapping without Figma node column rejected",
            1,
            run(
                "validate_step.py",
                "--phase",
                "elaboration",
                "--step",
                "5",
                "--file",
                str(
                    write(
                        base / "mapping-no-node.md",
                        mapping_text(header_extra=False).replace(
                            "UC17 Gestionar", "UC17 Gestionar"
                        ),
                    )
                ),
                "--state",
                str(state),
            ),
        )

        bad_node = write(
            base / "mapping-bad-node.md",
            mapping_text(header_node="99:99"),
        )
        proc = run(
            "validate_step.py", "--phase", "elaboration", "--step", "5",
            "--file", str(bad_node), "--state", str(state),
        )
        record("mapping Figma node mismatch rejected", 1, proc)
        if "does not match manifest" not in proc.stdout:
            cases.append({"name": "node mismatch message", "ok": False, "note": proc.stdout[:300]})

        tampered_render = state_dir / "figma.png"
        original_render = tampered_render.read_bytes()
        write_bytes(tampered_render, b"\x89PNG\r\n\x1a\nchanged")
        record(
            "tampered render rejected",
            1,
            run(
                "validate_step.py", "--phase", "elaboration", "--step", "5",
                "--file", str(mapping_path), "--state", str(state),
            ),
        )
        write_bytes(tampered_render, original_render)

        original_spec = spec_path.read_text(encoding="utf-8")
        write(spec_path, original_spec + "  # manual edit\n")
        record(
            "hand-edited generated spec rejected",
            1,
            run(
                "validate_step.py", "--phase", "elaboration", "--step", "5",
                "--file", str(mapping_path), "--state", str(state),
            ),
        )
        write(spec_path, original_spec)

        record(
            "ui_figma validate still ok after restore",
            0,
            run("ui_figma.py", "validate", "--ui-root", str(ui_root)),
        )

        unknown_root = base / "unknown-var" / "03 Design" / "UI"
        write(unknown_root / "figma" / "tokens.figma.json", tokens_document())
        unknown_dir = unknown_root / "screens" / "UC17 Control horario - base"
        write_bytes(unknown_dir / "figma.png", b"\x89PNG\r\n\x1a\nfake")
        write(unknown_dir / "figma.metadata.xml", "<node id='10:1'/>\n")
        write(
            unknown_dir / "figma.snapshot.json",
            snapshot_document(["ds-color/primary", "ds-color/does-not-exist"]),
        )
        proc = run("ui_figma.py", "build", "--ui-root", str(unknown_root), "--use-case", "UC17")
        record("unknown variable rejected on build", 1, proc)
        if "not in tokens snapshot" not in proc.stdout:
            cases.append({"name": "unknown variable message", "ok": False, "note": proc.stdout[:300]})

        manifest_path.unlink()
        proc = run(
            "validate_step.py", "--phase", "elaboration", "--step", "5",
            "--file", str(mapping_path), "--state", str(state),
        )
        record("missing manifest rejected", 1, proc)

    failed = [case for case in cases if not case["ok"]]
    print(json.dumps({"ok": not failed, "cases": cases}, indent=2, ensure_ascii=False))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
