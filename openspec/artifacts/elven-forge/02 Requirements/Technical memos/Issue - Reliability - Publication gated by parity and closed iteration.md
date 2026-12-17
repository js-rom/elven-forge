# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Publication gated by parity and closed iteration. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Reliability
- **Issue Title:** Publication gated by parity and closed iteration

## Solution Summary

Publishing a version declares that a coherent, reproducible MethodRevision is ready for third
parties. `publishVersion(tag)` requires green parity and a closed iteration with its ledger/history
evidence; it leaves an immutable tag on the current MethodRevision. Parity errors, an open
iteration or an existing tag reject without creating or rewriting a tag or domain artifacts.

## Factors

- Publishing is a declaration of a coherent reproducible revision, not a file copy.
- Parity between developed and distributed method must be green (I21, I39, AD-018) and the
  iteration must be closed in the Ledger with history evidence (I8).
- Tags are consumer-visible identifiers: republishing must not rewrite or move an existing tag (I46).

## Solution

`publishVersion(tag)` checks parity through `checkParity()`, verifies the iteration is closed with
ledger and history evidence, and only then registers a Publication on the current MethodRevision
with `tag`, returning `versionPublished(tag, revision)`. It rejects with
`publicationBlockedByParity(errors)` when parity is not green, `publicationBlockedByIteration(iteration,
findings)` when the iteration is open or lacks history, and `publicationTagExists(tag)` when the tag
already exists; no rejection rewrites artifacts, iteration records or tags. Behavior is constrained by
I8, I21, I39, I45 and I46 and implemented by AD-022 from Decision E5-3; VP-008 records tag/evidence
variability and EP-010 keeps tag/release automation and governance outside E5.

## Motivation

Consumers should be able to start from a tagged revision that corresponds exactly to a green parity
state and a closed iteration. Letting a publication proceed with open history or non-green parity,
or rewriting an existing tag, would make releases irreproducible and break consumer trust.

## Unresolved Issues

- Tag/release automation and version governance remain EP-010.
- Publication evidence is modeled against existing iteration ledger/history artifacts; no release
  notes format is defined in E5.

## Alternatives Considered

- Publishing with non-green parity or an open iteration: rejected because releases would not correspond
  to a verified distributed method.
- Copying files instead of tagging a MethodRevision: rejected because it loses reproducibility and
  revision identity (I40, I46).
- Rewriting or moving an existing tag on republication: rejected because it breaks consumer baselines (I46).
