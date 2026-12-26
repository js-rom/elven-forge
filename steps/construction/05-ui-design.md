# Step 5 — UI Design

## Mode selection
- If the domain config sets `ui_design.version: "2"`, run the v2 Figma workflow with skill `ui-design-figma` and the v2 contract below.
- Otherwise run the v1 workflow with skill `ui-design` (HTML mock + screenshot per state), including the non-UI domain tailoring. Do not mix modes inside a use case.

## Inputs
- Use case in scope, `System Sequence Diagrams`, `Operation Contracts`, `Supplementary Specification`, `Glossary`.
- Existing `Design System`, Visual Specs, Interaction Specs and UI Technology Mapping from elaboration or previous iterations.
- v1: for each significant state: screenshot or image, HTML mock with styles, and the design tokens used by that mock.
- v2: Figma MCP connected with the configured library file and screens file; Figma is the only editable source for the Design System and state visuals; existing generated snapshots stay authoritative for prior use cases.

## Output contract

### v1
- If the project has no UI scope or the selected use case has no UI views, record `skipped: no UI scope` with the tailoring rationale in the journal and request `OK 5`; do not invent UI work.
- Update the project-level `Design System` only when the delta requires new tokens or component rules; keep it valid for the whole project.
- `Visual Specs`: one bundle per significant state of the selected UC (base, editing, loading, validation_error, server_error, success, empty, loaded) with mock, component states, layout and accessibility notes.
- `Interaction Spec`: interactive elements, transitions, validations, success/error/loading paths, traceability to SSDs and Operation Contracts.
- `UI Technology Mapping`: structure, state-to-UI mapping, transitions, validation/Binder strategy, theming, accessibility and recommended class structure.
- `Implementation Non-Negotiables` inside the `UI Technology Mapping`, mandatory:
  - region inventory table with one row per `(state, component_states.id)` pair and columns `State`, `Component state`, `DOM marker`, `Mock`, `Vaadin component`;
  - every `component_states.id` of every Visual Spec appears with a stable DOM marker;
  - forbidden substitutions, feedback placement, action hierarchy and minimum state assertions per state.

### v2 — Figma
- If the selected use case has no UI views, keep the `skipped: no UI scope` tailoring and request `OK 5`.
- **Design System**: regenerate `design-system.yaml` + `figma/tokens.figma.json` only for a library delta (new/changed variables or primitives/composites); snapshots stay generated and hash-bound. Library pages remain `00 Foundations`, `01 Primitives`, `02 Patterns`.
- **Visual Specs**: derive states from SSD/OC, add/update frames in the **owning surface page and section** (route/shell/tab page, never a new `UCxx` page), named `<view_id> / <state_id>` with `use_case` in snapshot, sync snapshots and regenerate `_figma-manifest.json` (one per `use_case`) + Visual Specs; reorganize existing frames by moving them (preserving `node_id`s); existing prior-use-case states and node ids are preserved unless explicitly reopened (design delta).
- **Interaction Spec**: authored locally; existing states keep their ids; new states extend the spec and the manifest without breaking prior views.
- **UI Technology Mapping**: `Implementation Non-Negotiables` carries `Figma node` per row, matching the manifest; DOM markers remain stable for implementation and tests.
- `html_mock` is not required in v2; `get_design_context` is reference only.

## Preconditions
- `OK 4` approved.
- v1: every UI state has an input asset; if an asset is missing, stop and ask.
- v2: `ui_design.version` and Figma file keys configured; Figma MCP reachable; for a design delta, existing approved snapshots are loaded first.
- When the domain has no UI scope, the config tailoring or approved rationale is available.

## Rubric
- Every state in scope has a bundle; every transition has an id and a trace to SSD or contract.
- Accessibility constraints are explicit per state.
- The technology mapping does not invent components absent from the Design System.
- Every `component_states.id` appears in `Implementation Non-Negotiables` with a DOM marker.
- Existing phases/states keep their ids; new states extend the mapping without breaking prior UC views.
- v2: generated artifacts carry the generated header and hashes; no manual edits; every mapping row has a `Figma node` matching the manifest; every frame layer matches a `component_states.id`; every used variable exists in the token snapshot.

## Evidence required
- Four gates in order: `OK 5.SYSTEM`, `OK 5.VISUAL`, `OK 5.INTERACTION`, `OK 5.VAADIN`.
- Final `OK 5` after all four; or the explicit `skipped: no UI scope` rationale.
- Asset paths per state.
- v1: `validate_step.py --step 5 --file "<UC mapping>"` green for `ui_design` when UI exists.
- v2: `figma_tokens.py validate`, `ui_figma.py validate` and `validate_step.py --step 5 --file "<UC mapping>"` green for `ui_design`.

## Anti-patterns
- Designing UI before the Design System is approved.
- Skipping error, empty or loading states.
- Writing Vaadin code in this step.
- Approving a mapping without `Implementation Non-Negotiables` or without a DOM marker per component state.
- Inventing UI work in a non-UI domain.
- v2: hand-editing generated snapshots or specs; keeping a second editable Design System or Visual Specs; hardcoded values in frames; primitives embedding composites; designing states not derived from SSD/OC; using `get_design_context` output as implementation contract.
