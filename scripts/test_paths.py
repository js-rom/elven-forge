#!/usr/bin/env python3
"""Tests for the domain path resolver.

Each case builds a throwaway repository root and asserts what `paths` resolves,
so no test depends on the real router. The resolver accepts an explicit `root`
precisely to keep these cases hermetic.

Cases:
  1. missing router        -> empty domain list, explicit "no domains" error
  2. single domain         -> domain dir, artifacts root and defaults
  3. commented router      -> commented entries are ignored
  4. default config_path   -> entry without config_path gets the convention
  5. multiple domains      -> ambiguity error keeps the documented message;
                             the unique in_progress domain wins
  6. domain selection      -> --domain picks the right entry among several
  7. unknown domain        -> error lists the registered domains
  8. domain outside openspec -> a config_path under .agents resolves there
  9. artifacts_root        -> relative to repo root, absolute, and defaulting
 10. schema fallbacks      -> host, then .agents/openspec, then the shipped seed
 11. schema missing        -> error lists every candidate
 12. override             -> an explicit directory skips the router
 13. registered dirs      -> every routed directory, existing or not
 14. state path           -> explicit echo, domain derivation and ambiguity

Stdlib only. Exit codes: 0 = all cases pass, 1 = at least one failed.
"""

from __future__ import annotations

import json
import os
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402


