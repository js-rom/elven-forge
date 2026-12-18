# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Construction phase capability boundary. | js-rom |
| C1 implementation | 2026-12-18 | Construction manifest, step contracts, gates, skills and deployability gate implemented; capability boundary superseded by AD-029 and I56; transition remains pending. | js-rom |

## References

- [Supplementary Specification](../supplementary-specification.md)
- [Architectural Decisions](../Architectural%20Analysis/Architectural%20Decisions.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Construction flow](../../../flows/construction.flow.yaml)
- [Construction manifest](../../../flows/construction.checks.json)

## Issue

- **Quality Attribute:** Functionality
- **Issue Title:** Construction phase capability boundary

## Solution Summary

Construction is now an executable phase with its own FlowMap (`flows/construction.flow.yaml`), FlowManifest (`flows/construction.checks.json`), step contracts (`steps/construction/` plus shared contracts in `steps/shared/`), gates, checks, budget and skills (`up-construction`, `deployment-readiness`). Each iteration `C#` designs and verifies one fully dressed use case (`S1`) as a master-only delta over the elaborated architecture baseline plus one mandatory deployment/environment task (`D1`) from the `Deployment Backlog`. The old `constructionNotAvailable(phase)` guard remains only for a phase/domain with no declared manifest or contracts.

## Factors

- Elaboration delivers the architecture baseline and fully dressed use cases; design of the remaining use cases happens inside each construction iteration (UP is iterative, not waterfall).
- The phase needs the same design, ATDD/TDD, verification, ranking, cycle close and history rigour as elaboration, plus a deployment preparation track that does not deploy to production.
- The invariant I31 that declared construction non-executable is superseded and retained as retired; the active constraint is I56.
- Transition manifests and delivery steps remain pending in EP-005.

## Solution

- `flows/construction.flow.yaml` and `flows/construction.checks.json` declare 24 steps (0, 1–13 with 9A/9B, 14A–14D, 15–19) with canonical gates `OK 1..OK 19`, subgates `OK 5.*` and `OK 14B.*`, and preconditions.
- Design steps 2–13 update master artifacts as deltas; `Architecture Delta` and `Architectural Analysis History` accept `C#` iteration prefixes.
- Step 14D executes one bounded task `D-xx` from `06 Deployment/deployment-backlog.md`, verifies it with executed evidence and updates the affected deployment artifacts; step 15 produces `Iteration Verification` with a `Deployability (15)` table requiring every D task `DONE` or approved `DEFERRED`.
- Steps 16–19 refine ranking, close the cycle, maintain `Construction Iterations Ledger/History` and run the flow audit, and close the phase with the handoff to Transition (`contracts/handoff-construction-transition.md`).
- Schema, templates, instructions and the seed mirror include `Deployment Backlog`, `Construction Iterations Ledger`, `Construction Iterations History` and the `Deployability` section; `scripts/gate.py`, `validate_step.py`, `check_parity.py` and `build_docs.py` are phase-aware.
- `gate.py --guard` protects the construction TDD/acceptance/verification steps (`14B`, `14C`, `15`), and the 14B UI subgate rule applies in both phases.

## Motivation

Leaving construction documented as unavailable kept the phase map honest while the framework only shipped inception and elaboration. With the manifest, contracts, schema artifacts, skills, tests and documentation in place, the framework can now run the construction of a project end to end with the same evidence-based gates and prepare a release for transition without inventing steps or deploying during construction.

## Unresolved Issues

- Transition manifests, step contracts, gates and delivery execution remain pending (EP-005).
- Deep UC04 design artifacts from E3/E6 (DSD/UCR diagrams) predate this change and are retained as historical baseline; current behavior is defined by `flows/construction.*`, `steps/construction/`, AD-029 and I56.
- Architecture-baseline changes discovered during construction rely on explicit decisions and `gate.py --revision`; no automated architectural conformance tooling beyond the configured checks is added here.

## Alternatives Considered

- Reuse elaboration steps under construction names without construction-specific verification and deployment preparation: rejected because deployability would not be gated.
- Construction as coding only, without per-iteration design deltas: rejected because it assumes a waterfall design in elaboration.
- Keeping placeholder construction steps and gates: rejected because the flow is now implemented and testable.
- Deploying to production during construction: rejected because delivery belongs to Transition; construction prepares and rehearses.
