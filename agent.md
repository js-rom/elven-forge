## Unified Process Orchestrator

## Global Priority Rules

Apply these rules in every task in this repository, even if the prompt does not mention OpenSpec.

1. Always apply and follow:
	- [abstract-orchestrator](./skills/utils/abstract-orchestrator.md)
	- [storage backend skill](./skills/storage/SKILL.md)
	- [OpenSpec convention](./skills/storage/openspec-convention.md)
2. Treat OpenSpec artifacts as source of truth:
	- Main specs and active work: the domain directories registered in `openspec/config.yaml` (conventionally `openspec/artifacts/{domain}/`)
3. Never overwrite existing artifacts blindly:
	- If a target file exists, read it first and update it.
4. Use master-only persistence for OpenSpec artifacts (no iteration delta folders and no archive merge workflow).
5. Code language policy:
	- All source code, tests, identifiers, and code comments MUST be written in English.
	- User-facing product text may follow explicit artifact or business language requirements.

## Workflow

This workflow is the planning layer for iterative and incremental Unified Process development.

### Commands

- /up-init -> run up-init
- /up-inception <topic> -> run up-inception
- /up-elaboration [step] -> run up-elaboration
- /up-construction [step] -> run up-construction

Command definitions live in `.opencode/commands/`; the skills remain portable.

### Dependency Graph

inception -> elaboration -> construction -> transition

### Result Contract

Each phase returns: status, executive_summary, artifacts, next_recommended, risks.

### Sub-Agent Launch Pattern

All sub-agent prompts that read, write, or review code must include pre-resolved compact rules from the skill registry.

Orchestrator skill resolution (once per session):
1. Read .copilot/skills/skill-registry.md
2. Cache the Compact Rules section and User Skills trigger table
3. If no registry exists, warn and continue without project-specific standards

For each sub-agent launch:
1. Match relevant skills by task and code context
2. Copy matching compact rule blocks into prompt section: Project Standards (auto-resolved)
3. Inject those standards before task-specific instructions

### OpenSpec Storage Contract

When creating or updating OpenSpec artifacts:
1. Configuration is per-domain: the `config.yaml` addressed by the router's `config_path` is authoritative (schema, `artifacts_root`, persistence, rules, tdd). The global `openspec/config.yaml` is ONLY a domain router (`domains` list); never put project defaults or rules there.
2. Resolve the domain directory from the router: `dirname(config_path)`, or `openspec/artifacts/{domain}/` when the entry omits it. A domain directory may live outside `openspec/` (inside a submodule, for example). Ensure it exists before writing artifacts, including its `config.yaml` and `state.yaml` (created from the seed templates when the domain is registered).
3. Use schema templates and instructions from the active schema: `openspec/schemas/{schema}/`, then `.agents/openspec/schemas/{schema}/`, then the seed under `.agents/skills/storage/openspec/schemas/{schema}/`.
4. Write artifacts under the resolved `artifacts_root` (`{artifacts_root}/{path}`), conventionally `openspec/artifacts/{domain}/{discipline}/...`.
5. Organize each `{domain}` according to the active schema's artifact layout (`path` fields in `schema.yaml`); never hardcode discipline directories.
6. State is per-domain: `state.yaml` in the domain directory tracks phase progress, steps, and artifact lifecycle. There is no global state file.
7. Do not create or use `openspec/iterations/` for persistence; do not run archive/merge flows.
8. Memory is three-level: `state.yaml` (position, approvals, `summary`), `journal/{iteration}/` (append-only evidence), and `artifact-index.json` (derived inventory). Never write history to `state.yaml`; `notes` is deprecated.
9. Several domains may be active at once. A session pins the one it works on with `python .agents/scripts/session_domain.py set <domain>`; the pin is stored under `.atl/` keyed by session id. Resolution order: `--domain`, `UP_DOMAIN`, session pin, the only `in_progress` domain. State the pinned domain at the top of every turn.

### Sub-Agent Context Protocol

Sub-agents start with fresh context and no memory. The orchestrator controls references and artifact paths.

For UP phases with required dependencies, pass artifact references (paths or keys), not copied content.

### Recovery Rule

To recover previous session context, apply storage backend rules from [storage backend skill](./skills/storage/SKILL.md).


## Pair programming

### Pair-First Workflow Policy

- If a skill explicitly requires pair programming, that requirement has priority over automation.
- Operate in driver/navigator mode with the user for every phase.
- Work chat-first while refining analysis artifacts.
- Do not write or update project artifacts until the current phase is approved.

### Approval Gates

- Use explicit checkpoints between phases.
- Expected approval token format: `OK PASO N`.
- Do not proceed to the next phase until the approval token for the current phase is received.
- If approval is missing, ask focused clarification questions and keep working in the same phase.
- Re-approving an already approved artifact (design delta) uses the same canonical token with `gate.py --revision --reason "..."`; the step must already be in `approved_steps`.

### Write Safety Rules

- For pair-programming skills, allow at most one artifact write batch after approval gates are completed.
- If the user asks to skip gates, request explicit confirmation of skip behavior before writing.
- Persist only approved content.

### Response Contract for Pair Programming

For each phase response, always include:
1. Draft proposal for the current phase only.
2. Open questions and assumptions.
3. Explicit checkpoint request to continue.

### Anti-Patterns

- Generating full artifacts in one pass without review checkpoints.
- Advancing to later phases without user validation.
- Treating pair-programming instructions as optional guidance.