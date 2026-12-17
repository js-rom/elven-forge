# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Slice-to-full upgrade preserving contracts. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Supportability
- **Issue Title:** Slice-to-full upgrade preserving contracts

## Solution Summary

Existing slice use cases (UC10, UC03, UC01, UC04, UC15, UC05) are elevated to full in E6
by adding DSDs, class/architecture traceability and UCRs while preserving their original
SSD, Operation Contract identifiers and postconditions. TBD markers for capabilities still
dependent on EP-005 (UC04 construction and UC05 transition) remain explicit; closed
iterations are not reopened. All 18 UCs reach full documentation without changing existing
contracts.

## Factors

- Six slices already own SSD and Operation Contracts from E1-E5; reopening or rewording them would invalidate closed history.
- UC04 and UC05 still lack construction/transition manifests by EP-005, so their full design and UCRs must keep TBD markers.
- The cumulative average must not count the same UC twice when upgrades join E6.

## Solution

For each upgraded slice, E6 creates scenario DSDs mapped to the existing SSD scenarios,
adds UCRs with embedded SVG design views referencing the existing Operation Contracts and
postconditions, and updates the E6 transition map/architecture while leaving the original
SSD and contract files unchanged. UC04/UC05 DSDs and UCRs carry explicit TBD markers for
the EP-005-dependent paths. In the E6 ledger the six upgrades are classified as full
delivery for coverage but marked `counts_for_average: false`, so only the two new UCs
(UC17, UC18) count in the cumulative average. Behavior is constrained by I8, I42, I43 and
the existing slice contracts and is implemented by AD-025 from Decision E6-3.

## Motivation

Slices were accepted while their manifests or supporting design were incomplete. Making
all 18 UCs full gives uniform design and realization traceability before phase closure
without rewriting the contracts already audited in prior iterations.

## Unresolved Issues

- Construction and transition manifests and step contracts remain EP-005; UC04/UC05 keep TBDs.
- Slice-to-full upgrade tooling (automated DSD/UCR generation) is not introduced in E6.

## Alternatives Considered

- Reopening closed slice iterations and editing their contracts: rejected because closed iterations are never reopened (I8) and existing contract identifiers must remain stable.
- Dropping TBD markers in UC04/UC05 to claim a clean full status: rejected because it would invent behavior not defined by EP-005.
- Counting upgrades again in the cumulative average: rejected because it would double-count the same UCs and distort calibration.
