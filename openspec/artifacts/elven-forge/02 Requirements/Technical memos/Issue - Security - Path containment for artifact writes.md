# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-09 | Path containment for artifact writes. | js-rom |

## References

[Suplementary Specification](../../02%20Requirements/suplementary-specification.md)

## Issue

- **Quality Attribute:** Security
- **Issue Title:** Path containment for artifact writes

## Solution Summary

Every resolved artifact path is normalized and checked to sit under the domain's `artifacts_root` before any write. A path outside it aborts that artifact and is reported; nothing is written outside the domain tree.

## Factors

- `artifacts_root` is free text in the domain config.
- `path` comes from the state, which can diverge from the schema.
- A wrong value silently writes outside the domain and outside the repository.

## Solution

Resolution keeps the five hops it has today (router → domain config → `artifacts_root` → schema path → placeholders). Before writing, the resolved absolute path is compared against the resolved `artifacts_root`; containment is decided on the normalized path, not on the raw text. On failure the artifact is skipped, the batch is reported incomplete, and no state flag changes.

## Motivation

The framework stores artifacts next to source code, and adopters run it on their own repositories. An escaped write is a data-integrity incident, not a cosmetic bug. The check is cheap and local.

## Unresolved Issues

- Whether containment is enforced per artifact or per batch.
- What to do with absolute `artifacts_root` values outside the repository.

## Alternatives Considered

- Trust the schema: rejected, because the state path is authoritative for resolution and can be edited independently.
- Operating-system sandboxing: rejected, not portable across Windows and Linux without dependencies.
