# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Strict new-code blocking policy and exact allowlist. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Reliability
- **Issue Title:** Strict quality policy and allowlist

## Solution Summary

Under blocking policy, `QualityGate` blocks any new non-allowlisted `QualityFinding`
of type BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL regardless of severity.
The scope is the iteration's new/changed lines; legacy findings on untouched lines are
reported as debt and never block. A `QualityAllowlistEntry` applies only to its exact
`rule#component:line` with reason, approver and date. The gate is derived read-only and
shared by early and final evaluation.

## Factors

- All four finding types must block, including low-severity code smells.
- Legacy debt on untouched lines must not block.
- Allowlist must be exact, auditable and non-transferable to another line or rule.
- The policy outcome must be deterministic and testable from snapshots.

## Solution

`quality_report.py` under `blocking` policy treats every surviving new finding in the
four classes as a blocking signal; allowlisted false positives or reviewed-safe entries
are excluded only when `rule#component:line` matches exactly (I50). Legacy findings in
untouched lines are outside the scope and reported as debt (I49). `evaluateQualityPolicy`
returns `qualityVerdict(blockedFindings, verdict)` from read-only inputs; neither
findings nor allowlist are mutated (I51). `test_gates.py` covers all four types, low
severities, exact allowlist, legacy exclusion and regressions.

## Motivation

The previous critical-only rule let bugs, vulnerabilities, hotspots and smells of lower
severity accumulate. A strict new-code policy makes the quality signal deterministic
and prevents silent debt while preserving a controlled false-positive path.

## Unresolved Issues

- Per-category severity exceptions, if ever needed, should be added only by an explicit policy decision.
- Allowlist governance and debt IDs remain managed by the orchestrator.

## Alternatives Considered

- Blocking only BLOCKER/CRITICAL bugs and vulnerabilities: rejected because lower severities still accumulate new debt.
- Blanket allowlist per rule or component: rejected because it would hide new findings at other lines.
- Treating code smells as advisory: rejected by navigator decision; all four classes block.
