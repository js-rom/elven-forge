---
name: ui-design-figma
description: >
  Step 5 UI Design v2 for the Unified Process. Figma is the single editable
  source for the Design System and the state visuals; local UI artifacts are
  generated offline snapshots. Interaction Spec and Vaadin Mapping stay local
  and traceable to SSDs and Operation Contracts. Use when the domain config
  enables ui_design version 2 (Figma MCP). Triggers: ui design, figma ui,
  design system, visual spec, interaction spec, vaadin mapping, state visual.
license: MIT
metadata:
  author: js-rom
  version: "2.0"
---

# UI Design v2 (Figma MCP)

## Purpose

Produce the step 5 UI Design artifacts with **Figma as the only editable visual
source** and **no duplicate sources of truth**:

| Artifact | Single source | Local artifact |
|---|---|---|
| Design System (tokens, component rules, breakpoints, a11y/visual rules) | Figma library pages (`00 Foundations`, `01 Primitives`, `02 Patterns`) | `design-system.yaml` + `figma/tokens.figma.json` generated snapshots |
| State Visual Specs (frames, layers, variables, render) | Figma screen pages (route/shell/tab surfaces) | generated per-state `*.yaml` + `_figma-manifest.json` + screens snapshots |
| Interaction Spec (behavior, transitions, traceability) | SSD + Operation Contracts — authored locally | `Interaction Specs/*.yaml` |
| Vaadin Mapping + Implementation Non-Negotiables | local implementation contract | `Technology Mapping/*.md` |

The Figma project can be a **single design file** (preferred when the project
keeps library and screens together, e.g. `Registro Horario`) or two files
(library + screens). In both cases the library pages are `00 Foundations`
(tokens, a11y, breakpoints, usage rules), `01 Primitives` and `02 Patterns`,
and screens live on **surface pages organized by stable navigation route, shell
or profile tab** (named `10 <Surface>`, `11 <Surface>`, ... after the library pages
`00`–`02`), with `Section` blocks per `view_id`, audience mode (`admin`/`self`) or
dialog, and one frame per state inside its owning section. A use case does **not**
need its own page: several UCs may share a page or section (e.g. clock-in and event
correction on the same route), and included UCs without a route of their own live
as patterns or sections reused by their callers.

- Single file: `file_key`, `library_file_key` and `screens_file_key` are the
  same key.
- Two files: `library_file_key` is the library file and `screens_file_key` is
  the screens file.

If the domain config does not set `ui_design.version: "2"`, use the v1
`ui-design` skill instead. Never mix v1 HTML mocks into a v2 use case.

## Mandatory Figma MCP reading

Before calling the Figma tools, load the skills served by the Figma MCP server
(`resources/read` or `get_figma_skill`; fallback `skill://figma/<name>/SKILL.md`):

- `/figma-use` — before `use_figma`
- `/figma-generate-library` — before building or extending the library
- `/figma-design-to-code` — before `get_design_context`
- `/figma-code-connect` — before Code Connect calls
- `/figma-generate-design` — before `generate_figma_design` or `html_to_figma`

File session rules:

- Call `create_session` with the target `fileKey` and a concise task description
  once per task; reuse its exact UUID as `sessionId` on every file-tool call.
- If a file must be created, call `create_new_file` first, then `create_session`
  with the returned key.
- Call `use_figma` with bounded nodes (one frame / one component set). Never
  read or generate a whole page in one call.
- `search_design_system` + `get_libraries` are the first lookup of any build
  step: reuse existing variables/components before creating new ones.

## Config

Domain config (`openspec/artifacts/{domain}/config.yaml`):

```yaml
ui_design:
  version: "2"
  figma:
    file_key: "<design file key>"
    library_file_key: "<same key when single file, or library file key>"
    screens_file_key: "<same key when single file, or screens file key>"
```

## Artifact layout

All paths are under the artifacts root (`{artifacts_root}/03 Design/UI/`):