def write(path: Path, text: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def router(root: Path, body: str) -> Path:
    return write(root / "openspec" / "config.yaml", body)


def domain_config(root: Path, relative: str, domain: str, artifacts_root: str | None = None) -> Path:
    body = f"domain: {domain}\n\nschema: default\n"
    if artifacts_root is not None:
        body += f"\nartifacts_root: {artifacts_root}\n"
    return write(root / relative, body)


def error_of(callable_) -> str:
    try:
        callable_()
    except SystemExit as exc:
        return str(exc)
    raise AssertionError("expected SystemExit")


def main() -> int:
    base = Path(tempfile.mkdtemp(prefix="up-paths-"))
    cases: list[dict] = []

    def record(name: str, ok: bool, detail: str = "") -> None:
        cases.append({"case": name, "ok": ok, "detail": detail})

    # 1. Missing router.
    empty = base / "empty"
    empty.mkdir()
    record("missing router", paths.read_router(empty) == [], repr(paths.read_router(empty)))
    message = error_of(lambda: paths.domain_dir(root=empty))
    record("missing router error", "no domains registered" in message, message)

    # 2. Single domain, conventional layout.
    single = base / "single"
    router(single, "domains:\n  - domain: registro-horario\n    config_path: openspec/artifacts/registro-horario/config.yaml\n")
    directory = domain_config(single, "openspec/artifacts/registro-horario/config.yaml", "registro-horario",
                              "openspec/artifacts/registro-horario/")
    resolved = paths.domain_dir(root=single)
    record("single domain dir", resolved == directory.parent.resolve(), str(resolved))
    record("single artifacts root", paths.artifacts_root(resolved, root=single) == directory.parent.resolve(),
           str(paths.artifacts_root(resolved, root=single)))

    # 3. Commented entries, including the shipped seed shape.
    commented = base / "commented"
    router(commented, "domains:\n  # - domain: my-domain\n  #   config_path: openspec/artifacts/my-domain/config.yaml\n")
    record("commented router", paths.read_router(commented) == [], repr(paths.read_router(commented)))

    # 4. Entry without config_path.
    implicit = base / "implicit"
    router(implicit, "domains:\n  - domain: alpha\n")
    domain_config(implicit, "openspec/artifacts/alpha/config.yaml", "alpha")
    entries = paths.read_router(implicit)
    record("default config_path",
           entries == [{"domain": "alpha", "config_path": "openspec/artifacts/alpha/config.yaml"}], repr(entries))
    record("default resolves", paths.domain_dir("alpha", root=implicit) == (implicit / "openspec/artifacts/alpha").resolve())

    # 5. Multiple domains without a choice.
    multi = base / "multi"
    router(multi, "domains:\n  - domain: alpha\n  - domain: beta\n")
    domain_config(multi, "openspec/artifacts/alpha/config.yaml", "alpha")
    domain_config(multi, "openspec/artifacts/beta/config.yaml", "beta")
    message = error_of(lambda: paths.domain_dir(root=multi))
    record("multiple domains error", message.startswith(paths.MULTI_DOMAIN_MESSAGE), message)

    # 5b. Status disambiguates: only one domain is active at a time.
    active = base / "active"
    router(active, "domains:\n  - domain: registro\n  - domain: elven-forge\n")
    domain_config(active, "openspec/artifacts/registro/config.yaml", "registro")
    domain_config(active, "openspec/artifacts/elven-forge/config.yaml", "elven-forge")
    write(active / "openspec/artifacts/registro/state.yaml", "status: in_progress\n")
    write(active / "openspec/artifacts/elven-forge/state.yaml", "status: not_started\n")
    record("active domain wins", paths.domain_dir(root=active)
           == (active / "openspec/artifacts/registro").resolve(), str(paths.domain_dir(root=active)))

    write(active / "openspec/artifacts/elven-forge/state.yaml", "status: in_progress\n")
    message = error_of(lambda: paths.domain_dir(root=active))
    record("two active domains", message.startswith(paths.MULTI_DOMAIN_MESSAGE), message)

    write(active / "openspec/artifacts/registro/state.yaml", "status: completed\n")
    write(active / "openspec/artifacts/elven-forge/state.yaml", "status: completed\n")
    message = error_of(lambda: paths.domain_dir(root=active))
    record("no active domains", message.startswith(paths.MULTI_DOMAIN_MESSAGE), message)

    # 6. Explicit selection among several.
    beta = paths.domain_dir("beta", root=multi)
    record("domain selection", beta == (multi / "openspec/artifacts/beta").resolve(), str(beta))

    # 7. Unknown domain.
    message = error_of(lambda: paths.domain_dir("gamma", root=multi))
    record("unknown domain error", "unknown domain 'gamma'" in message and "alpha, beta" in message, message)

    # 8. Domain living outside openspec (inside the submodule).
    nested = base / "nested"
    router(nested,
           "domains:\n"
           "  - domain: elven-forge\n"
           "    config_path: .agents/openspec/artifacts/elven-forge/config.yaml  # in the submodule\n")
    nested_dir = domain_config(nested, ".agents/openspec/artifacts/elven-forge/config.yaml", "elven-forge")
    resolved = paths.domain_dir("elven-forge", root=nested)
    record("nested domain dir", resolved == nested_dir.parent.resolve(), str(resolved))
    record("nested artifacts default", paths.artifacts_root(resolved, root=nested) == nested_dir.parent.resolve(),
           str(paths.artifacts_root(resolved, root=nested)))

    # 9. artifacts_root variants.
    record("explicit artifacts root",
           paths.artifacts_root(paths.domain_dir("registro-horario", root=single), root=single)
           == (single / "openspec/artifacts/registro-horario").resolve())
    absolute = base / "absolute"
    router(absolute, "domains:\n  - domain: alpha\n")
    domain_config(absolute, "openspec/artifacts/alpha/config.yaml", "alpha", str(base / "elsewhere"))
    record("absolute artifacts root",
           paths.artifacts_root(paths.domain_dir("alpha", root=absolute), root=absolute) == (base / "elsewhere").resolve(),
           str(paths.artifacts_root(paths.domain_dir("alpha", root=absolute), root=absolute)))

    # 10. Schema fallbacks, in order.
    host = base / "schema-host"
    domain_config(host, "openspec/artifacts/alpha/config.yaml", "alpha")
    router(host, "domains:\n  - domain: alpha\n")
    host_schema = write(host / "openspec/schemas/default/schema.yaml", "name: host\n")
    write(host / ".agents/openspec/schemas/default/schema.yaml", "name: submodule\n")
    write(host / ".agents/skills/storage/openspec/schemas/default/schema.yaml", "name: seed\n")
    record("schema prefers host", paths.schema_path(root=host) == host_schema.resolve(), str(paths.schema_path(root=host)))

    submodule = base / "schema-submodule"
    write(submodule / ".agents/openspec/schemas/default/schema.yaml", "name: submodule\n")
    write(submodule / ".agents/skills/storage/openspec/schemas/default/schema.yaml", "name: seed\n")
    record("schema falls back to submodule",
           paths.schema_path(root=submodule) == (submodule / ".agents/openspec/schemas/default/schema.yaml").resolve(),
           str(paths.schema_path(root=submodule)))

    seed = base / "schema-seed"
    write(seed / ".agents/skills/storage/openspec/schemas/default/schema.yaml", "name: seed\n")
    record("schema falls back to seed",
           paths.schema_path(root=seed) == (seed / ".agents/skills/storage/openspec/schemas/default/schema.yaml").resolve(),
           str(paths.schema_path(root=seed)))

    # 11. No schema at all.
    message = error_of(lambda: paths.schema_path(root=base / "schema-none"))
    record("schema missing error", message.startswith("schema not found:") and message.count("|") == 2, message)

    # 12. Explicit override skips the router.
    override = base / "override"
    record("override", paths.domain_dir(override=override / "custom", root=override)
           == (override / "custom").resolve(), str(paths.domain_dir(override=override / "custom", root=override)))

    # 13. Registered directories include nested and not-yet-created domains.
    record("registered dirs empty", paths.registered_dirs(root=empty) == set(), repr(paths.registered_dirs(root=empty)))
    expected = {
        (multi / "openspec/artifacts/alpha").resolve(),
        (multi / "openspec/artifacts/beta").resolve(),
    }
    record("registered dirs", paths.registered_dirs(root=multi) == expected, repr(paths.registered_dirs(root=multi)))
    pending = base / "pending"
    router(pending, "domains:\n  - domain: ghost\n    config_path: .agents/openspec/artifacts/ghost/config.yaml\n")
    record("registered dirs ignore existence",
           paths.registered_dirs(root=pending) == {(pending / ".agents/openspec/artifacts/ghost").resolve()},
           repr(paths.registered_dirs(root=pending)))

    # 14. State resolution echoes an explicit path and derives the implied one.
    explicit = base / "explicit-state.yaml"
    record("state path echoes explicit", paths.state_path("alpha", explicit, root=multi) == explicit,
           str(paths.state_path("alpha", explicit, root=multi)))
    record("state path from domain", paths.state_path("beta", root=multi)
           == (multi / "openspec/artifacts/beta/state.yaml").resolve(), str(paths.state_path("beta", root=multi)))
    message = error_of(lambda: paths.state_path(root=multi))
    record("state path ambiguity", message.startswith(paths.MULTI_DOMAIN_MESSAGE), message)

    # 15. Session binding: a session pins the domain it works on.
    bound = base / "bound"
    router(bound, "domains:\n  - domain: alpha\n  - domain: beta\n")
    domain_config(bound, "openspec/artifacts/alpha/config.yaml", "alpha")
    domain_config(bound, "openspec/artifacts/beta/config.yaml", "beta")
    write(bound / "openspec/artifacts/alpha/state.yaml", "status: in_progress\n")
    write(bound / "openspec/artifacts/beta/state.yaml", "status: in_progress\n")

    saved_session = os.environ.get("OPENCODE_SESSION_ID")
    saved_domain = os.environ.get("UP_DOMAIN")
    os.environ["OPENCODE_SESSION_ID"] = "ses_test"
    os.environ.pop("UP_DOMAIN", None)
    try:
        message = error_of(lambda: paths.domain_dir(root=bound))
        record("two active without binding", message.startswith(paths.MULTI_DOMAIN_MESSAGE)
               and "session_domain.py" in message, message)

        target = paths.write_binding("beta", bound)
        record("binding is session keyed", target.name == "ses_test.domain" and target.parent.name == "sessions",
               str(target))
        record("binding wins", paths.domain_dir(root=bound) == (bound / "openspec/artifacts/beta").resolve(),
               str(paths.domain_dir(root=bound)))
        record("flag beats binding", paths.domain_dir("alpha", root=bound)
               == (bound / "openspec/artifacts/alpha").resolve(), "")

        os.environ["UP_DOMAIN"] = "alpha"
        record("env beats binding", paths.domain_dir(root=bound)
               == (bound / "openspec/artifacts/alpha").resolve(), "")
        os.environ.pop("UP_DOMAIN", None)

        paths.write_binding("ghost", bound)
        message = error_of(lambda: paths.domain_dir(root=bound))
        record("unknown binding fails loudly", "unknown domain 'ghost' from session binding" in message, message)

        record("clear binding", paths.clear_binding(bound) and paths.read_binding(bound) == "", "")

        os.environ.pop("OPENCODE_SESSION_ID", None)
        fallback = paths.write_binding("beta", bound)
        record("fallback without session id", fallback == (bound / ".atl/active-domain").resolve(), str(fallback))
        record("fallback binding read", paths.read_binding(bound) == "beta", "")
        paths.clear_binding(bound)
    finally:
        if saved_session is None:
            os.environ.pop("OPENCODE_SESSION_ID", None)
        else:
            os.environ["OPENCODE_SESSION_ID"] = saved_session
        if saved_domain is None:
            os.environ.pop("UP_DOMAIN", None)
        else:
            os.environ["UP_DOMAIN"] = saved_domain

    failed = [case for case in cases if not case["ok"]]
    print(json.dumps({"ok": not failed, "cases": cases}, indent=2, ensure_ascii=False))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
