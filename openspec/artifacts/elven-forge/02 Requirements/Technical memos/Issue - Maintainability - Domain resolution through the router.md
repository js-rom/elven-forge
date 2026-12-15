# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-15 | Domain resolution through the router (AD-001). | js-rom |

## References

- [Supplementary Specification](../supplementary-specification.md)
- [Architectural Decisions](../Architectural%20Analysis/Architectural%20Decisions.md)
- [Domain Model](../../01%20Business%20Modeling/Domain%20Model.md)

## Issue

- **Quality Attribute:** Maintainability
- **Issue Title:** Domain resolution through the router

## Solution Summary

Every domain is addressed by the router (`openspec/config.yaml`): the entry's `config_path` gives the
domain directory (`dirname(config_path)`, default `openspec/artifacts/{domain}/`) and the route from the
domain config. `artifacts_root`, relative to the repository root, defaults to the domain directory, so a
domain can live inside a submodule without moving its state or journal.

## Factors

- A domain may live outside `openspec/` (elven-forge lives in `.agents`).
- Scripts, the storage skill and the delivery flow must agree on one location.
- `artifacts_root` sometimes needs to separate artifacts from the config, state and journal.

## Solution

Add `config_path` to every router entry and resolve the domain from it; missing `config_path` falls back
to the conventional path. The domain directory holds `config.yaml`, `state.yaml` and `journal/`; artifact
paths resolve as `{artifacts_root}/{path}` with `artifacts_root` empty meaning the domain directory.
Resolution is a single function (`paths.domain_dir`) consumed by every script and by the skill prose.

## Motivation

The alternative (a fixed path) makes the submodule a second-class citizen and forces copying artifacts
out of it. A declarative address lets the same flow document a project in its own repository or in a
submodule, with one rule for storage, scripts and documentation.

## Unresolved Issues

- Path containment (EP-001): the resolved path is not yet checked to stay under `artifacts_root`.
- Session-level disambiguation when several domains are active is the object of AD-009.

## Alternatives Considered

- Fixed path `openspec/artifacts/{domain}/`: rejected, prevents a domain from living in a submodule.
- Symlink or junction to the conventional path: rejected, fragile on Windows and not portable across clones.
- Environment variable per domain path: rejected as the primary mechanism; `UP_DOMAIN` stays as an override.
