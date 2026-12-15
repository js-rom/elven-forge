# Architectural Decisions

> Single registry of `AD-##`, `VP-##` and `EP-##`. Ids are stable: never renumbered, never reused.
> The SW Architecture Document, technical memos and test plans consume them by reference.

- [Architectural Analysis](./Architectural%20Analysis.md)
- [E1 — Architectural Analysis History](./History/E1%20Architectural%20Analysis.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | Initial registry: AD-001 to AD-010, VP-001 to VP-004 and EP-001 to EP-006 recovered from the implementation. | js-rom |

## Decisions

| ID | Decision | Rationale | Trade-offs | Rejected Alternatives | Iteration | Status | Superseded by | References |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| AD-001 | Resolve every domain from the router: `dirname(config_path)` with default `openspec/artifacts/{domain}/`; `artifacts_root` is declared per domain. | Decouples the location from convention and lets a domain live in a submodule (elven-forge documents itself). | Two resolution hops and one more config key; a wrong `config_path` fails the domain lookup. | Fixed path `openspec/artifacts/{domain}/`; symlinks or junctions; env var per path. | E1 | Active | - | Memo Maintainability Domain resolution; `scripts/paths.py`; `openspec-convention.md` |
| AD-002 | Artifact paths derive from the active schema plus placeholders; an unresolved placeholder leaves the path unresolvable and requires an explicit file. | One authority for paths; no invented locations; works for any discipline layout. | Per-instance artifacts need `--file` until the grammar expands. | Hardcoded paths per artifact; guessing placeholder values from names. | E1 | Active | - | Memo Maintainability Placeholder resolution; `validate_step.py resolve_path` |
| AD-003 | Approving and persisting are separate acts; the gate token normalizes to `OK <STEP>[.<SUBGATE>]` accepting legacy aliases; approval order is strict and idempotent per phase and step. | Human judgment is recorded before and independently of file writes; automation keeps working with legacy tokens. | Two operations to call; the approval entry needs hashes only when applicable. | Persist on approval; reject legacy aliases; rename what the user wrote. | E1 | Active | - | `flows/gates.json`; `scripts/gate.py`; invariants I1-I5 |
| AD-004 | Persistence is idempotent per artifact, with no global transaction; an incomplete batch is reported and retried only for pending artifacts. | Files in git have no transaction manager; idempotent retry converges and is portable. | The state can be inconsistent for a moment; callers must inspect the batch result. | Staging folder plus swap; backup and rollback. | E1 | Active | - | Memo Reliability Batch persistence atomicity; invariants I12 |
| AD-005 | Three-level memory: minimal state, append-only journal, derived index; master-only persistence without iteration folders. | Keeps state small enough to survive compaction and keeps history immutable and versioned. | Two files to read on recovery; the index must be regenerated. | Everything in state.yaml; journal without state summary; iteration delta folders. | E1 | Active | - | `openspec-convention.md`; `scripts/build_index.py`; invariants I13-I17 |
| AD-006 | Schema seed and host copies stay byte-identical except line endings or BOM; a parity check runs on every change. | Guarantees that the method shipped with the agent is the one in use. | Any template change has to be mirrored in the same commit. | Trust manual review; compare only schema.yaml. | E1 | Active | - | `scripts/check_parity.py check_schema_mirror`; invariant I21 |
| AD-007 | Runtime uses only the Python standard library and portability lives in CLI adapters. | Zero installation, works on Windows and Linux, the method does not depend on a CLI. | Less library leverage; each adapter is code to maintain. | Third-party agent framework; coupling steps to a CLI. | E1 | Active | - | `scripts/*`; `adapters/opencode.md`; invariants I23 |
| AD-008 | Validation is declarative: JSON checks per step or artifact plus advisory rubrics; the orchestrator loads only the current step contract. | Rules change without code edits; bounded context per step. | Manifest and templates must be kept aligned (parity checks). | Validators hardcoded per step; loading all contracts at once. | E1 | Active | - | `flows/step-checks.json`; `flows/shared.checks.json`; invariants I18-I20 |
| AD-009 | Several domains may be active at once; a session pins its domain under `.atl/sessions/<session-id>.domain`, with resolution order flag, `UP_DOMAIN`, pin, unique active domain. | Allows parallel sessions on different products without collisions; an unknown pin fails loudly. | One more piece of session state outside the repository; needs the session id to isolate. | Only one active domain per repository; always requiring `--domain`; one shared active-domain file. | E1 | Active | - | Memo Usability Session binding; `scripts/session_domain.py`; `scripts/paths.py` |
| AD-010 | In batch mode the approval keeps `draft_hash: null`; evidence of what was persisted is the journal entry plus the artifact hashes when they exist. | Inception approves before anything is written, so no draft hash can exist; forcing a hash would break the batch model. | The approval is not cryptographically bound to the persisted content in batch mode; an aggregate hash remains an evolution point (EP-004). | Per-artifact hash at approval time; refusing approvals without hash. | E1 | Active | - | Memo Maintainability Approval to artifact binding; invariants I5, I14 |

### Decision Lineage

| Decision | Note |
| :--- | :--- |
| AD-001 to AD-010 | Initial registry created in E1; no prior decision to supersede. |

## Variation Points

| ID | Variation point | Source | Status | Superseded by |
| :--- | :--- | :--- | :--- | :--- |
| VP-001 | Active schema per domain: artifact ids, paths, templates, instructions and disciplines vary with the `schema` key. | `openspec-convention.md`; `schema.yaml` | Active | - |
| VP-002 | CLI adapter surface (commands, skills, subagents) varies per agent tool without touching step contracts. | `adapters/opencode.md` | Active | - |
| VP-003 | `artifacts_root` per domain: artifacts may live in the domain directory or elsewhere (for example inside `.agents`). | `domain-config.template.yaml` | Active | - |
| VP-004 | Gate aliases and subgates vary per phase in the gates manifest. | `flows/gates.json` | Active | - |

## Evolution Points

| ID | Evolution point | Trigger | Status | Superseded by |
| :--- | :--- | :--- | :--- | :--- |
| EP-001 | Enforce path containment: reject artifacts whose resolved path escapes the domain tree. | A domain with `artifacts_root` outside the repository or a hardening requirement. | Active | - |
| EP-002 | Expand placeholders for per-instance artifacts so their paths resolve from the state. | More per-instance artifacts persisted without `--file`. | Active | - |
| EP-003 | Structural validation of state files (reject duplicate keys and malformed blocks). | Manual edits or concurrent writers on `state.yaml`. | Active | - |
| EP-004 | Aggregate persisted hash for batch mode recorded on the persistence entry. | An audit requirement stronger than the journal evidence. | Active | - |
| EP-005 | Construction and transition manifests, step contracts and gates. | Start of the construction phase work. | Active | - |
| EP-006 | Strict batch atomicity (all-or-nothing persistence). | A requirement of strict atomicity on a batch. | Active | - |

## Validation Checklist

- [x] Every decision has rationale, trade-offs and rejected alternatives
- [x] Every row has a stable id and a status
- [x] No id is renumbered or reused
- [x] Supersessions point to the replacing id (none in E1)
- [x] No decision is restated in the analysis or the history (they reference the ids)
