#!/usr/bin/env python3
"""Resolve where a domain's OpenSpec files live.

The router `openspec/config.yaml` is the single source of truth for domain
locations: each entry carries a `config_path`, and everything else derives from
it. A domain may therefore live outside `openspec/` (for example inside a git
submodule), which is how elven-forge documents itself.

Resolution rules:
  1. domain = --domain, then UP_DOMAIN, then the session binding, then the only
     `in_progress` domain. Several domains may be active at once; a session pins
     the one it works on, so concurrent sessions do not collide.
  2. domain dir = dirname(config_path). When the router omits `config_path`, it
     defaults to `openspec/artifacts/{domain}/config.yaml`.
  3. artifacts = {artifacts_root}/{path}. `artifacts_root` comes from the domain
     config, is relative to the repo root, and defaults to the domain dir.
  4. schema = `openspec/schemas/{s}`, then `.agents/openspec/schemas/{s}`, then
     the shipped seed `.agents/skills/storage/openspec/schemas/{s}`.

The session binding lives under `.atl/` (gitignored), keyed by
`OPENCODE_SESSION_ID` when the environment provides it and falling back to a
single `.atl/active-domain` file otherwise.

No YAML dependency: the router is a flat list and the domain config declares
`artifacts_root` as a top-level scalar, so both are read with the same
line-oriented approach used by the other scripts.

Stdlib only.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
AGENTS_DIR = REPO_ROOT / ".agents"

ROUTER_RELATIVE = Path("openspec") / "config.yaml"
DEFAULT_CONFIG_PATTERN = "openspec/artifacts/{domain}/config.yaml"
MULTI_DOMAIN_MESSAGE = "pass --domain or --state (multiple domains found)"
BINDING_DIR = Path(".atl") / "sessions"
BINDING_FALLBACK = Path(".atl") / "active-domain"
BIND_HINT = "bind the session with: python .agents/scripts/session_domain.py set <domain>"


def router_path(root: Path | None = None) -> Path:
    """Path of the router file for a repository root."""
    return _root(root) / ROUTER_RELATIVE


def read_router(root: Path | None = None) -> list[dict]:
    """Return the registered domains as `{domain, config_path}` records.

    Missing routers yield an empty list so callers can report "no domains
    registered" instead of crashing. Commented entries are ignored, and an
    entry without `config_path` gets the conventional default.
    """
    root = _root(root)
    path = router_path(root)
    if not path.is_file():
        return []

    entries: list[dict] = []
    in_domains = False
    current: dict | None = None

    for raw in path.read_text(encoding="utf-8").splitlines():
        line = _strip_comment(raw)
        if not line:
            continue
        if not line.startswith(" ") and not line.startswith("-"):
            in_domains = line.startswith("domains:")
            current = None
            continue
        if not in_domains:
            continue

        text = line.strip()
        if text.startswith("- "):
            text = text[2:].strip()
            current = {}
            entries.append(current)
        elif current is None:
            continue

        key, separator, value = text.partition(":")
        if separator:
            current[key.strip()] = _scalar(value)

    domains: list[dict] = []
    for entry in entries:
        name = entry.get("domain", "")
        if not name:
            continue
        config_path = entry.get("config_path") or DEFAULT_CONFIG_PATTERN.format(domain=name)
        domains.append({"domain": name, "config_path": config_path})
    return domains


def domain_dir(domain: str | None = None, *, override: Path | None = None, root: Path | None = None) -> Path:
    """Return the directory that holds a domain's config, state and journal.

    `override` short-circuits the router (used when the caller already knows the
    directory, e.g. from an explicit state path). Without an explicit domain, the
    resolution order is UP_DOMAIN, the session binding, and finally the only
    `in_progress` domain; anything else is ambiguous and fails with a hint.
    """
    root = _root(root)

    if override is not None:
        path = Path(override)
        return path if path.is_absolute() else (root / path).resolve()

    entries = read_router(root)
    source = "--domain"
    if domain is None:
        from_env = (os.environ.get("UP_DOMAIN") or "").strip()
        if from_env:
            domain, source = from_env, "UP_DOMAIN"
        else:
            bound = read_binding(root)
            if bound:
                domain, source = bound, "session binding"

    if domain is None:
        if not entries:
            raise SystemExit(f"no domains registered in {router_path(root)}")
        if len(entries) > 1:
            entries = _active_entries(entries, root)
            if len(entries) != 1:
                raise SystemExit(f"{MULTI_DOMAIN_MESSAGE}; {BIND_HINT}")
        entry = entries[0]
    else:
        matches = [item for item in entries if item["domain"] == domain]
        if not matches:
            known = ", ".join(item["domain"] for item in entries) or "none"
            origin = f" from {source}" if source != "--domain" else ""
            raise SystemExit(f"unknown domain '{domain}'{origin} (registered: {known})")
        entry = matches[0]

    config = Path(entry["config_path"])
    config = config if config.is_absolute() else root / config
    config = config.resolve()
    if not config.is_file():
        raise SystemExit(f"missing domain config: {config}")
    return config.parent


def session_id() -> str:
    """Session identifier used to key the domain binding."""
    return (os.environ.get("OPENCODE_SESSION_ID") or "").strip()


def binding_path(root: Path | None = None) -> Path:
    """Binding file for the current session (or the shared fallback file)."""
    root = _root(root)
    identifier = session_id()
    if identifier:
        return root / BINDING_DIR / f"{identifier}.domain"
    return root / BINDING_FALLBACK


def read_binding(root: Path | None = None) -> str:
    """Return the domain pinned to this session, or an empty string."""
    path = binding_path(root)
    if not path.is_file():
        return ""
    return path.read_text(encoding="utf-8").strip()


def write_binding(domain: str, root: Path | None = None) -> Path:
    """Pin a domain to the current session and return the file written."""
    path = binding_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{domain}\n", encoding="utf-8", newline="\n")
    return path


def clear_binding(root: Path | None = None) -> bool:
    """Remove the session binding. Returns True when a file was deleted."""
    path = binding_path(root)
    if path.is_file():
        path.unlink()
        return True
    return False


def registered_dirs(root: Path | None = None) -> set[Path]:
    """Return every directory the router points at, existing or not.

    Used to decide whether a state file belongs to a real domain (telemetry and
    migration guards). It deliberately does not require the config to exist, so
    a half-registered domain is still recognised as the caller's domain.
    """
    root = _root(root)
    directories: set[Path] = set()
    for entry in read_router(root):
        config = Path(entry["config_path"])
        config = config if config.is_absolute() else root / config
        directories.add(config.parent.resolve())
    return directories


def state_path(domain: str | None = None, state: Path | None = None, *, root: Path | None = None) -> Path:
    """Resolve a domain's state file, echoing back an explicit one."""
    if state is not None:
        return Path(state)
    return domain_dir(domain, root=root) / "state.yaml"


