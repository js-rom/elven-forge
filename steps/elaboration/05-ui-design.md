# Step 5 — UI Design

## Mode selection
- If the domain config sets `ui_design.version: "2"`, run the v2 Figma workflow with skill `ui-design-figma` and the v2 contract below.
- Otherwise run the v1 workflow with skill `ui-design` (HTML mock + screenshot per state). Do not mix modes inside a use case.

## Inputs
- Use cases in scope, `System Sequence Diagrams`, `Operation Contracts`, `Supplementary Specification`, `Glossary`.
- v1: for each significant state: screenshot or image, HTML mock with styles, and the design tokens used by that mock.
- v2: Figma MCP connected with the configured library file and screens file (`ui_design.figma.library_file_key`, `screens_file_key`); Figma is the only editable source for the Design System and state visuals. The skill `ui-design-figma` loads the server-side Figma skills before authoring.

## Output contract

### v1
- `Design System`: project-level tokens (color, typography, spacing, radius, elevation), component rules, breakpoints, accessibility.
- `Visual Specs`: one bundle per significant state (base, editing, loading, validation_error, server_error, success, empty, loaded) with mock, component states, layout and accessibility notes.
- `Interaction Spec`: interactive elements, transitions with from/to states, validations, success/error/loading paths, traceability to SSDs and Operation Contracts.
- `UI Technology Mapping`: structure, state-to-UI mapping, transitions, validation/Binder strategy, theming, accessibility and recommended class structure.
- `Implementation Non-Negotiables` inside the `UI Technology Mapping`, mandatory:
  - a region inventory table with one row per `(state, component_states.id)` pair and the columns `State`, `Component state`, `DOM marker`, `Mock`, `Vaadin component`;
  - every `component_states.id` of every Visual Spec appears in that table, with a stable `DOM marker` (`data-testid` or class) that the implementation and its tests must use;
  - forbidden substitutions, feedback placement, action hierarchy and the minimum state assertions per state.

### v2 — Figma
- **Design System**: `design-system.yaml` is a generated snapshot (`# GENERATED FROM FIGMA - DO NOT EDIT`, `source_of_truth: figma`, `source_hash` bound to `figma/tokens.figma.json`) mirrored from the Figma library (`00 Foundations`, `01 Primitives`, `02 Patterns`). Never hand-edited.
- **Figma library**: primitives (`Primitive/<Name>`) use variables and icons only; composites (`Composite/<Name>`) use variables plus primitive instances (and composites without cycles); variants cover meaningful states.
- **Visual Specs**: state inventory derived from SSD/OC first; frames placed on **surface pages by route/shell/tab** (never `UCxx` pages) with sections per `view_id`/mode and named `<view_id> / <state_id>` (owning `use_case` in snapshot/metadata; `state_id` unique per UC); layers named as `component_states.id` (no synthetic `screen`/generic placeholder layers); each state is synced to `screens/<UC label> - <state>/` (`figma.png`, `figma.metadata.xml`, `figma.variables.json`, `figma.snapshot.json`) and materialized by `ui_figma.py build` into one `_figma-manifest.json` per UC plus generated Visual Spec YAML (`source_of_truth: figma`). `html_mock` is not required.
- **Interaction Spec**: authored locally, same content as v1; its `states` and `enter_state` must match the frames 1:1. Figma never decides behavior.
- **UI Technology Mapping**: same content as v1, with a mandatory `Figma node` column in `Implementation Non-Negotiables`: `State | Component state | Figma node | DOM marker | Mock | Vaadin component`. Every row's `Figma node` must equal the node id in `_figma-manifest.json`; default `DOM marker` is `data-testid="<component_states.id>"`.
- Tokens reach the theme as `--ds-*` generated from `tokens.figma.json` in 14B; `get_design_context` output is reference only, never the implementation contract.

## Preconditions
- `OK 4` approved.
- v1: every UI state has an input asset; if an asset is missing, stop and ask.
- v2: `ui_design.version` and Figma file keys configured; Figma MCP reachable; state inventory derived from SSD/OC.

## Rubric
- Every state in scope has a bundle; every transition has an id and a trace to SSD or contract.
- Accessibility constraints are explicit per state.
- The technology mapping does not invent components absent from the Design System.
- Every `component_states.id` appears in `Implementation Non-Negotiables` with a DOM marker; a mapping without that table is incomplete.
- v2: generated artifacts carry the generated header and hashes; no manual edits; every mapping row has a `Figma node` matching the manifest; every frame layer matches a `component_states.id`; every used variable exists in the token snapshot.

## Evidence required
- Four gates in order: `OK 5.SYSTEM`, `OK 5.VISUAL`, `OK 5.INTERACTION`, `OK 5.VAADIN`.
- Final `OK 5` after all four.
- Asset paths per state.
- v1: `validate_step.py --step 5 --file "<UC mapping>"` green for `ui_design`.
- v2: `figma_tokens.py validate`, `ui_figma.py validate` and `validate_step.py --step 5 --file "<UC mapping>"` green for `ui_design` (generated snapshots, manifest, assets and non-negotiables with Figma node).

## Anti-patterns
- Designing UI before the Design System is approved.
- Skipping error, empty or loading states.
- Writing Vaadin code in this step.
- Approving a mapping without `Implementation Non-Negotiables` or without a DOM marker per component state.
- v2: hand-editing generated snapshots or specs; keeping a second editable Design System or Visual Specs; hardcoded values in frames; primitives embedding composites; designing states not derived from SSD/OC; using `get_design_context` output as implementation contract.
