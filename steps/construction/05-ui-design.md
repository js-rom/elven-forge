# Step 5 — UI Design

## Inputs
- Use case in scope, `System Sequence Diagrams`, `Operation Contracts`, `Supplementary Specification`, `Glossary`.
- Existing `Design System`, Visual Specs, Interaction Specs and UI Technology Mapping from elaboration or previous iterations.
- For each significant state: screenshot or image, HTML mock with styles, and the design tokens used by that mock.
- Skill `ui-design` and its four-phase workflow; config tailoring for non-UI domains.

## Output contract
- If the project has no UI scope or the selected use case has no UI views, record `skipped: no UI scope` with the tailoring rationale in the journal and request `OK 5`; do not invent UI work.
- Update the project-level `Design System` only when the delta requires new tokens or component rules; keep it valid for the whole project.
- `Visual Specs`: one bundle per significant state of the selected UC (base, editing, loading, validation_error, server_error, success, empty, loaded) with mock, component states, layout and accessibility notes.
- `Interaction Spec`: interactive elements, transitions, validations, success/error/loading paths, traceability to SSDs and Operation Contracts.
- `UI Technology Mapping`: structure, state-to-UI mapping, transitions, validation/Binder strategy, theming, accessibility and recommended class structure.
- `Implementation Non-Negotiables` inside the `UI Technology Mapping`, mandatory:
  - region inventory table with one row per `(state, component_states.id)` pair and columns `State`, `Component state`, `DOM marker`, `Mock`, `Vaadin component`;
  - every `component_states.id` of every Visual Spec appears with a stable `DOM marker`;
  - forbidden substitutions, feedback placement, action hierarchy and minimum state assertions per state.

## Preconditions
- `OK 4` approved.
- Every UI state has an input asset; if an asset is missing, stop and ask.
- When the domain has no UI scope, the config tailoring or approved rationale is available.

## Rubric
- Every state in scope has a bundle; every transition has an id and a trace to SSD or contract.
- Accessibility constraints are explicit per state.
- The technology mapping does not invent components absent from the Design System.
- Every `component_states.id` appears in `Implementation Non-Negotiables` with a DOM marker.
- Existing phases/states keep their ids; new states extend the mapping without breaking prior UC views.

## Evidence required
- Four gates in order: `OK 5.SYSTEM`, `OK 5.VISUAL`, `OK 5.INTERACTION`, `OK 5.VAADIN`.
- Final `OK 5` after all four; or the explicit `skipped: no UI scope` rationale.
- Asset paths per state.
- `validate_step.py --step 5 --file "<UC mapping>"` green for `ui_design` when UI exists.

## Anti-patterns
- Designing UI before the Design System is approved.
- Skipping error, empty or loading states.
- Writing Vaadin code in this step.
- Approving a mapping without `Implementation Non-Negotiables` or without a DOM marker per component state.
- Inventing UI work in a non-UI domain.
