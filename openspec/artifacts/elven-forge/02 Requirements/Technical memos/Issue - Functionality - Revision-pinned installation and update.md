# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Revision-pinned installation and update. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Functionality
- **Issue Title:** Revision-pinned installation and update

## Solution Summary

Install and update use a git submodule pinned to a MethodRevision. Install fixes an Installation to
that revision and brings method and execution in the same revision; update moves to the new revision
without rewriting existing domain artifacts; verification reports a match or an explicit mismatch
between installed and declared revisions.

## Factors

- Each consumer project pins a specific method revision while the method evolves independently.
- Updating must not rewrite the consumer's domain artifacts.
- Installed and declared revisions can drift and must be reported, not silently resolved.

## Solution

An Installation records the submodule path, installedRevision and status, and references one
MethodRevision (id and version). `installFramework(revision)` creates the Installation fixed to that
MethodRevision, makes the seed mirror and execution available in the same revision and preserves
existing domain artifacts. `updateFramework(revision)` moves installedRevision to the new
MethodRevision without rewriting artifacts. `verifyInstallation()` compares installedRevision with
the revision declared by the method and returns `installationConsistent(revision)` or
`installationMismatch(installedRevision, declaredRevision)` without falling back to another revision.
Behavior is constrained by I21, I40 and I41 and implemented by AD-019 from Decision E4-3.

## Motivation

Adoption is the path to real use: a broken or ambiguous installation stops the product. Pinning a
submodule revision keeps method and execution in lockstep, preserves consumer artifacts across
updates and makes installed-versus-declared consistency easy to audit.

## Unresolved Issues

- Install/update commands and release/version governance are deferred to EP-010.
- The method lives in git submodules by convention; packaging is out of scope.

## Alternatives Considered

- Rewrite domain artifacts on update: rejected because it risks consumer history.
- Silently fall back to a nearby or latest revision: rejected because installed and declared must match or be reported.
- Copy the method as loose files without revision pin: rejected because it loses reproducibility.
