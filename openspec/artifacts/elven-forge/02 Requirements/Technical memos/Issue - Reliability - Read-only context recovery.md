# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Read-only context recovery. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Reliability
- **Issue Title:** Read-only context recovery

## Solution Summary

Recover the working context in a fixed read-only order: resolve the active Domain through the
router and session binding, read its state, read the latest two journal entries (or all when fewer
exist) and return the active step, pending and approved steps, latest approvals and entries. A
missing journal index is rebuilt or read from the journal directory; the artifact index is optional.

## Factors

- Work must survive compaction or a new session without reconstructing history by hand.
- Derived indexes can be absent or stale, while state and journal are the sources of truth.
- Several active domains make silent selection or fallback a cross-domain risk.

## Solution

Recovery resolves the active domain first; an ambiguous active domain returns
`activeDomainRequired(registeredDomains)` and an unknown session pin returns
`unknownSessionBinding(sessionId)` without reading any domain memory. For a resolved domain,
recovery reads `state.yaml` and the last two journal entries (`journal/{iteration}/index.json` and
records, or the directory when the index is missing). `ArtifactIndex` remains optional and is
regenerated only if a step needs it. The operation never modifies state, approvals, artifacts or
journal. The behavior is constrained by I13, I14, I25 and I32 to I35 and implemented by AD-015 with
VP-006 from Decision E3-2.

## Motivation

Recovery correctness decides whether work survives a session boundary. A fixed read order gives the
navigator and agent a reproducible resume point, keeps derived data disposable, and prevents a
missing cache or an ambiguous domain from corrupting or blocking work.

## Unresolved Issues

- Executable recovery helper and output shape are deferred to EP-009.
- Session binding cleanup for stale files is not defined.
- State structural validation (EP-003) and router structural validation (EP-007) remain open.

## Alternatives Considered

- Store a recovery report in state: rejected because state must not accumulate history (I13).
- Require `artifact-index.json` for recovery: rejected because the index is derived and optional.
- Fall back to another domain on an unknown session pin: rejected because it hides configuration errors.
- Auto-select the only active domain when several are active: rejected because ambiguous resolution must fail loudly.
