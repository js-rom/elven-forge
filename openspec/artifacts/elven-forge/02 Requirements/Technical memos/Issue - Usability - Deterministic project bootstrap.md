# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Deterministic project bootstrap. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Usability
- **Issue Title:** Deterministic project bootstrap

## Solution Summary

`startProject` registers one Domain entry in the Router with its config path, copies the method seed
for the detected stack and initializes the domain state (phase inception, iteration I1, in_progress)
before returning the first step. A duplicate domain or an undetected stack rejects with no router, seed
or state changes.

## Factors

- A new project must start from a coherent seed and state before any step is offered.
- The router must keep one entry per domain so later resolution is unambiguous.
- Stack detection depends on repository contents and can fail on unknown layouts.
- Bootstrap failures must not leave a half-created domain.

## Solution

Project start detects the stack, copies the seed from the active schema, validates that no router entry
exists for the domain, initializes state and resolves the first pending step before returning
`projectInitialized(domain, stack, currentStep)`. Rejections return `domainAlreadyRegistered` or
`stackUndetected` without side effects. The behavior is constrained by I26, I27 and I29 and implemented
by AD-013, reusing AD-001 for router-based location.

## Motivation

The first minutes of a project set trust in the method. Deterministic bootstrap with explicit rejection
prevents duplicate domains, missing state and ad-hoc resolution from the first step onward.

## Unresolved Issues

- Stack detection profiles for additional repositories and CLIs are tracked in EP-008.
- Router structural validation remains EP-007.

## Alternatives Considered

- Lazy state initialization on the first approved step: rejected because the first step cannot be offered safely.
- Register the domain before validating stack and config: rejected because failures would leave partial state.
- Allow duplicate router entries: rejected because resolution would become ambiguous.
