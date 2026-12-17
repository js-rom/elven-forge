# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Active step resolution. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Functionality
- **Issue Title:** Active step resolution

## Solution Summary

Resolve the active step from the Domain working state with one rule: `current_step` while it remains
in `pending_steps`, otherwise the first pending step, and `noPendingStep` when `pending_steps` is
empty. Only the resolved step's contract is loaded. The operation is read-only.

## Factors

- Every step depends on knowing which step is active without rereading the whole method.
- A state can retain a `current_step` that was already approved or skipped by tailoring.
- Loading every pending contract would defeat the context-economy goal.

## Solution

The resolver reads `current_step` and `pending_steps` from Domain working memory. If `current_step`
is still pending it is returned; otherwise the first entry of `pending_steps` is returned; an empty
list returns `noPendingStep(phase)`. The returned result is `currentStep(step, contract)` and only
that contract is loaded. Resolution never changes `current_step`, `approved_steps` or approvals.
The behavior is constrained by I6 and I30 and implemented by AD-014 from Decision E3-1.

## Motivation

A single deterministic rule keeps routing explainable across phases and tailorings, bounds token
use to one contract per step, and avoids stale or skipped steps silently driving the workflow.

## Unresolved Issues

- An executable helper for this rule is deferred to EP-009.
- State structural validation remains open in EP-003; malformed state can still be read silently.

## Alternatives Considered

- Separate active-step file: rejected because state already holds the position and a second source can drift.
- Loading all pending contracts and choosing later: rejected because it breaks context economy.
- Mutating `current_step` on every resolution: rejected because resolution is a read and must not change state.
