# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Construction phase capability boundary. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Functionality
- **Issue Title:** Construction phase capability boundary

## Solution Summary

Treat construction as a declared phase with an explicit capability boundary. Because v1 defines no
construction manifest or step contracts, `startConstructionIteration(domain)` returns
`constructionNotAvailable(phase)` without offering a step or creating an Approval, Artifact or
JournalEntry. UC04 contracts keep TBD markers until EP-005 is resolved.

## Factors

- The use case ranking includes UC04, but the implementation explicitly lacks construction manifests.
- Inventing steps or gates would describe a system that does not exist.
- Users and agents need an actionable result rather than a misleading success.

## Solution

The construction phase remains in the domain vocabulary and phase dependency chain, but start is
guarded by the capability check: if no manifest or step contracts are declared, the operation
returns `constructionNotAvailable(phase)` and leaves `Iteration`, `Step`, `Gate`, `Approval`,
`Artifact` and `JournalEntry` untouched. The planned construction flow in UC04 S1 and its contracts
remain marked TBD, while UC04 S2 documents the current rejection. The boundary is captured by AD-016
from Decision E3-3 with invariant I31; EP-005 tracks the future manifest, contracts and gates.

## Motivation

Documenting the capability boundary keeps the recovered architecture honest and prevents false
confidence in a phase that cannot run yet. It also preserves a clear place to extend when
construction manifests exist, without reworking the E3 use case analysis.

## Unresolved Issues

- Construction and transition manifests, step contracts and gates are pending in EP-005.
- UC04 contracts will need a later revision once EP-005 defines the construction steps.

## Alternatives Considered

- Invent placeholder construction steps and gates: rejected because it invents behavior absent from the implementation.
- Reuse elaboration steps under construction names: rejected because the phase and its rules are not defined.
- Omit UC04 from the analysis: rejected because the ranking requires modeling the gap explicitly.
