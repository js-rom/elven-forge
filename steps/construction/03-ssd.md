# Step 3 — System Sequence Diagrams

## Inputs
- `Iteration Plan` with the use case and scenarios in scope (`S1`).
- `Domain Model` delta, `Use Case Model` and the fully dressed use case.
- Existing SSDs from elaboration when the UC was already analysed; active schema instruction/template.

## Output contract
- One SSD per scenario in scope at the schema path for the scenario; update an existing SSD only as an approved revision.
- Actor, system boundary and system operations as messages; no internal objects.
- Operation names follow the use case vocabulary and become the contract names.
- Every main-success step and extension is represented in exactly one scenario.

## Preconditions
- `OK 2` approved.
- Domain Model refined for the iteration and the fully dressed use case loaded.

## Rubric
- One scenario per diagram; no merged flows.
- Every main-success step and every extension maps to a system operation.
- Names are stable and reusable by Operation Contracts and DSDs.
- Existing SSD contracts keep their identifiers unless an approved revision says otherwise.

## Evidence required
- Scenario list and duplicate-name check.
- Updated SSD paths.
- `OK 3` request.

## Anti-patterns
- Including controllers, services or domain objects in an SSD.
- Inventing operations that the use case does not describe.
- Merging two scenarios into one diagram.
- Rewriting an approved SSD silently.
