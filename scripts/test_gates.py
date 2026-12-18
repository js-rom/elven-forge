#!/usr/bin/env python3
"""Negative and positive tests for validate_step.py and gate.py.

Covers the F3.6 acceptance:
  1. missing section      -> validate exits 1
  2. broken link          -> validate exits 1
  3. hash mismatch        -> gate exits 1
  4. out-of-order gate    -> gate exits 1
  5. valid gate           -> gate exits 0
  6. batch approval       -> no per-step hash, recorded with draft_hash null
  7. persist binding      -> gate exits 1 when the artifact differs from the approved draft
  8. approval binding ok  -> gate exits 0 when hashes match

Stdlib only. Exit codes: 0 = all cases pass, 1 = at least one failed.
"""

from __future__ import annotations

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


def run(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / script), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        cwd=REPO_ROOT,
    )


def state_elaboration(directory: Path, current: str) -> Path:
    text = f"""phase: elaboration
iteration: E99
domain: test
status: in_progress
date: 2026-11-26
current_step: {current}
last_approved_step: 1
approved_steps: [1, 2, 3, 4, 5, 7, 8, 9A, 9B, 10, 11, 12, 13, 14A, 14B, 14C]
pending_steps: [{current}]
scope: "test"
summary: "test"
journal: journal/E99
approvals: []

artifacts:
  08 Project Management:
    - id: Iteration Plan
      path: plan.md
      status: persisted
      created_at_step: 1
      refined_at_steps: []
      depends_on: []
  05 Test:
    - id: Test Plan
      path: 05 Test/99 E99 Test plan.md
      status: approved
      created_at_step: 14
      refined_at_steps: []
      depends_on: []
"""
    return write(directory / "state-elab.yaml", text)


def state_construction(directory: Path, current: str) -> Path:
    text = f"""phase: construction
iteration: C1
domain: test
status: in_progress
date: 2026-12-18
current_step: {current}
last_approved_step: 14C
approved_steps: [1, 2, 3, 4, 5, 7, 8, 9A, 9B, 10, 11, 12, 13, 14A, 14B, 14C]
pending_steps: [{current}]
scope: "test"
summary: "test"
journal: journal/C1
approvals: []

artifacts:
  08 Project Management:
    - id: Iteration Plan
      path: 08 Project Management/01 C1 Plan.md
      status: persisted
      created_at_step: 1
      refined_at_steps: []
      depends_on: []
    - id: Iteration Verification
      path: 08 Project Management/01 C1 Verification.md
      status: approved
      created_at_step: 15
      refined_at_steps: []
      depends_on: []
  06 Deployment:
    - id: Deployment Backlog
      path: 06 Deployment/deployment-backlog.md
      status: approved
      created_at_step: 1
      refined_at_steps: []
      depends_on: []
"""
    return write(directory / "state-construction.yaml", text)


def state_inception(directory: Path, current: str) -> Path:
    text = f"""phase: inception
iteration: I9
domain: test
status: in_progress
date: 2026-11-26
current_step: {current}
last_approved_step: 4
approved_steps: [1, 2, 3, 4]
pending_steps: [{current}]
scope: "test"
summary: "test"
journal: journal/I9
approvals: []

artifacts:
  02 Requirements:
    - id: Vision and Business Case
      path: 02 Requirements/vision.md
      status: approved
      created_at_step: 1
      refined_at_steps: []
      depends_on: []
"""
    return write(directory / "state-inc.yaml", text)


