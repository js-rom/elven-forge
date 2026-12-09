# Process View Instructions

## Purpose

Own one runtime flow per file under `Process Views/`, with its PlantUML diagram. The architecture
document links these files instead of embedding the diagrams, so each flow has a single owner and
can evolve without touching the 4+1 document.

## Required Inputs
- The use case, its SSD/Operation Contracts and the relevant `D##` decisions.
- The current architecture overview and package diagram.

## Artifact Boundaries (MUST)

| Owns | MUST NOT contain |
| :--- | :--- |
| One flow: participants, messages, alternatives and outcome | Decisions or their rationale |
| Its PlantUML diagram | Other flows |
| Notes tying the flow to `I##` rules | Current-state summaries of the whole system |

## Path and Naming (MUST)
- One file per flow: `03 Design/Architecture/Process Views/<Name>.md`.
- Title: `# <Name> Process View`.
- File name uses the scenario or use case, not the iteration.

## Mandatory Workflow (Pair Programming)
1. Create the file with the title, purpose, diagram and notes.
2. Move the diagram verbatim from the source artifact; do not redraw it.
3. Link the file from section 4.4 of the architecture document.
4. Ask/record navigator feedback before closing the step.

### Execution Mode (MANDATORY)
- Agent role: Driver.
- User role: Navigator.

## Writing Rules (MUST / MUST NOT)
- MUST keep exactly one ````plantuml` block per file.
- MUST keep subsections at `##` with no numeric prefixes.
- MUST reference business rules by id (`I##`), not by restating them.
- MUST NOT duplicate the diagram in the architecture document or a delta.
- MUST NOT edit a flow's diagram from a later iteration without recording the change in the delta.

## Output Contract (MUST)
- `Purpose`, `Diagram`, `Notes`.
- Links to the architecture document and the decision registry.

## Validation Checklist (MUST run before finish)
1. Is the title `<Name> Process View`?
2. Is there exactly one PlantUML diagram?
3. Is the flow linked from section 4.4?
4. Are the cited rules resolved by id?
