# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Consultable approval evidence. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Reliability
- **Issue Title:** Consultable approval evidence

## Solution Summary

Audit can query why the work is in its current state through a consultable record, not a
memory reconstruction: `getApprovalEvidence()` returns approved steps with phase, step,
canonical token, date and related journal decisions. A missing journal index is rebuilt or
read from the directory; querying never mutates approvals, journal or state.

## Factors

- Approvals record phase, step, canonical token and date; journal decisions must relate to them.
- The response must be a consultable record derived from stored approvals and journal, not agent memory.
- Derived journal indexes may be missing and must not block the query.

## Solution

`getApprovalEvidence()` reads approvals and journal decisions for the active domain through
`ApprovalRegistry`/`ApprovalRecord` and `JournalIndex`. If `JournalIndex` is absent it is
rebuilt or the journal directory is read. It returns `approvalEvidence(approvals,
journalEntries)` with each approval exposing phase, step, canonical token and date plus the
related journal decisions; a domain without approvals returns empty approvals with the
available journal decisions. The query is read-only and leaves state, approvals, journal
and artifacts untouched. Behavior is constrained by I5, I13, I14, I35 and I48 and
implemented by AD-024 from Decision E6-2; VP-009 records the read-only projection and
EP-012 defers executable query/report tooling.

## Motivation

Audit must justify the state of the work from persisted evidence. Reconstructing approvals
from memory or requiring a prebuilt index would make the answer unreliable or unavailable
exactly when an auditor asks.

## Unresolved Issues

- Executable approval-evidence query/report tooling beyond the orchestrator procedure is EP-012.
- Approval evidence presentation/export formats are adapter concerns not fixed in E6.

## Alternatives Considered

- Reconstructing approvals from agent memory or conversation history: rejected because the answer must be a consultable record from storage.
- Blocking when the journal index is missing: rejected because the derived index can be rebuilt or read from the directory (I35).
- Writing an audit cache into the domain: rejected because querying must not mutate state.
