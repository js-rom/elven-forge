# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Early code-quality feedback loop in 14A-14D. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Functionality
- **Issue Title:** Early code-quality feedback loop

## Solution Summary

The agent gets local quality findings during each 14B/14C microcycle instead of
waiting for 14D. `runEarlyQualityCheck(changedPaths)` scopes analysis to changed
lines of test and production files, delegates local file analysis to the official
SonarQube MCP Server bridge with SonarQube for IDE Connected Mode, classifies
findings and blocks progression for any new non-allowlisted BUG, VULNERABILITY,
SECURITY_HOTSPOT or CODE_SMELL regardless of severity. The final server quality
gate remains mandatory at 14B and 14D.

## Factors

- Early findings must cover both tests and production code of the current microcycle.
- Legacy findings on untouched lines must not block the iteration.
- A local bridge outage must be recorded as skipped/warning, never as a pass.
- Early iteration feedback must not duplicate state or replace the final server gate.

## Solution

`runEarlyQualityCheck(changedPaths)` collects changed lines (`collectChangedLines`),
reads the active `QualityPolicy` and calls local analysis through `requestLocalAnalysis`
(AD-026). It returns `earlyQualityFindings(findings)` only for the changed scope; the
agent corrects any blocking finding and repeats the check before moving to the next
microcycle. Under blocking policy all four finding types block regardless of severity
(AD-027, I50); exact allowlist entries are the only exception and require rationale,
approver and date. Local analysis is read-only and never replaces the authoritative
server gate at 14B/14D (AD-028, I51). The host binding and MCP startup live as local
configuration with no secrets committed; unavailable IDE port or missing MCP records
`bridgeUnavailable` and keeps the final gate mandatory.

## Motivation

Correcting issues while the change is small reduces rework and avoids discovering
quality debt only at 14D. Local Sonar analysis uses the same rules and profile as the
server while preserving the final gate as the objective closure signal.

## Unresolved Issues

- Automatic OpenCode hook after every edit and IDE port discovery remain EP-013.
- SonarQube Cloud and Vortex analysis are out of scope for the Community local target.

## Alternatives Considered

- Waiting for 14D server analysis: rejected because feedback arrives too late.
- Parsing the VS Code Problems panel: rejected because it is brittle and not a stable agent API.
- Letting local findings replace the final gate: rejected because local analysis does not compute quality gate, coverage or duplication.
- Blocking legacy debt on untouched lines: rejected because it would penalize pre-existing code outside the iteration slice.
