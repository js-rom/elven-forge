# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-09 | Approval-to-artifact binding in batch mode. | js-rom |

## References

[Suplementary Specification](../../02%20Requirements/suplementary-specification.md)

## Issue

- **Quality Attribute:** Maintainability
- **Issue Title:** Approval to artifact binding in batch mode

## Solution Summary

In batch mode the approval cannot bind to an artifact hash, because nothing is written yet. The gap is closed at the persistence step: the batch records an aggregate hash of what it wrote, so the audit trail links the approved content to the persisted content.

## Factors

- Inception persists once, at step 10; elaboration persists per step.
- Auditors need to know that what was approved is what was stored.
- The current `approvals` entry allows `draft_hash` to be null in batch mode.

## Solution

Keep `draft_hash: null` for batch approvals and add, on the persistence entry, a `persisted_hash` computed as the hash of the ordered list of per-artifact hashes. The journal note for the batch carries the same value. Any later change to a persisted artifact breaks the equality, which is the signal an auditor needs.

## Motivation

Changing inception to persist per step would remove the gap but would also duplicate the per-step machinery and lose the reviewed-batch property. An aggregate hash is a smaller change with the same audit value.

## Unresolved Issues

- Whether the aggregate hash belongs to the step-10 entry or to a new entry per artifact.
- Whether elaboration should adopt the same aggregate for its iteration close.

## Alternatives Considered

- Per-artifact hash at approval time: rejected, no artifact exists yet in batch mode.
- Leave it null: rejected, the audit trail would not distinguish approved from persisted content.
