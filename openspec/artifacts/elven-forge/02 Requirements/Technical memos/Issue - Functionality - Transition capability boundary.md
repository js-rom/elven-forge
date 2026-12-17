# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Transition capability boundary. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Functionality
- **Issue Title:** Transition capability boundary

## Solution Summary

Transition is declared as a phase with an explicit capability boundary: v1 has no transition
manifest or step contracts, so `startTransition(domain)` returns `transitionNotAvailable(phase)`
without offering a DeliveryStep or creating an Approval, DeliveryRecord or JournalEntry. Once a
manifest and contracts exist, each delivery step (deployment, migration, training, stabilization)
requires its own approval and evidence before a DeliveryRecord states what was delivered.

## Factors

- The transition phase has no manifest, step contracts or gates in v1 (EP-005).
- Delivery steps span deployment, migration, training and stabilization and each needs approval and evidence.
- Inventing placeholder transition steps would make the phase map dishonest and confuse consumers.

## Solution

`startTransition(domain)` checks the transition manifest first. With no manifest or contracts it
returns `transitionNotAvailable(phase)` and leaves Transition, DeliveryStep, DeliveryRecord,
Approval, Artifact and JournalEntry untouched. In the planned path, `verifyDeliveryStep` records
evidence per step and `closeTransition` records the DeliveryRecord only after every delivery step
has its Approval and Evidence and the iteration closes in the Ledger. Behavior is constrained by
I42 and I43 and implemented by AD-020 from Decision E5-1; EP-005 keeps manifests and contracts TBD.

## Motivation

Construction and transition are declared phases that cannot be executed without manifests. Treating
the absence as an explicit boundary keeps UC05 a truthful slice with TBD and makes the transition
requirements ready for EP-005 without inventing behavior.

## Unresolved Issues

- Transition manifests, step contracts, gates and iteration verification are EP-005.
- Delivery evidence automation and rollback semantics were not defined in E5.

## Alternatives Considered

- Inventing placeholder transition steps and gates: rejected because it creates false capability.
- Treating transition as elaboration with renamed steps: rejected because it hides the missing manifest.
- Recording delivery without per-step approval and evidence: rejected because it breaks I43.
