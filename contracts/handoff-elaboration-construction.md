# Handoff — Elaboration to Construction

Elaboration ends with `status: completed`, a baselined architecture and the fully dressed requirements for the remaining scope. Construction inherits them; it does not recreate them.

## What construction inherits

- `Vision and Business Case` (living document).
- `Use Case Model`, `Use Case brief` and the fully dressed use cases for the scope to build.
- `Requirements Ranking`, `Supplementary Specification` and `Glossary`.
- Domain baseline: `Domain Model`, `Domain Semantics`, `Domain Invariants`.
- Architecture baseline: `Architectural Analysis`, `Architectural Decisions`, `Architectural Analysis History`, `Logical View` diagrams, `Data Model` / `JPA Mapping` (when applicable), `SW Architecture Document`, `Design Decisions`, `Process Views`, `Architecture Delta`, `Technical Memo`.
- UI baseline when applicable: `Design System`, `Visual Specs`, `Interaction Spec`, `UI Technology Mapping`.
- Test and quality configuration from the domain config (test commands, quality policy, mutation, tailoring).
- `Environment Setup`, `Flow Audit Ledger` / `Flow Audit Report` and journal tail.

## What construction must do at start

1. Read the router, the domain state and the journal tail.
2. Read the inherited artifacts from the paths in `state.yaml`; do not copy their content.
3. Switch state to `phase: construction`, `iteration: C1`, `status: in_progress`, and the C1 pending steps. Keep artifact ids, statuses and `created_at_step`.
4. Create the C1 `Construction Iteration Plan` (step 1): one fully dressed use case (`S1`) plus one deployment/environment task (`D1`) from the `Deployment Backlog` (create the backlog from its template if it does not exist).
5. Design the selected use case inside the iteration (steps 2–13) as a delta over the architecture baseline, master-only. Do not repeat vision or use case discovery.
6. If the selected use case is not fully dressed, stop and route back to elaboration for fully dressed completion instead of inventing requirements.

## Invariants

- Never create a second domain for the same project.
- Never rename or renumber use cases, contract ids, `AD-##`, `D##`, `I..`, `VP-##` or `EP-##`.
- Never reset artifact statuses to `not_started`.
- New artifacts go to master paths, never to iteration folders; iteration-scoped artifacts follow the schema placeholders.
- History goes to `journal/C1/` (and later iterations), not to `state.yaml`.
- Construction prepares deployment; it never deploys to production or runs production data migrations.

## Evidence

- List of inherited artifacts with their status.
- New state snapshot (`phase: construction`, `iteration: C1`).
- Journal record for the transition.
