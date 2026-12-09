#!/usr/bin/env python3
"""Pin the OpenSpec domain this session works on.

Several domains may be active in the same repository. Instead of repeating
`--domain` on every command, a session pins its domain once and the resolver
picks it up. The pin lives under `.atl/` (gitignored) and is keyed by
`OPENCODE_SESSION_ID`, so concurrent sessions do not collide; without that
variable it falls back to a single `.atl/active-domain` file.

Commands:
  set <domain>   validate against the router and pin it
  get            show the pinned domain
  clear          remove the pin
  list           list registered domains and the pin

Stdlib only. Exit codes: 0 = ok, 1 = unknown domain.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import paths  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Pin the domain this session works on.")
    parser.add_argument("--root", type=Path, help="repository root (default: this repo)")
    sub = parser.add_subparsers(dest="command", required=True)
    set_command = sub.add_parser("set", help="pin a registered domain to this session")
    set_command.add_argument("domain")
    sub.add_parser("get", help="show the pinned domain")
    sub.add_parser("clear", help="remove the pin")
    sub.add_parser("list", help="list registered domains and the pin")
    args = parser.parse_args(argv)

    if args.command == "set":
        registered = [item["domain"] for item in paths.read_router(args.root)]
        if args.domain not in registered:
            known = ", ".join(registered) or "none"
            print(json.dumps({"ok": False, "errors": [f"unknown domain '{args.domain}' (registered: {known})"]}, indent=2))
            return 1
        target = paths.write_binding(args.domain, args.root)
        print(json.dumps({"ok": True, "command": "set", "domain": args.domain, "path": str(target)}, indent=2))
        return 0

    if args.command == "get":
        domain = paths.read_binding(args.root)
        payload = {
            "ok": True,
            "command": "get",
            "domain": domain,
            "path": str(paths.binding_path(args.root)),
            "session": paths.session_id() or None,
        }
        if not domain:
            payload["hint"] = paths.BIND_HINT
        print(json.dumps(payload, indent=2))
        return 0

    if args.command == "clear":
        removed = paths.clear_binding(args.root)
        print(json.dumps({"ok": True, "command": "clear", "removed": removed}, indent=2))
        return 0

    domains = [item["domain"] for item in paths.read_router(args.root)]
    print(
        json.dumps(
            {"ok": True, "command": "list", "domains": domains, "bound": paths.read_binding(args.root)},
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
