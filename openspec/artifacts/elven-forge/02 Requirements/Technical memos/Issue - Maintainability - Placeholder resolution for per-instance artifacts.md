# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-15 | Placeholder resolution for per-instance artifacts (AD-002). | js-rom |

## References

- [Supplementary Specification](../supplementary-specification.md)
- [Architectural Decisions](../Architectural%20Analysis/Architectural%20Decisions.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)

## Issue

- **Quality Attribute:** Maintainability
- **Issue Title:** Placeholder resolution for per-instance artifacts

## Solution Summary

The artifact path is derived from the active schema plus placeholders. `validate_step.resolve_path`
expands `{{#}}` and `{{Iteration}}`; when any other placeholder remains (`{{use-case.name}}`,
`{{scenario.#}}`, `{{FURPS+ category}}`, `{{issue.name}}`, `{{fully.qualified.package}}`) the path is
reported unresolvable and an explicit file (`--file`, `explicitFile`) is required. No path is invented.

## Factors

- Per-instance artifacts (use case briefs, fully dressed, SSDs, operation contracts, memos, diagrams)
  produce one file per use case, scenario, issue or package.
- The state records a single pattern path per artifact id, not one entry per instance.
- The state path is authoritative for resolution and can differ from the schema.

## Solution

Keep the schema and state pattern paths unchanged. Resolution returns "unresolvable" as soon as a
placeholder lacks a value; the caller supplies the concrete file. Validation and persistence accept an
explicit file for that artifact. The naming convention stays visible in the pattern and in the
Traceability notes of the affected artifacts.

## Motivation

Guessing placeholder values from the directory or from artifact names would hide mistakes; requiring an
explicit file is predictable and works with the current state model. It also keeps this change out of
the critical path: every existing artifact validates today with the explicit file.

## Unresolved Issues

- EP-002: expand the placeholder grammar (use case number, scenario, category, issue, package) so
  per-instance paths resolve from the state without `--file`.
- EP-003: structural validation of the state would catch malformed pattern paths early.

## Alternatives Considered

- Guessing placeholder values by listing the directory: rejected, ambiguous and error prone.
- Hardcoding one state entry per instance file: rejected, breaks the one-artifact-id state model.
- Expanding every placeholder immediately: deferred to EP-002; the explicit file path already works.
