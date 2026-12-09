# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-09 | Batch persistence atomicity. | js-rom |

## References

[Suplementary Specification](../../02%20Requirements/suplementary-specification.md)

## Issue

- **Quality Attribute:** Reliability
- **Issue Title:** Batch persistence atomicity

## Solution Summary

Persistence is idempotent per artifact, not transactional across the batch: each write is deterministic, state marks only what was written, the journal records the outcome, and repeating the operation only fills the gaps.

## Factors

- Artifacts are files in git; there is no transaction manager.
- A batch can carry several artifacts across disciplines.
- Failures come from permissions, invalid paths or a missing directory.

## Solution

The unit of consistency is the artifact. After the batch, the system compares approved artifacts against persisted ones and reports the difference. Repeating persistence recomputes the same paths and rewrites the same content, so it converges. The journal records what was written and what was skipped, which is what an auditor needs.

## Motivation

A global rollback needs temporary files, backups and a swap that behaves differently on Windows and Linux. Idempotence plus a targeted retry gets the same observable outcome with far less machinery, and it degrades well for a local-first tool.

## Unresolved Issues

- Whether a per-artifact draft hash is needed to detect manual edits between approval and write.
- Whether the incomplete-batch condition should be an error or a warning at phase close.

## Alternatives Considered

- Staging directory then swap: rejected, complexity and platform-specific file semantics.
- Backup and rollback: rejected, double I/O and residue after failure.
