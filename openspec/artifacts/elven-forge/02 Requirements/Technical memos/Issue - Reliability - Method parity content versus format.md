# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Method parity content versus format. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Reliability
- **Issue Title:** Method parity content versus format

## Solution Summary

Parity compares the host schema and flow data with the seed mirror shipped in the submodule and
reports findings by path and kind. Missing files or content differences fail with errors; only EOL
or BOM differences are format warnings and do not block parity.

## Factors

- The project copy and the seed in the submodule can differ by content or only by checkout format.
- Flow map, manifest, contracts and schema ids also need to stay aligned.
- A non-green parity must block closing a method change.

## Solution

`checkParity()` performs a read-only comparison: `compareSchemaMirror()` compares host files with the
seed mirror and `compareFlowParity()` checks FlowMap, FlowManifest, contracts, gates and schema
artifact ids. Each finding carries path and kind (`missing`, `content`, `format`). Missing/content
findings return `parityFailed(errors)`; format-only differences return
`parityPassedWithWarnings(warnings)`; full match returns `parityResult(ok=true, errors=[], warnings=[])`.
Nothing is written during parity. Behavior is constrained by I21, I22 and I36-I39 and implemented by
AD-018 with VP-007 from Decision E4-2.

## Motivation

The method is distributed as a submodule; if the copy in use diverges from the shipped seed, a
consumer silently runs a different method. Separating content from format avoids blocking checkouts
on harmless EOL/BOM differences while keeping real divergence visible and blocking.

## Unresolved Issues

- Parity automation is already in `check_parity.py`; release governance remains EP-010.
- Router/state structural validation remains EP-003 and EP-007.

## Alternatives Considered

- Treat every byte difference as an error: rejected because autocrlf/EOL differences are harmless.
- Ignore flow manifest/contract alignment and compare only schema files: rejected because manifests can drift from schema.
- Fix differences automatically: rejected because parity is a read-only verification.