def artifacts_root(domain_path: Path, root: Path | None = None) -> Path:
    """Return the root an active schema's `path` fields resolve against."""
    root = _root(root)
    base = Path(domain_path).resolve()
    raw = _config_value(base / "config.yaml", "artifacts_root")
    if not raw:
        return base
    path = Path(raw)
    return path if path.is_absolute() else (root / path).resolve()


def schema_path(schema: str = "default", root: Path | None = None) -> Path:
    """Return the first existing schema, or exit listing every candidate."""
    root = _root(root)
    candidates = [
        root / "openspec" / "schemas" / schema / "schema.yaml",
        root / ".agents" / "openspec" / "schemas" / schema / "schema.yaml",
        root / ".agents" / "skills" / "storage" / "openspec" / "schemas" / schema / "schema.yaml",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise SystemExit("schema not found: " + " | ".join(str(item) for item in candidates))


def _root(root: Path | None) -> Path:
    return REPO_ROOT if root is None else Path(root).resolve()


def _active_entries(entries: list[dict], root: Path) -> list[dict]:
    """Entries whose domain state says `in_progress`, per the recovery rule."""
    active: list[dict] = []
    for entry in entries:
        config = Path(entry["config_path"])
        config = config if config.is_absolute() else root / config
        if _config_value(config.parent / "state.yaml", "status") == "in_progress":
            active.append(entry)
    return active


def _strip_comment(line: str) -> str:
    """Drop blank lines, whole-line comments and trailing ` #` comments.

    Leading indentation is preserved: the router parser needs it to tell a
    top-level key from a continuation line.
    """
    if not line.strip() or line.lstrip().startswith("#"):
        return ""
    text = line.rstrip()
    index = text.find(" #")
    if index >= 0:
        text = text[:index].rstrip()
    return text


def _scalar(value: str) -> str:
    text = value.strip()
    if len(text) >= 2 and text[0] == text[-1] and text[0] in ("'", '"'):
        text = text[1:-1]
    return text.strip()


def _config_value(path: Path, key: str) -> str:
    """Read a top-level scalar from a domain config (nested keys are skipped)."""
    if not path.is_file():
        return ""
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = _strip_comment(raw)
        if not line or line.startswith(" "):
            continue
        name, separator, value = line.partition(":")
        if separator and name.strip() == key:
            return _scalar(value)
    return ""


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Resolve OpenSpec domain paths (debug helper).")
    parser.add_argument("--domain", help="domain identifier from the router")
    parser.add_argument("--root", type=Path, help="repository root (default: this repo)")
    parser.add_argument("--schema", default="default", help="schema name (default: default)")
    args = parser.parse_args(argv)

    try:
        directory = domain_dir(args.domain, root=args.root)
        payload = {
            "ok": True,
            "router": str(router_path(args.root)),
            "domain_dir": str(directory),
            "artifacts_root": str(artifacts_root(directory, root=args.root)),
            "schema": str(schema_path(args.schema, root=args.root)),
            "domains": read_router(args.root),
        }
    except SystemExit as exc:
        payload = {"ok": False, "error": str(exc)}

    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if payload["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