```
design-system.yaml                  generated snapshot (never edit by hand)
figma/tokens.figma.json             library variables snapshot
figma/library.snapshot.json         pages, Foundations text and components snapshot
screens/<UC label> - <state>/
  figma.png                         download_assets render
  figma.metadata.xml                get_metadata snapshot
  figma.variables.json              get_variable_defs snapshot (optional)
  figma.context.md                  get_design_context notes (optional, reference only)
  figma.snapshot.json               normalized state snapshot (layers, metadata, variables)
Visual Specs/<UC folder>/
  _figma-manifest.json              generated manifest (nodes, assets, hashes)
  <UC label> - State <state>.yaml   generated Visual Spec
Interaction Specs/<UC label> - Interaction Spec.yaml   authored locally
Technology Mapping/<UC label> - Vaadin Mapping.md      authored locally
```

Generated files start with `# GENERATED FROM FIGMA - DO NOT EDIT` and carry
hashes. Editing them by hand fails `validate_step.py --step 5`; the only fix is
editing Figma and re-running the sync. `html_mock` is **not** required in v2.

## Pair programming workflow

Driver: agent. Navigator: user. The agent creates or edits Figma frames with
`use_figma`, shows `get_screenshot` output in chat, and the user refines visuals
in Figma and approves each gate.

| Gate | Authorizes |
|---|---|
| `OK 5.SYSTEM` (alias `OK DESIGN SYSTEM`) | Persist Design System snapshot and token snapshot |
| `OK 5.VISUAL` (alias `OK VISUAL`) | Persist state snapshots, manifest and Visual Specs |
| `OK 5.INTERACTION` | Persist Interaction Spec |
| `OK 5.VAADIN` | Persist Vaadin Mapping |
| `OK 5` | Close the step after all four subgates |

Required turn template: draft for the current phase, open questions or
assumptions, explicit `Escribe OK 5.<GATE> para continuar`. Do not persist
before the gate; do not include later-phase content before its gate.

## Component inclusion and promotion rules (MANDATORY)

Every new component must be classified into one of three levels before it is drawn:

| Level | What it contains | Examples | Figma placement |
|---|---|---|---|
| Design system | Generic reusable components | `Button`, `Input`, `Badge` | `01 Primitives` as `Primitive/<Name>` |
| Patterns | Reusable compositions built from primitives or other patterns | `SearchableTable`, `FilterBar` | `02 Patterns` as `Composite/<Name>` |
| Page-specific | Components exclusive to one feature or view | `EmployeeSummary`, `MonthlyHoursChart` | On the owning screen surface page (in its route/tab `Section`); never on the library pages |

Rules:

- Start **Page-specific**. A component is added to the library (`01 Primitives` or `02 Patterns`) only when **all three** promotion criteria hold:
  1. **Reuse**: it appears (or is planned to appear) in more than one page or feature.
  2. **Consistency**: it is important that it has exactly the same behavior and appearance across the whole application.
  3. **Independence**: it makes sense as an autonomous element without depending on the context of a specific page.
- If any criterion fails, keep it page-specific inside the screen that owns it. Do not promote one-off decorations, page-specific data shapes or single-use layout wrappers.
- Choose the destination level:
  - generic, standalone reusable element → **Design system** (`Primitive/<Name>` on `01 Primitives`);
  - composition of primitives/patterns reused across views → **Patterns** (`Composite/<Name>` on `02 Patterns`).
- A page-specific component may use library primitives and patterns, but the library never references it and it is never copied into the library as a template.
- Promotion process: move (preferred — moving within the same Figma file preserves the master `node_id` and existing instances) the component to the target library page with variable-only bindings, variants and a `description`; re-export `figma/library.snapshot.json`; regenerate `design-system.yaml`; replace local duplicates in all affected screens with instances of the promoted component. Never keep two copies.
- Never leave `Primitive/*` or `Composite/*` masters outside `01 Primitives` / `02 Patterns` (components placed on other pages are invisible to `library.snapshot.json` and `design-system.yaml`). Deduplicate overlapping masters by swapping instances (`swapComponent`) to the kept master before removing the duplicate.
- Component names keep the tier prefix: `Primitive/<Name>` for Design system components, `Composite/<Name>` for Patterns, and a unique page-owned name (e.g. `EmployeeSummary`) for Page-specific components.

