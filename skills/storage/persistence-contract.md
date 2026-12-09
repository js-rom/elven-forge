# Persistence Contract (shared across all SDD skills)

## Behavior Per Mode

| Mode | Read from | Write to | Project files |
|------|-----------|----------|---------------|
| `openspec` | Filesystem | Filesystem | Yes |
| `none` | Orchestrator prompt context | Nowhere | Never |

## State Persistence (Orchestrator)

The orchestrator persists DAG state after each phase transition to enable SDD recovery after compaction. State is per-domain: there is no global state file.

| Mode | Persist State | Recover State |
|------|--------------|---------------|
| `openspec` | Write `state.yaml` in the domain directory (`dirname(config_path)` from the router; conventionally `openspec/artifacts/{domain}/`) | Read the global router `openspec/config.yaml` (list of `domains`), resolve each domain directory from its `config_path`, then read each `state.yaml`; resume the domain with `status: in_progress` (if several, ask the user) |
| `none` | Not possible — warn user | Not possible |

## Common Rules

- `none` → do NOT create or modify any project files; return results inline only
- `openspec` → write files ONLY to paths resolved by the storage skill's Path Resolution Contract (domain config `artifacts_root` + active schema `path` per artifact)
- `openspec` → use master-only persistence under the resolved `artifacts_root` (no iteration delta folders, no archive merge)
- `openspec` → configuration is per-domain at the `config.yaml` addressed by the router's `config_path`; `openspec/config.yaml` is only the domain router. A domain directory may live outside `openspec/` (a submodule, for example), so resolve it from the router instead of assuming the conventional path.
- If unsure which mode to use, default to `none`

## Sub-Agent Context Rules

Sub-agents launch with a fresh context and NO access to the orchestrator's instructions or memory protocol.

Who reads, who writes:
- UP (phase with dependencies): sub-agent reads artifacts directly from backend; sub-agent saves its artifact
- UP (phase without dependencies, e.g. inception): nobody reads; sub-agent saves its artifact

## Skill Registry

The orchestrator pre-resolves compact rules from the skill registry and injects them as `## Project Standards (auto-resolved)` in your launch prompt. Sub-agents do NOT read the registry or individual SKILL.md files — rules arrive pre-digested.

To generate/update: run the `skill-registry` skill, or run `sdd-init`.

Sub-agent skill loading: check for a `## Project Standards (auto-resolved)` block in your prompt — if present, follow those rules. If not present, check for `SKILL: Load` instructions as a fallback. If neither exists, proceed without — this is not an error.

## Detail Level

The orchestrator may pass `detail_level`: `concise | standard | deep`. This controls output verbosity but does NOT affect what gets persisted — always persist the full artifact.
