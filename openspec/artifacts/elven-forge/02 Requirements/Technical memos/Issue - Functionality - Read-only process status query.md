# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Read-only process status query. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Functionality
- **Issue Title:** Read-only process status query

## Solution Summary

The technical lead can inspect the active process status without interrupting work:
`inspectProcessStatus()` returns the active domain, phase, iteration, active step, pending
steps and pending artifacts derived from existing state records. With several active
domains the active one is distinguished from the others, and an ambiguous active domain
returns `activeDomainRequired(registeredDomains)` without selecting one.

## Factors

- Status must answer where the work is: phase, iteration, active step, pending steps and pending artifacts.
- With several registered domains the active one must be distinguished without changing selection or reading foreign state.
- Status is a derived view; duplicating it in state would risk drift.

## Solution

`inspectProcessStatus()` reads `StateDocument`, `Step`/`FlowManifest` and artifact records
for the resolved active domain and returns `processStatus(activeDomain, phase, iteration,
activeStep, pendingSteps, pendingArtifacts)`. When several domains are registered it lists
the others without reading or mutating them; when no active domain can be resolved it
returns `activeDomainRequired(registeredDomains)`. The query never writes state, journal,
approvals or artifacts. Behavior is constrained by I25, I30 and I47 and implemented by
AD-023 from Decision E6-1; VP-009 records that status is a read-only projection and
EP-012 defers executable query/report tooling.

## Motivation

A technical lead should not have to interrupt the driver or infer progress from files. A
read-only derived status view gives one reliable answer while preserving the single
ownership of state and domain selection.

## Unresolved Issues

- Executable status query/report tooling beyond the orchestrator procedure is EP-012.
- Status presentation/export formats are adapter concerns not fixed in E6.

## Alternatives Considered

- Storing a duplicate status summary in state: rejected because it can drift and violates the single state ownership.
- Auto-selecting a domain when several are active: rejected because ambiguity must return `activeDomainRequired` (I25).
- Reading other domains' state to enrich the status: rejected because foreign memory must not be read (I32, I47).