def main() -> int:
    base = Path(tempfile.mkdtemp(prefix="up-gates-"))
    cases: list[dict] = []

    def record(name: str, expected: int, result: subprocess.CompletedProcess, note: str = "") -> None:
        cases.append(
            {
                "case": name,
                "expected_exit": expected,
                "actual_exit": result.returncode,
                "ok": result.returncode == expected,
                "note": note,
            }
        )

    def record_files(name: str, result: subprocess.CompletedProcess, expected: Path, unexpected: Path) -> None:
        """Assert which file validate_step resolved from the state."""
        try:
            files = [Path(item).resolve() for item in json.loads(result.stdout).get("files", [])]
        except (json.JSONDecodeError, AttributeError):
            files = []
        ok = expected.resolve() in files and unexpected.resolve() not in files
        cases.append(
            {
                "case": name,
                "expected_exit": None,
                "actual_exit": result.returncode,
                "ok": ok,
                "note": str(files),
            }
        )

    missing = write(base / "missing.md", "# Domain Model\n\nNo required headings.\n")
    record(
        "missing section",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "3",
            "--file", str(missing), "--state", str(state_elaboration(base, "14D"))),
    )

    hyphenated = write(
        base / "hyphenated.md",
        "# Domain Model\n\n"
        "## Conceptual Model\n\n"
        "```plantuml\n@startuml\nclass A\n@enduml\n```\n\n"
        "## Sub-domain Diagrams\n\n"
        "## Trace to Use Cases\n\n"
        "| Use Case | Concepts | Invariants | Semantics |\n"
        "| :--- | :--- | :--- | :--- |\n"
        "| UC01 | `A` | I1 | Admin |\n\n"
        "## Validation Checklist\n",
    )
    record(
        "hyphenated heading",
        0,
        run("validate_step.py", "--phase", "elaboration", "--step", "2",
            "--file", str(hyphenated), "--state", str(state_elaboration(base, "14D"))),
        "required heading 'Sub-domain Diagrams' must match despite the escaped hyphen",
    )

    headings = "\n".join(
        [
            "# UCR", "", "## Revision History", "", "## Goal", "", "## Inputs and References", "",
            "## Scenario Mapping", "", "## Scenario Realizations", "",
            "## Consolidated Design Class View (Use Case Level)", "", "## Validation Checklist", "",
            "![broken](missing.svg)", "",
        ]
    )
    broken = write(base / "broken-link.md", headings)
    record(
        "broken link",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "10",
            "--file", str(broken), "--state", str(state_elaboration(base, "14D"))),
    )

    draft = write(base / "draft.md", "approved content\n")
    gate_state = state_elaboration(base, "14D")
    record(
        "hash mismatch",
        1,
        run("gate.py", "--state", str(gate_state), "--token", "OK PASO 14D",
            "--draft", str(draft), "--expect-hash", "sha256:deadbeef"),
    )
    record(
        "out of order",
        1,
        run("gate.py", "--state", str(gate_state), "--token", "OK PASO 14B"),
    )
    record(
        "valid gate",
        0,
        run("gate.py", "--state", str(gate_state), "--token", "OK PASO 14D"),
    )

    batch_state = state_inception(base, "5")
    batch_result = run(
        "gate.py", "--state", str(batch_state), "--token", "OK PASO 5", "--record"
    )
    recorded_null = 'draft_hash: null' in batch_state.read_text(encoding="utf-8")
    record("batch approval", 0, batch_result, "draft_hash null" if recorded_null else "draft_hash bound")
    if not recorded_null:
        cases[-1]["ok"] = False

    # The schema state template carries a trailing comment on the approvals line.
    # Recording must replace that line, not insert a second approvals block.
    commented_state = write(
        base / "state-commented.yaml",
        state_inception(base, "5").read_text(encoding="utf-8").replace(
            "approvals: []", "approvals: []                         # one entry per gate"
        ),
    )
    record(
        "commented approvals line",
        0,
        run("gate.py", "--state", str(commented_state), "--token", "OK PASO 5", "--record"),
    )
    approvals_lines = [
        line
        for line in commented_state.read_text(encoding="utf-8").splitlines()
        if line.startswith("approvals:")
    ]
    if len(approvals_lines) != 1:
        cases[-1]["ok"] = False
        cases[-1]["note"] = f"{len(approvals_lines)} approvals lines"

    # Inception step 8 had no checks at all, so the Supplementary Specification
    # was never validated. The artifact reuses shared.checks.json.
    spec_headings = "\n".join(
        ["# Supplementary Specification", ""]
        + [
            f"## {heading}"
            for heading in (
                "Revision History",
                "Introduction",
                "Table Conventions",
                "F - Functionality (Cross-Cutting)",
                "U - Usability",
                "R - Reliability",
                "P - Performance",
                "S - Supportability",
                "+ - Constraints and External Factors",
                "Open Issues and Follow-ups",
            )
        ]
    ) + "\n"
    spec_state = state_inception(base, "8")
    record(
        "inception step 8 conforming spec",
        0,
        run("validate_step.py", "--phase", "inception", "--step", "8",
            "--file", str(write(base / "spec-complete.md", spec_headings)), "--state", str(spec_state)),
    )
    record(
        "inception step 8 missing heading",
        1,
        run("validate_step.py", "--phase", "inception", "--step", "8",
            "--file", str(write(base / "spec-incomplete.md", "# Supplementary Specification\n\n## Introduction\n")),
            "--state", str(spec_state)),
    )

    approved = write(base / "approved.md", "approved content\n")
    changed = write(base / "changed.md", "different content\n")
    import hashlib

    approved_hash = "sha256:" + hashlib.sha256(approved.read_bytes()).hexdigest()
    persist_state = state_elaboration(base, "14D")
    text = persist_state.read_text(encoding="utf-8").replace(
        "approvals: []",
        "approvals:\n  - phase: elaboration\n    step: \"14D\"\n    token: \"OK PASO 14D\"\n"
        f"    draft_hash: {approved_hash}\n    persisted_hash: null\n    at: 2026-11-26T10:00:00",
    )
    persist_state.write_text(text, encoding="utf-8", newline="\n")
    record(
        "persist mismatch",
        1,
        run("gate.py", "--state", str(persist_state), "--token", "OK PASO 14D",
            "--draft", str(changed), "--persist"),
    )
    record(
        "persist match",
        0,
        run("gate.py", "--state", str(persist_state), "--token", "OK PASO 14D",
            "--draft", str(approved), "--persist"),
    )

    plan_fixture = write(
        base / "plan.md",
        """# Plan

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Refactor | S1 | reason | outcome |

UC01.
""",
    )

    test_plan_fixture = write(
        base / "test-plan-14b.md",
        """# Test Plan

## Agreed Test List (Step 1 Output)

| Test ID | Scope IDs | Scenario Slice | Preconditions | Input / Trigger | Expected Result | Selection Rationale | Priority | Status | Test file | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| T-01 | S1 | UC01 slice | pre | in | out | why | High | planned | - | cmd |

## Deferred Items

| Test ID | Reason | Approved by |
| :--- | :--- | :--- |
| - | none | - |

## Traceability

UC01.
""",
    )
    record(
        "14B planned status",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "14B",
            "--file", str(test_plan_fixture), "--state", str(state_elaboration(base, "14B")),
            "--from-file", str(plan_fixture), "--to-file", str(test_plan_fixture)),
    )

    acceptance_fixture = write(
        base / "acceptance-14c.md",
        """# Acceptance

## Scenario List (Agreed Acceptance List - 14A Output)

| Scenario ID | Scope ID | Gherkin | UC Step / Extension | Domain Invariant | Interaction Spec | Feature file | Planned execution | Priority |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| A-01 | S1 | s | UC01 | I1 | N/A | f | yes | High |
| A-02 | S1 | s | UC01 | I1 | N/A | f | yes | High |

## Scenario Reconciliation (14C)

| Scenario ID | Feature file | Executed | Result | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| A-01 | f | skip | GREEN | cmd |

## Execution Evidence (14C)

| Run | Result |
| :--- | :--- |
| cmd | 1 |
""",
    )
    record(
        "14C skipped scenario",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "14C",
            "--file", str(acceptance_fixture), "--state", str(state_elaboration(base, "14C"))),
    )

    # ---- UI fidelity (step 5, 14B, 14D) ----
    ui_spec_dir = base / "03 Design" / "UI" / "Visual Specs" / "UC27 Consultar Notificaciones"
    ui_spec_dir.mkdir(parents=True, exist_ok=True)
    (base / "03 Design" / "UI" / "Technology Mapping").mkdir(parents=True, exist_ok=True)
    (base / "03 Design" / "UI" / "screens").mkdir(parents=True, exist_ok=True)
    write(base / "03 Design" / "UI" / "design-system.yaml",
          "name: X\nversion: \"1\"\ntypography:\nspacing:\ncomponentRules:\nresponsiveRules:\naccessibilityRules:\n")
    write(base / "03 Design" / "UI" / "screens" / "loaded.png", "png")
    write(base / "03 Design" / "UI" / "screens" / "loaded.html", "<html></html>")
    visual_spec = write(
        ui_spec_dir / "UC27 Consultar Notificaciones - State loaded.yaml",
        """state_visual_spec:
  view_id: notification_inbox
  use_case: UC27 - Consultar Notificaciones
  state_id: loaded
  assets:
    screenshot: "03 Design/UI/screens/loaded.png"
    html_mock: "03 Design/UI/screens/loaded.html"
  component_states:
    - { id: page_header, role: display }
    - { id: notification_list, role: display }
  layout_notes:
    - "note"
  accessibility_notes:
    - "note"
""",
    )
    mapping = base / "03 Design" / "UI" / "Technology Mapping" / "UC27 Consultar Notificaciones - Vaadin Mapping.md"
    write(mapping, "# UC27 Mapping\n\n## 1. Inputs\n")
    record(
        "ui design missing non-negotiables",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "5",
            "--file", str(mapping), "--state", str(state_elaboration(base, "5"))),
    )
    write(
        mapping,
        """# UC27 Mapping

## Implementation Non-Negotiables

| State | Component state | DOM marker | Mock | Vaadin component |
| :--- | :--- | :--- | :--- | :--- |
| loaded | page_header | notification-page-header | m | H1 |
| loaded | notification_list | notification-list | m | VerticalLayout |
""",
    )
    record(
        "ui design complete",
        0,
        run("validate_step.py", "--phase", "elaboration", "--step", "5",
            "--file", str(mapping), "--state", str(state_elaboration(base, "5"))),
    )

    plan_uc27 = write(
        base / "plan-uc27.md",
        """# Plan

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Refactor | S1 | reason | outcome |

UC27.
""",
    )
    test_plan_ui = """# Test Plan

## Agreed Test List (Step 1 Output)

| Test ID | Scope IDs | Scenario Slice | Preconditions | Input / Trigger | Expected Result | Selection Rationale | Priority | Status | Test file | Evidence |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| T-01 | S1 | UC27 slice | pre | in | out | why | High | implemented | A.java | cmd |

## Deferred Items

| Test ID | Reason | Approved by |
| :--- | :--- | :--- |
| - | none | - |

## UI Fidelity (14B)

| State | Component state | DOM marker | Test ID | Evidence | Verdict | Debt | Route |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| loaded | page_header | notification-page-header | T-01 | T-01 | COVERED | - | - |
| loaded | notification_list | notification-list | T-01 | T-01 | COVERED | - | - |

## Traceability

UC27.
"""
    test_plan_ui_path = write(base / "test-plan-ui.md", test_plan_ui)
    record(
        "14B ui fidelity complete",
        0,
        run("validate_step.py", "--phase", "elaboration", "--step", "14B",
            "--file", str(test_plan_ui_path), "--state", str(state_elaboration(base, "14B")),
            "--from-file", str(plan_uc27), "--to-file", str(test_plan_ui_path)),
    )
    missing_ui = write(
        base / "test-plan-ui-missing.md",
        test_plan_ui.replace(
            "| loaded | notification_list | notification-list | T-01 | T-01 | COVERED | - | - |\n", ""
        ),
    )
    missing_ui_result = run(
        "validate_step.py", "--phase", "elaboration", "--step", "14B",
        "--file", str(missing_ui), "--state", str(state_elaboration(base, "14B")),
        "--from-file", str(plan_uc27), "--to-file", str(missing_ui),
    )
    record("14B ui fidelity missing pair", 1, missing_ui_result)
    if "loaded/notification_list" not in missing_ui_result.stdout:
        cases[-1]["ok"] = False
        cases[-1]["note"] = "missing pair not reported"

    structural_ui = write(
        base / "test-plan-ui-structural.md",
        test_plan_ui.replace(
            "| loaded | page_header | notification-page-header | T-01 | T-01 | COVERED | - | - |",
            "| loaded | page_header |  | T-01 | T-01 | COVERED | - | - |",
        ),
    )
    record(
        "14B ui fidelity empty marker",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "14B",
            "--file", str(structural_ui), "--state", str(state_elaboration(base, "14B")),
            "--from-file", str(plan_uc27), "--to-file", str(structural_ui)),
    )

    deferred_ui = write(
        base / "test-plan-ui-deferred.md",
        test_plan_ui.replace(
            "| loaded | notification_list | notification-list | T-01 | T-01 | COVERED | - | - |",
            "| loaded | notification_list | notification-list | T-01 | T-01 | DEFERRED | - | - |",
        ),
    )
    record(
        "14B ui fidelity deferred without debt",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "14B",
            "--file", str(deferred_ui), "--state", str(state_elaboration(base, "14B")),
            "--from-file", str(plan_uc27), "--to-file", str(deferred_ui)),
    )

    verification_text = """# Verification

## Design Conformance (14D)

| Element | Source | Implementation | Verdict | Action |
| :--- | :--- | :--- | :--- | :--- |
| e | s | i | MISSING | fix |

## UI Conformance (14D)

| State | Component state | Mock | Implementation | Evidence | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |
| loaded | page_header | m | i | 03 Design/UI/screens/loaded.png | MATCH |
| loaded | notification_list | m | i | 03 Design/UI/screens/loaded.png | MATCH |

## Iteration Plan Coverage (14D)

| Scope ID | UC/Scenario | Design | Implementation | Test IDs | A-IDs | Evidence | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | UC27 | d | i | T-01 | A-01 | cmd | MISSING |

## Iteration Exit Criteria (14D)

| Criterion | Evidence | Verdict |
| :--- | :--- | :--- |
| c | e | NOT MET |

## Build Evidence

- ok

## Verdict

| Check | Verdict |
| :--- | :--- |
| Design Conformance | MISSING |
| Iteration Plan Coverage | MISSING |
| Iteration Exit Criteria | NOT MET |
| Overall | NOT READY |
"""
    verification_negative = write(base / "verification-14d.md", verification_text)
    record(
        "14D missing coverage",
        1,
        run("validate_step.py", "--phase", "elaboration", "--step", "14D",
            "--file", str(verification_negative), "--state", str(state_elaboration(base, "14D"))),
    )

    verification_positive = write(
        base / "verification-14d-ok.md",
        verification_text.replace("| MISSING |", "| COVERED |")
        .replace("| NOT MET |", "| MET |")
        .replace("| Overall | NOT READY |", "| Overall | READY |"),
    )
    record(
        "14D ready",
        0,
        run("validate_step.py", "--phase", "elaboration", "--step", "14D",
            "--file", str(verification_positive), "--state", str(state_elaboration(base, "14D"))),
    )

    guard_root = base / "source"
    write(guard_root / "src/test/resources/features/a.feature", "Feature: A\n")
    write(guard_root / "src/test/java/A.java", "class A {}\n")
    guard_state = write(
        base / "state-guard.yaml",
        "phase: elaboration\niteration: I9\ndomain: test\nstatus: in_progress\ncurrent_step: 14B\njournal: journal/I9\n",
    )
    record(
        "guard features record",
        0,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--features", "--record"),
    )
    record(
        "guard features verify",
        0,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--features", "--verify"),
    )
    write(guard_root / "src/test/resources/features/a.feature", "Feature: A changed\n")
    record(
        "guard feature change",
        1,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--features", "--verify"),
    )
    record(
        "guard tests record",
        0,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--tests", "--record"),
    )
    record(
        "guard record refuses silent overwrite",
        1,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--tests", "--record"),
    )
    record(
        "guard reopen requires reason",
        2,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--tests", "--record", "--reopen"),
    )
    record(
        "guard reopen with reason",
        0,
        run(
            "test_guard.py",
            "--state",
            str(guard_state),
            "--source-root",
            str(guard_root),
            "--tests",
            "--record",
            "--reopen",
            "--reason",
            "MUT: weak assertion",
        ),
    )
    guard_baseline = base / "journal" / "I9" / "test-baseline.json"
    reopen_history = json.loads(guard_baseline.read_text(encoding="utf-8")).get("reopen", [])
    has_reason = any("weak assertion" in item.get("reason", "") for item in reopen_history)
    cases.append(
        {
            "case": "guard reopen history",
            "expected_exit": 0,
            "actual_exit": 0 if has_reason else 1,
            "ok": has_reason,
            "note": f"reason recorded: {has_reason}",
        }
    )
    write(guard_root / "src/test/java/A.java", "class A { int x; }\n")
    record(
        "guard test change",
        1,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--tests", "--verify"),
    )
    write(guard_root / "src/test/java/A.java", "class A {}\n")
    record(
        "guard test restore",
        0,
        run("test_guard.py", "--state", str(guard_state), "--source-root", str(guard_root), "--tests", "--verify"),
    )

    mutation_dir = base / "mutation"
    mutation_dir.mkdir(parents=True, exist_ok=True)

    def mutation_node(status: str, cls: str, method: str, line: int, mutator: str, tests: int = 1) -> str:
        detected = "true" if status == "KILLED" else "false"
        return (
            f"<mutation detected='{detected}' status='{status}' numberOfTestsRun='{tests}'>"
            f"<sourceFile>X.java</sourceFile><mutatedClass>{cls}</mutatedClass>"
            f"<mutatedMethod>{method}</mutatedMethod><lineNumber>{line}</lineNumber>"
            f"<mutator>org.pitest.mutationtest.engine.gregor.mutators.{mutator}</mutator>"
            "<killingTest/><description>d</description></mutation>"
        )

    def write_mutations(name: str, nodes: list[str]) -> Path:
        return write(mutation_dir / name, "<mutations partial='false'>" + "".join(nodes) + "</mutations>")

    policy = "com.x.Policy"
    mixed = write_mutations(
        "mixed.xml",
        [
            mutation_node("KILLED", policy, "check", 5, "NegateConditionalsMutator"),
            mutation_node("SURVIVED", policy, "check", 10, "NegateConditionalsMutator"),
            mutation_node("NO_COVERAGE", policy, "check", 12, "NullReturnValsMutator", tests=0),
            mutation_node("NO_COVERAGE", policy, "other", 20, "NegateConditionalsMutator", tests=0),
        ],
    )
    survivor = write_mutations(
        "survivor.xml",
        [
            mutation_node("KILLED", policy, "check", 5, "NegateConditionalsMutator"),
            mutation_node("SURVIVED", policy, "check", 10, "NegateConditionalsMutator"),
        ],
    )
    mutation_allowlist = write(
        mutation_dir / "allowlist.json",
        json.dumps(
            {
                "version": 1,
                "entries": [
                    {
                        "id": "MUT-001",
                        "class": policy,
                        "method": "check",
                        "line": 10,
                        "mutator": "NegateConditionalsMutator",
                        "reason": "Equivalent",
                        "approved_by": "test",
                        "date": "2026-11-27",
                    }
                ],
            }
        ),
    )
    mutation_triage = write(
        mutation_dir / "triage.json",
        json.dumps(
            {
                "entries": [
                    {"key": f"{policy}#check:10:NegateConditionalsMutator", "class": "WEAK_ASSERTION"},
                    {"key": f"{policy}#check:12:NullReturnValsMutator", "class": "MISSING_BEHAVIOR_TEST"},
                    {"key": f"{policy}#other:20:NegateConditionalsMutator", "class": "DEAD_CODE"},
                ]
            }
        ),
    )
    mutation_baseline = write(mutation_dir / "baseline.json", json.dumps({"score": 90.0}))

    record(
        "mutation mixed report",
        0,
        run(
            "mutation_report.py",
            "--xml",
            str(mixed),
            "--iteration",
            "E0",
            "--out-dir",
            str(mutation_dir / "out-mixed"),
        ),
    )
    record(
        "mutation allowlist accepts",
        0,
        run("mutation_report.py", "--xml", str(survivor), "--iteration", "E0", "--allowlist", str(mutation_allowlist)),
    )
    record(
        "mutation blocking invariant",
        1,
        run(
            "mutation_report.py",
            "--xml",
            str(survivor),
            "--iteration",
            "E0",
            "--policy",
            "blocking",
            "--protected-invariants",
            f"{policy}#check",
        ),
    )
    record(
        "mutation regression",
        1,
        run(
            "mutation_report.py",
            "--xml",
            str(survivor),
            "--iteration",
            "E0",
            "--policy",
            "blocking",
            "--baseline",
            str(mutation_baseline),
        ),
    )
    record(
        "mutation strict needs triage",
        1,
        run("mutation_report.py", "--xml", str(mixed), "--iteration", "E0", "--strict-triage"),
    )
    record(
        "mutation strict with triage",
        0,
        run(
            "mutation_report.py",
            "--xml",
            str(mixed),
            "--iteration",
            "E0",
            "--strict-triage",
            "--triage",
            str(mutation_triage),
        ),
    )
    record(
        "mutation missing report",
        2,
        run("mutation_report.py", "--xml", str(mutation_dir / "nope.xml"), "--iteration", "E0"),
    )

    quality_dir = base / "quality"
    quality_dir.mkdir(parents=True, exist_ok=True)

    def quality_snapshot(name: str, issues: list[dict], coverage: str = "85", duplication: str = "1") -> Path:
        payload = {
            "project": "com.x",
            "version": "E0",
            "scope": "new",
            "gate": {"status": "OK", "conditions": []},
            "measures": [
                {"metric": "new_coverage", "value": coverage},
                {"metric": "new_duplicated_lines_density", "value": duplication},
                {"metric": "new_lines", "value": "100"},
            ],
            "issues": {"total": len(issues), "list": issues},
        }
        return write(quality_dir / name, json.dumps(payload))

    def quality_issue(rule: str = "java:S123", kind: str = "BUG", severity: str = "CRITICAL") -> dict:
        return {
            "key": f"issue-{rule}",
            "rule": rule,
            "type": kind,
            "severity": severity,
            "component": "com.x:src/main/java/A.java",
            "line": 10,
            "message": "finding",
            "impacts": [],
        }

    quality_pass = quality_snapshot("pass.json", [])
    quality_critical = quality_snapshot("critical.json", [quality_issue()], coverage="90")
    quality_gap = quality_snapshot("gap.json", [], coverage="70")
    quality_regression = quality_snapshot("regression.json", [], coverage="80")
    quality_allowlist = write(
        quality_dir / "allowlist.json",
        json.dumps(
            {
                "version": 1,
                "entries": [
                    {
                        "id": "Q1",
                        "rule": "java:S123",
                        "component": "src/main/java/A.java",
                        "line": 10,
                        "reason": "false positive",
                        "approved_by": "test",
                        "date": "2026-11-28",
                    }
                ],
            }
        ),
    )
    quality_baseline = write(quality_dir / "baseline.json", json.dumps({"coverage": 90, "duplication": 1}))
    quality_triage = write(
        quality_dir / "triage.json",
        json.dumps({"entries": [{"key": "java:S123#src/main/java/A.java:10", "class": "BUG"}]}),
    )
    quality_smell_minor = quality_snapshot("smell_minor.json", [quality_issue("java:S1", "CODE_SMELL", "MINOR")])
    quality_vuln_minor = quality_snapshot("vuln_minor.json", [quality_issue("java:S2", "VULNERABILITY", "MINOR")])
    quality_hotspot_info = quality_snapshot("hotspot_info.json", [quality_issue("java:S3", "SECURITY_HOTSPOT", "INFO")])
    quality_bug_info = quality_snapshot("bug_info.json", [quality_issue("java:S4", "BUG", "INFO")])
    quality_allowlist_miss = write(
        quality_dir / "allowlist-miss.json",
        json.dumps(
            {
                "version": 1,
                "entries": [
                    {
                        "id": "Q2",
                        "rule": "java:S1",
                        "component": "src/main/java/A.java",
                        "line": 99,
                        "reason": "different line",
                        "approved_by": "test",
                        "date": "2026-11-28",
                    }
                ],
            }
        ),
    )

    record(
        "quality pass",
        0,
        run("quality_report.py", "--snapshot", str(quality_pass), "--iteration", "E0"),
    )
    record(
        "quality critical blocks",
        1,
        run("quality_report.py", "--snapshot", str(quality_critical), "--iteration", "E0", "--policy", "blocking"),
    )
    record(
        "quality coverage gap advisory",
        0,
        run("quality_report.py", "--snapshot", str(quality_gap), "--iteration", "E0"),
    )
    record(
        "quality regression blocks",
        1,
        run(
            "quality_report.py",
            "--snapshot",
            str(quality_regression),
            "--iteration",
            "E0",
            "--policy",
            "blocking",
            "--baseline",
            str(quality_baseline),
        ),
    )
    record(
        "quality allowlist accepts",
        0,
        run("quality_report.py", "--snapshot", str(quality_critical), "--iteration", "E0", "--allowlist", str(quality_allowlist)),
    )
    record(
        "quality strict needs triage",
        1,
        run("quality_report.py", "--snapshot", str(quality_critical), "--iteration", "E0", "--strict-triage"),
    )
    record(
        "quality strict with triage",
        0,
        run(
            "quality_report.py",
            "--snapshot",
            str(quality_critical),
            "--iteration",
            "E0",
            "--strict-triage",
            "--triage",
            str(quality_triage),
        ),
    )
    record(
        "quality missing snapshot",
        2,
        run("quality_report.py", "--snapshot", str(quality_dir / "nope.json"), "--iteration", "E0"),
    )
    record(
        "quality strict code smell minor blocks",
        1,
        run("quality_report.py", "--snapshot", str(quality_smell_minor), "--iteration", "E0", "--policy", "blocking"),
    )
    record(
        "quality strict vulnerability minor blocks",
        1,
        run("quality_report.py", "--snapshot", str(quality_vuln_minor), "--iteration", "E0", "--policy", "blocking"),
    )
    record(
        "quality strict security hotspot info blocks",
        1,
        run("quality_report.py", "--snapshot", str(quality_hotspot_info), "--iteration", "E0", "--policy", "blocking"),
    )
    record(
        "quality strict bug info blocks",
        1,
        run("quality_report.py", "--snapshot", str(quality_bug_info), "--iteration", "E0", "--policy", "blocking"),
    )
    record(
        "quality strict allowlist exact accepts",
        0,
        run(
            "quality_report.py",
            "--snapshot",
            str(quality_critical),
            "--iteration",
            "E0",
            "--policy",
            "blocking",
            "--allowlist",
            str(quality_allowlist),
        ),
    )
    record(
        "quality strict allowlist miss blocks",
        1,
        run(
            "quality_report.py",
            "--snapshot",
            str(quality_smell_minor),
            "--iteration",
            "E0",
            "--policy",
            "blocking",
            "--allowlist",
            str(quality_allowlist_miss),
        ),
    )
    record(
        "quality advisory code smell stays advisory",
        0,
        run("quality_report.py", "--snapshot", str(quality_smell_minor), "--iteration", "E0"),
    )

    # Artifacts may live under an artifacts_root separate from the domain dir.
    # Step 2 resolves its artifact from the state, so the report shows which file
    # was actually validated.
    def outside_domain(folder: Path, store: Path) -> Path:
        write(folder / "config.yaml", f"domain: {folder.name}\nschema: default\nartifacts_root: {store.as_posix()}\n")
        return write(
            folder / "state.yaml",
            """phase: elaboration
iteration: E99
domain: outside
status: in_progress
date: 2026-11-26
current_step: 2
last_approved_step: 1
approved_steps: [1]
pending_steps: [2]
scope: "test"
summary: "test"
journal: journal/E99
approvals: []

artifacts:
  01 Business Modeling:
    - id: Domain Model
      path: 01 Business Modeling/Domain Model.md
      status: persisted
      created_at_step: 2
      refined_at_steps: []
      depends_on: []
""",
        )

    separated = base / "separated"
    separated_store = base / "separated-store"
    separated_state = outside_domain(separated, separated_store)
    separated_artifact = write(separated_store / "01 Business Modeling" / "Domain Model.md", "# Domain Model\n")
    write(separated / "01 Business Modeling" / "Domain Model.md", "# Domain Model\n")
    record_files(
        "artifact resolved from artifacts_root",
        run("validate_step.py", "--state", str(separated_state), "--step", "2"),
        separated_artifact,
        separated / "01 Business Modeling" / "Domain Model.md",
    )

    stranded = base / "stranded"
    stranded_store = base / "stranded-store"
    stranded_state = outside_domain(stranded, stranded_store)
    stranded_artifact = write(stranded / "01 Business Modeling" / "Domain Model.md", "# Domain Model\n")
    record_files(
        "artifact not read from the state dir",
        run("validate_step.py", "--state", str(stranded_state), "--step", "2"),
        stranded_store / "01 Business Modeling" / "Domain Model.md",
        stranded_artifact,
    )

    # ---- ui_guard ----
    guard_ui = base / "ui-guard"
    write(guard_ui / "03 Design" / "UI" / "design-system.yaml", "name: X\n")
    write(guard_ui / "03 Design" / "UI" / "Visual Specs" / "UC01" / "state.yaml", "state_id: loaded\n")
    guard_ui_state = write(
        guard_ui / "state.yaml",
        "phase: elaboration\niteration: E98\ndomain: ui\nstatus: in_progress\ncurrent_step: 14B\njournal: journal/E98\n",
    )
    record("ui guard record", 0, run("ui_guard.py", "--state", str(guard_ui_state), "--record"))
    record("ui guard verify", 0, run("ui_guard.py", "--state", str(guard_ui_state), "--verify"))
    write(guard_ui / "03 Design" / "UI" / "Visual Specs" / "UC01" / "state.yaml",
          "state_id: loaded\nchanged: true\n")
    record("ui guard change", 1, run("ui_guard.py", "--state", str(guard_ui_state), "--verify"))
    record("ui guard refuses silent overwrite", 1, run("ui_guard.py", "--state", str(guard_ui_state), "--record"))
    record(
        "ui guard reopen requires reason",
        2,
        run("ui_guard.py", "--state", str(guard_ui_state), "--record", "--reopen"),
    )
    record(
        "ui guard reopen with reason",
        0,
        run("ui_guard.py", "--state", str(guard_ui_state), "--record", "--reopen",
            "--reason", "approved design delta"),
    )
    record("ui guard verify after reopen", 0, run("ui_guard.py", "--state", str(guard_ui_state), "--verify"))

    gate_ui_state = state_elaboration(base, "14B")
    record("ui guard record for gate", 0, run("ui_guard.py", "--state", str(gate_ui_state), "--record"))
    record(
        "14B UI subgate accepted",
        0,
        run("gate.py", "--state", str(gate_ui_state), "--token", "OK 14B.UI"),
    )
    record(
        "14B unknown subgate rejected",
        1,
        run("gate.py", "--state", str(gate_ui_state), "--token", "OK 14B.XYZ"),
    )
    record(
        "14B final gate requires UI subgate",
        1,
        run("gate.py", "--state", str(gate_ui_state), "--token", "OK 14B"),
    )
    record(
        "14B UI subgate record",
        0,
        run("gate.py", "--state", str(gate_ui_state), "--token", "OK 14B.UI", "--record"),
    )
    record(
        "14B final gate after UI subgate",
        0,
        run("gate.py", "--state", str(gate_ui_state), "--token", "OK 14B"),
    )

    revision_state = state_elaboration(base, "14D")
    record(
        "revision out of order accepted",
        0,
        run("gate.py", "--state", str(revision_state), "--token", "OK 5.VAADIN",
            "--revision", "--reason", "approved UI design delta"),
    )
    record(
        "revision requires reason",
        1,
        run("gate.py", "--state", str(revision_state), "--token", "OK 5.VAADIN", "--revision"),
    )
    record(
        "revision only for approved steps",
        1,
        run("gate.py", "--state", str(revision_state), "--token", "OK 15",
            "--revision", "--reason", "not approved yet"),
    )

    multi_state = write(
        base / "state-multi.yaml",
        """phase: elaboration
iteration: E99
domain: test
status: in_progress
current_step: 14D
approved_steps: [1, 2, 3, 4, 5]
journal: journal/E99
approvals:
  - phase: elaboration
    step: "1"
    canonical: "OK 1"
    token: "OK 1"
    draft_hash: null
    persisted_hash: null
    at: 2026-11-26T10:00:00
""",
    )
    multi_draft = write(base / "multi-draft.md", "approved content\n")
    record(
        "record on non-empty approvals",
        0,
        run("gate.py", "--state", str(multi_state), "--token", "OK 5.VAADIN",
            "--revision", "--reason", "delta", "--draft", str(multi_draft), "--record"),
    )
    record(
        "persist on non-empty approvals",
        0,
        run("gate.py", "--state", str(multi_state), "--token", "OK 5.VAADIN",
            "--revision", "--reason", "delta", "--draft", str(multi_draft), "--persist"),
    )
    if multi_state.read_text(encoding="utf-8").count("- phase: elaboration") != 2:
        cases[-1]["ok"] = False
        cases[-1]["note"] = "entry appended without its - phase marker"

    # ---- construction flow ----
    cbase = base / "construction"
    construction_state = state_construction(cbase, "14D")
    record(
        "construction valid gate",
        0,
        run("gate.py", "--state", str(construction_state), "--token", "OK 14D"),
    )
    record(
        "construction out of order",
        1,
        run("gate.py", "--state", str(construction_state), "--token", "OK 15"),
    )
    record(
        "construction unknown step rejected",
        1,
        run("gate.py", "--state", str(construction_state), "--token", "OK 14E"),
    )

    backlog_ok = write(
        cbase / "deployment-backlog.md",
        """# Deployment Backlog

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| v1 | 2026-12-18 | initial | test |

## Deployment Context

- Release: R1

## Backlog

| ID | Task | Category | Target iteration | Status | Evidence | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| D-01 | CI workflow | CI/CD | C1 | done | pipeline run | - |
| D-02 | Container image | Container | C2 | pending | - | - |

## Validation Checklist

- [x] every iteration selects one D-xx
""",
    )
    record(
        "construction 14D deployment backlog valid",
        0,
        run("validate_step.py", "--phase", "construction", "--step", "14D",
            "--file", str(backlog_ok), "--state", str(construction_state)),
    )
    backlog_bad = write(
        cbase / "deployment-backlog-bad.md",
        backlog_ok.read_text(encoding="utf-8").replace("| done |", "| blocked |"),
    )
    record(
        "construction 14D invalid status",
        1,
        run("validate_step.py", "--phase", "construction", "--step", "14D",
            "--file", str(backlog_bad), "--state", str(construction_state)),
    )

    write(
        cbase / "08 Project Management" / "01 C1 Plan.md",
        """# C1 Iteration Plan

## Selected Scope Summary

| Scope ID | Priority | Planning Unit | Scope Item | Why Selected | Planned Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | High | Use Case | UC01 | ranking | implemented |
| D1 | High | Deployment | D-01 CI workflow | readiness | pipeline verified |
""",
    )
    verification_construction = """# C1 Iteration Verification

## Design Conformance (14D)

| Element | Source | Implementation | Verdict | Action |
| :--- | :--- | :--- | :--- | :--- |
| e | s | i | MATCH | none |

## UI Conformance (14D)

| State | Component state | Mock | Implementation | Evidence | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- |

not applicable (non-UI domain)

## Iteration Plan Coverage (14D)

| Scope ID | UC/Scenario | Design | Implementation | Test IDs | A-IDs | Evidence | Verdict |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| S1 | UC01 | d | i | T-01 | A-01 | cmd | COVERED |
| D1 | n/a | n/a | CI workflow | n/a | n/a | pipeline run | COVERED |

## Iteration Exit Criteria (14D)

| Criterion | Evidence | Verdict |
| :--- | :--- | :--- |
| c | e | MET |

## Deployability (15)

| Scope ID | Task | Evidence | Verdict |
| :--- | :--- | :--- | :--- |
| D1 | D-01 CI workflow | cmd output | DONE |

## Build Evidence

- ok

## Verdict

| Check | Verdict |
| :--- | :--- |
| Design Conformance | MATCH |
| Iteration Plan Coverage | COVERED |
| Iteration Exit Criteria | MET |
| Deployability | DONE |
| Overall | READY |
"""
    verification_c_ok = write(cbase / "verification-c1-ok.md", verification_construction)
    record(
        "construction 15 verification ready",
        0,
        run("validate_step.py", "--phase", "construction", "--step", "15",
            "--file", str(verification_c_ok), "--state", str(construction_state)),
    )
    verification_c_bad = write(
        cbase / "verification-c1-missing-deploy.md",
        verification_construction.replace("| D1 | D-01 CI workflow | cmd output | DONE |",
                                          "| D1 | D-01 CI workflow | cmd output | MISSING |"),
    )
    record(
        "construction 15 deployability missing blocks",
        1,
        run("validate_step.py", "--phase", "construction", "--step", "15",
            "--file", str(verification_c_bad), "--state", str(construction_state)),
    )

    construction_ui_state = state_construction(cbase, "5")
    record(
        "construction 5 UI subgate accepted",
        0,
        run("gate.py", "--state", str(construction_ui_state), "--token", "OK 5.SYSTEM"),
    )

    failed = [case for case in cases if not case["ok"]]
    print(json.dumps({"ok": not failed, "cases": cases}, indent=2, ensure_ascii=False))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