## Phase A — Design System (Figma library)

1. Load constraints: Supplementary Specification (a11y, branding),
   Vision, existing `design-system.yaml` (read-only reference), and the config
   file keys.
2. `create_session` on `library_file_key` (create it with `create_new_file` only
   if it does not exist) → `get_libraries` / `search_design_system`.
3. Library page layout (mandatory):
   - `00 Foundations`: token documentation, breakpoints, accessibility rules;
   - `01 Primitives`: `Primitive/<Name>` — only variables and icons, never
     composite instances;
   - `02 Patterns`: `Composite/<Name>` — variables + primitive instances
     (and other composites without cycles).
4. Create or update variables only with `use_figma`. Collections: `ds-color`,
   `ds-typography`, `ds-spacing`, `ds-radius`, `ds-elevation`, `ds-breakpoints`.
   Variables are kebab-case (`primary`, `primary-container`, `space-xs` not
   needed — collection prefix is enough).
5. Component sets get variants for meaningful states (default, hover, focus,
   disabled, loading, invalid, error, success). No raw hex, no detached values.
6. Export the token snapshot with a read-only `use_figma` query over the
   variable collections and write `figma/tokens.figma.json` (`source_of_truth:
   figma`, `file_key`, `collections[].variables[]` with name/type/value).
7. Export the library snapshot with a read-only `use_figma` query and write
   `figma/library.snapshot.json`: `pages`, `foundations` (`{heading, text}` for
   every text in the `00 Foundations` frame; headings marked with the heading
   font style), and `components` (one entry per top-level component/component
   set on `01 Primitives` / `02 Patterns`: name, page, tier, kind, variants,
   uses, description). Never write this file by hand.
8. Generate `design-system.yaml` from both snapshots with
   `python .agents/scripts/ui_figma.py design-system --ui-root "<...>/03 Design/UI"`.
   The generator writes the marker, `source_of_truth: figma`, `source_hash`,
   tokens, `typography`, `spacing`, `radius`, `elevation`, `breakpoints`,
   `componentRules` (tiers + every component with variants/uses/description),
   `responsiveRules`, `accessibilityRules` and `foundations` sections from Figma
   data only. Never hand-edit the YAML.
9. Run `python .agents/scripts/figma_tokens.py validate --ui-root "<...>/03 Design/UI"`.
10. Stop and request `OK 5.SYSTEM`, then persist the snapshots.

## Phase B — State inventory and state visuals (Figma screens)

### B.1 State inventory before pixels

Read the use case, SSDs, Operation Contracts and Glossary. Derive the
significant states and transitions first (draft Interaction Spec mental model):
`base`, `editing`, `loading`, `validation_error`, `server_error`, `success`,
`empty`, `loaded`, `other`, plus responsive states when behavior changes. Every
`state_id` must be reachable from a system operation/transition or explicitly
justified. Never design states that the requirements do not describe.

### B.2 Build or update frames in Figma

1. `create_session` on `screens_file_key`; `get_libraries` confirms the library
   is subscribed (or already present in the same file);
   `search_design_system` finds the components to reuse.
