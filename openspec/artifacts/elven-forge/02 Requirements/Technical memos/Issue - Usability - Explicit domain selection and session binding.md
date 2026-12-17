# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Explicit domain selection and session binding. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Usability
- **Issue Title:** Explicit domain selection and session binding

## Solution Summary

Keep one Router entry per Domain with its config path, validate that the config declares an active
Schema before registering, and let a SessionBinding pin at most one active Domain per session.
Several active domains without an explicit selection return `activeDomainRequired`; a pin to an unknown
domain fails with `unknownSessionBinding` without falling back to another domain.

## Factors

- A repository can host several products and parallel sessions.
- Silent selection of a domain would write state, journal and artifacts to the wrong place.
- The router is the single lookup point for domain directory, state and artifacts.
- Sessions need an explicit binding outside the repository to stay isolated.

## Solution

Resolution validates the domain config and active schema, writes one unique router entry and resolves
paths from that entry. Selection follows a precedence chain (flag, `UP_DOMAIN`, session binding, unique
active domain); ambiguity or an unknown pin is an explicit error. Registration with invalid config writes
nothing. The behavior is constrained by I25, I26 and I27 and implemented by AD-011 with VP-005.

## Motivation

Multiple projects in one repository are a first-class use case, and parallel sessions are common in agent
workflows. A loud, explicit selection rule prevents cross-domain contamination and makes every resolution
explainable during audit.

## Unresolved Issues

- Router structural validation for duplicate entries and malformed config is tracked in EP-007.
- Cleanup policy for stale session binding files is not defined.

## Alternatives Considered

- Auto-select the first or only active domain: rejected because it hides ambiguity and can write to the wrong domain.
- One shared active-domain file: rejected because concurrent sessions overwrite each other.
- Fallback from an unknown pin to the unique active domain: rejected because it hides configuration errors.
