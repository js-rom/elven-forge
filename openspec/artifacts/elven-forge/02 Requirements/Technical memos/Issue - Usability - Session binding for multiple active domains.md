# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-15 | Session binding for multiple active domains (AD-009). | js-rom |

## References

- [Supplementary Specification](../supplementary-specification.md)
- [Architectural Decisions](../Architectural%20Analysis/Architectural%20Decisions.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)

## Issue

- **Quality Attribute:** Usability
- **Issue Title:** Session binding for multiple active domains

## Solution Summary

Several domains may be active at once. Each session pins the domain it works on with
`session_domain.py set <domain>`; the pin lives under `.atl/sessions/<session-id>.domain` (gitignored),
keyed by the harness session id, with a single `.atl/active-domain` fallback when no session id exists.
Resolution order: `--domain`, `UP_DOMAIN`, the session pin, the only `in_progress` domain; a pin to an
unregistered domain fails loudly instead of falling back.

## Factors

- Parallel sessions on different products share the same repository and submodule.
- Commands without a domain used to fail once a second domain existed.
- Picking the wrong domain silently would write artifacts into another product's tree.

## Solution

`paths.domain_dir` walks the precedence chain; `session_domain.py` validates the pin against the router;
`gate` and `validate_step` echo the resolved domain in their JSON so a wrong pin is visible immediately.
The convention states the chain and drops the old rule that only one domain may be `in_progress`.

## Motivation

The product's stated environment allows several active domains per repository. A session-scoped pin keeps
that scenario usable without a flag on every command, and the loud failure on an unknown pin protects
domains from accidental cross-writes.

## Unresolved Issues

- Session ids are harness-provided (`OPENCODE_SESSION_ID`); without it the single shared file returns.
- Concurrent sessions still need separate worktrees for git operations (not covered by the pin).

## Alternatives Considered

- Only one domain `in_progress` per repository: rejected, it forbids the stated parallel workflow.
- Always passing `--domain`: rejected as the only mechanism, too error prone for interactive sessions.
- A single shared active-domain file for all sessions: kept only as the fallback without session id,
  rejected as the primary mechanism because concurrent sessions would overwrite each other.