2. Work on the owning **surface page** (route, shell or profile tab page, e.g.
   `10 Registro de Jornada` or `12 Perfil del Empleado`) in the screens file,
   inside the `Section` that groups its `view_id` / audience mode / dialog
   (`Section.name` equals the exact `view_id` string so `view_id` is read
   unambiguously from the frame's section). Frame naming: `<view_id> / <state_id>`.
   Do not create `UCxx` screen pages or
   prefix frame names with `UCxx`.
3. Put state metadata in `figma.snapshot.json` (canonical structured form) and,
   for human readers in Figma, in the owning `Section` header/annotation label
   **outside the rendered frame** (so metadata never pollutes `component_states`
   or renders). Do not rely on `setPluginData` if the Figma MCP `use_figma` runtime
   forbids it. Metadata keys:
   `use_case` (owning UC id `UCxx` for local manifest packaging), `related_use_cases`
   (optional list of other UCs sharing the surface), `state_id`, `state_type`,
   `intent`, `source_transitions`, `layout_notes`, `token_expectations`,
   `accessibility_notes`, `delta_from_base`.
4. Compose every frame from library instances only; bind every color,
   typography, spacing, radius and elevation to variables. Layer naming:
   - every layer that maps to a `component_states.id` is named exactly with that
     snake_case id and gets a `node_id` (prefer preserving existing approved
     `component_states.id` values so `data-testid` markers and tests stay stable);
   - never emit generic placeholder layers (`screen`, unmapped `Div`s) just to
     fill manifest or mapping tables;
   - `role`, `visible`, `enabled`, `status`, optional `message` and `focused`
     are stored as layer metadata.
5. Reorganize by **moving** approved frames (`appendChild` to the target page or
   `Section` in the same file), never recreating them: moving preserves frame and
   layer `node_id` values. Recreating a frame orphans manifest and Vaadin Mapping
   `Figma node` references and requires full snapshot + mapping re-sync.
   `state_id` must be unique **within its `use_case`** across all its snapshots
   (prefix by audience/mode, e.g. `admin_*` / `self_*`, when views would collide).
6. Existing screens can be seeded with `generate_figma_design` (live page
   capture) or `html_to_figma` (legacy mocks); once imported, convert layers to
   library instances, rename them to their `component_states.id` and replace
   hardcoded values with variables.
7. Show `get_screenshot` of each created state to the user. Iterate on visual
   feedback in Figma (user refines visuals directly). Repeat until approval.

### B.3 On `OK 5.VISUAL`: export snapshots and build artifacts

For each state, after approval:

1. `download_assets` → save the frame render as
   `screens/<UC label> - <state>/figma.png`.
2. `get_metadata` → save `figma.metadata.xml`.
3. `get_variable_defs` → save `figma.variables.json` (optional if none).
4. Optional reference: `get_design_context` → save `figma.context.md`. It is
   **reference only** (React/HTML/Tailwind is not an implementation contract).
5. Write `figma.snapshot.json`:

```json
{
  "source_of_truth": "figma",
  "use_case": "UC17",
  "use_case_name": "UC17 Gestionar Control Horario del Empleado",
  "view_id": "employee_worktime_control",
  "state_id": "base",
  "state_type": "base",
  "frame_name": "employee_worktime_control / base",
  "node_id": "10:1",
  "file_key": "<screens file key>",
  "intent": "short human description",
  "source_transitions": ["transition_id"],
  "delta_from_base": [],
  "layout_notes": ["..."],
  "token_expectations": ["..."],
  "accessibility_notes": ["..."],
  "variables_used": ["ds-color/primary"],
  "layers": [
    {"id": "page_header", "node_id": "10:2", "name": "page_header",
     "role": "display", "component": "Composite/EmployeeProfileShell",
     "tier": "composite", "visible": true, "enabled": true,
     "status": "default", "message": ""}
  ],
  "raw": {"render": "figma.png", "metadata": "figma.metadata.xml",
          "variables": "figma.variables.json", "context": "figma.context.md"}
}
```

6. Run:
   - `python .agents/scripts/ui_figma.py build --ui-root "<...>/03 Design/UI" --use-case UCxx`
     (writes `_figma-manifest.json` and the generated Visual Spec YAMLs);
   - `python .agents/scripts/ui_figma.py validate --ui-root "<...>/03 Design/UI"`.

The build fails on unknown variables, duplicate layer ids, missing renders or
missing metadata. Re-syncing after any change is mandatory: node ids, layer
names, variable bindings, renders and generated specs are hash-bound.

Local packaging invariants (enforced by `ui_figma.py` and `validate_step.py`):
`ui_figma.py` groups snapshots by `use_case` (never by Figma page) and writes
**one `_figma-manifest.json` per `use_case`** with `state_id` unique per UC; each
generated Visual Spec YAML keeps its own snapshot's `view_id`. `validate_step.py`
compares each UC's Vaadin Mapping against **all** `(state_id, component_states.id)`
pairs of that UC's v2 Visual Specs (no missing or extra pairs), so keep **one
Vaadin Mapping file per UC** even when a page hosts several UCs.

## Phase C — Interaction Spec (local, behavior truth)

Same schema as v1 (`view_id`, `use_case`, `states`,
`interactive_elements`, `transitions`). Rules:

- `states` lists every approved `state_id` of that view; every `enter_state` must
  exist in the manifest (and therefore have a frame). For a UC with several
  Interaction Spec files (e.g. Admin / Self / Dialog views), the union of their
  `states` equals the manifest `states` for that `use_case` (with unique
  `state_id`s).
- Every transition traces to an SSD system operation and Operation Contract when
  applicable; local validation transitions have `ui_immediate`.
- The Figma frames materialize declared states; if visual design reveals a new
  state, add it to the Interaction Spec with its transition first, then sync the
  frame through Phase B.
- Stop and request `OK 5.INTERACTION`, then persist.
- Optional: publish a read-only FigJam state diagram with `generate_diagram`
  from the Interaction Spec; never treat it as an editable source.

## Phase D — Vaadin Mapping (local implementation contract)

1. Load the Design System snapshot, manifest, generated Visual Specs, approved
   Interaction Spec and Vaadin 25 docs as in v1.
2. `get_code_connect_map` / `get_context_for_code_connect` for the mapped
   components; add Code Connect mappings only where a real code counterpart
   exists (primitive → Vaadin/CSS primitive; composite → wrapper/shared pattern).
3. `Implementation Non-Negotiables` table columns (mandatory):
   `State | Component state | Figma node | DOM marker | Mock | Vaadin component`.
   Every `(state, component_states.id)` pair appears once; `Figma node` must
   equal the node id in `_figma-manifest.json`; default DOM marker is
   `data-testid="<component_id>"` unless an existing stable marker is kept.
4. Map tokens to `--ds-*` generated from `tokens.figma.json` (14B runs
   `figma_tokens.py css --out <file>`); do not hardcode hex in view CSS.
5. State rendering, transitions, Binder, accessibility, class structure and
   forbidden substitutions follow v1 guidance. `get_design_context` values are
   reference for measurements; they never replace the Vaadin mapping.
6. Run `validate_step.py --step 5 --file "<UC mapping>"` green, then request
   `OK 5.VAADIN` and persist. Final `OK 5` after all subgates.

## Validation commands

```powershell
$ui = "openspec/artifacts/<domain>/03 Design/UI"
python .agents/scripts/figma_tokens.py validate --ui-root $ui
python .agents/scripts/ui_figma.py design-system --ui-root $ui
python .agents/scripts/ui_figma.py validate --ui-root $ui
python .agents/scripts/validate_step.py --step 5 --file "<mapping>"
```

## Anti-patterns

- Hand-editing `design-system.yaml`, generated Visual Specs, manifests or
  snapshots instead of changing Figma and re-syncing.
- Keeping a second editable Design System or Visual Specs source in openspec.
- Designing frames before deriving the state inventory from SSD/OC.
- Organizing screen pages by use case (`UCxx`) instead of route/shell/tab surface,
  or recreating approved frames to move them (breaking `node_id` bindings).
- Synthetic `screen`/generic `Div` layers in snapshots to satisfy mapping checks
  instead of real `component_states` layers.
- Hardcoded colors/typography/spacing in frames or components; primitives that
  embed composites.
- Using `get_design_context` React/HTML/Tailwind as the implementation contract.
- Requiring `html_mock` or using screenshots as primary truth in v2.
- Renaming/recreating frames without re-running the sync (stale node ids).
- Approving a mapping without a `Figma node` per row or with mismatched node ids.
- Treating Figma as the source of behavior; Interactions come from SSD/OC.
