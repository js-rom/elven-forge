# Architectural Decisions

> Single registry of `AD-##`, `VP-##` and `EP-##`. Ids are stable: never renumbered, never reused.
> The SW Architecture Document, technical memos and test plans consume them by reference.

- [Architectural Analysis](./Architectural%20Analysis.md)
- [E1 — Architectural Analysis History](./History/E1%20Architectural%20Analysis.md)
- [E2 Architectural Analysis History](./History/E2%20Architectural%20Analysis.md)
- [E3 Architectural Analysis History](./History/E3%20Architectural%20Analysis.md)
- [E4 Architectural Analysis History](./History/E4%20Architectural%20Analysis.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | Initial registry: AD-001 to AD-010, VP-001 to VP-004 and EP-001 to EP-006 recovered from the implementation. | js-rom |
| E2 draft | 2026-12-17 | E2 delta: AD-011 to AD-013, VP-005 and EP-007 to EP-008 added; no supersessions. | js-rom |
| E3 draft | 2026-12-17 | E3 delta: AD-014 to AD-016, VP-006 and EP-009 added; no supersessions. | js-rom |
| E4 draft | 2026-12-17 | E4 delta: AD-017 to AD-019, VP-007 and EP-010 added; no supersessions. | js-rom |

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
| AD-011 | Domain management is explicit: a Router holds one entry per Domain with its configPath, validates that the config declares an active Schema and resolves domain directory, state, journal and artifacts from it; a SessionBinding pins at most one active Domain per session and ambiguous or unknown bindings fail without fallback. | Supports several products per repository and parallel sessions without silent cross-domain writes; makes domain resolution deterministic and traceable (Drv-08, Drv-10). | Requires explicit selection when several domains are active; needs a session binding file outside the repository and config/schema validation before registration. | Silently choosing the first or only active domain; implicit last-registered domain; one shared active-domain file; storing the domain list in code. | E2 | Active | - | Memo Usability Explicit domain selection and session binding; invariants I25-I27; AD-009 |
| AD-012 | Inception closes only after every approved artifact of its batch is persisted and verifyBatch returns batchComplete=true; an incomplete batch blocks closeInception, records incompleteBatch in a JournalEntry and retries only pending artifacts before handoff. | Avoids handing over to Elaboration with a half-persisted inception batch; reuses idempotent per-artifact persistence and journal evidence (Drv-11). | Close requires an explicit batch verification step; a partial batch delays handoff until retry completes; strict all-or-nothing remains EP-006. | Closing inception with warnings for missing artifacts; retrying the whole batch blindly; implicit close on the last approval. | E2 | Active | - | Memo Reliability Inception batch closure before handoff; invariants I12, I28; AD-004 |
| AD-013 | Project start registers one Domain entry in the Router, copies the method seed for the detected stack and initializes the domain state (phase inception, iteration I1, in_progress) before offering the first step; duplicate domain or undetected stack rejects without partial writes. | Makes bootstrap deterministic and preserves a single router entry and valid initial state (Drv-12, I26, I29). | Stack detection limits which repositories can start; a failed start leaves no partial domain state; detection profiles need evolution (EP-008). | Lazy initialization at the first approved step; registering the domain before validating stack/config; allowing duplicate domain entries. | E2 | Active | - | Memo Usability Deterministic project bootstrap; invariants I26, I27, I29; AD-001 |
| AD-014 | Resolve the active Step from Domain state: `current_step` while it remains in `pending_steps`; otherwise the first pending Step; no pending Step yields `noPendingStep`; only the active Step's contract is loaded and resolution is read-only. | Deterministic routing for every step; keeps context bounded to one contract (Drv-07, Drv-13; I6, I30). | Resolution is a rule over state, not a stored pointer; callers must tolerate a stale `current_step`; no step contract may be preloaded. | Storing a separate active-step file; loading all pending contracts; mutating `current_step` on every read. | E3 | Active | - | Memo Functionality Active step resolution; invariants I6, I30; Decision E3-1 |
| AD-015 | Recover working context read-only: resolve the active Domain through router and session binding first, read state and the latest two journal entries, tolerate a missing journal index by rebuilding or reading its directory, keep the artifact index optional, and reject ambiguous or unknown domain without reading memory. | Correct recovery decides whether work survives compaction; derived indexes cannot be sources of truth (Drv-14; I32-I35). | Recovery remains an orchestrator procedure, reads two memory levels and needs explicit domain selection when several domains are active; no automated helper yet (EP-009). | Storing recovery history in state; treating `artifact-index.json` as required; falling back to another domain on an unknown pin; auto-selecting a domain. | E3 | Active | - | Memo Reliability Read-only context recovery; invariants I13, I14, I25, I26, I32-I35; Decision E3-2; AD-005, AD-009, AD-011 |
| AD-016 | Treat construction as a declared phase with an explicit capability boundary: v1 has no construction manifest or step contracts, so `startConstructionIteration` returns `constructionNotAvailable(phase)` without offering a step or creating an Approval, Artifact or JournalEntry; UC04 contracts keep TBD until EP-005 is resolved. | Avoids inventing behavior or silently running an undefined phase; keeps the phase map honest and ready for EP-005 (Drv-15; I31). | Construction use cases stay slices with TBD; later manifest and contract work will revisit UC04 and add construction steps and gates. | Inventing placeholder construction steps and gates; treating construction as elaboration with renamed steps; omitting UC04 instead of documenting the boundary. | E3 | Active | - | Memo Functionality Construction phase capability boundary; invariants I3, I6, I7, I31; Decision E3-3; EP-005 |
| AD-017 | Flow extension is declarative and parity-gated: adding a Step, Skill or Rubric updates its contract, FlowMap and FlowManifest/Gates together; step/gate ids, contract sections and produced artifact ids are checked against the active Schema, rejecting mismatches without partial state. | Keeps the readable map and machine manifest aligned and the method executable without code changes (Drv-16; I6, I22, I24, I36, I37). | Extension remains manual manifest/contract editing until EP-010; rejecting partial extensions costs an explicit error path; parity checks run on each change. | Allowing map/manifest drift and fixing later; unknown artifact ids left for runtime failure; code-generated steps in E4. | E4 | Active | - | Memo Supportability Declarative flow extension; invariants I6, I22, I24, I36, I37; Decision E4-1 |
| AD-018 | Method parity compares the host schema and flow data with the seed mirror shipped in the submodule, reporting findings by path and kind; missing files or content differences fail parity while only EOL/BOM differences warn and do not block. | Makes distributed method copies verifiably identical up to format and keeps non-green parity from closing a method change (Drv-17; I21, I22, I36-I39). | Parity is a read-only check with both schema and flow scopes; checkout EOL/BOM differences are tolerated as warnings; content drift blocks completion. | Treating all byte differences as errors; ignoring flow manifest/contract alignment; relying on manual review. | E4 | Active | - | Memo Reliability Method parity content versus format; invariants I21, I22, I36-I39; Decision E4-2; VP-007 |
| AD-019 | Installation and update use a pinned git submodule revision: install records an Installation fixed to a MethodRevision and brings method and execution in the same revision; update moves to a new MethodRevision without rewriting domain artifacts; verifyInstallation reports match or mismatch against the declared revision without silent resolution. | Makes adoption reproducible and reversible by revision while protecting existing domain history (Drv-18; I21, I40, I41). | Installation is a project-level reference outside domain artifacts; release/version governance and install automation remain EP-010; mismatch is reported rather than repaired. | Rewriting domain artifacts on update; auto-selecting or silently falling back to another revision; untracked file-copy install. | E4 | Active | - | Memo Functionality Revision-pinned installation and update; invariants I21, I40, I41; Decision E4-3; EP-010 |

### Decision Lineage

| Decision | Note |
| :--- | :--- |
| AD-001 to AD-010 | Initial registry created in E1; no prior decision to supersede. |
| AD-011 | Created in E2 from Decision E2-1; no supersession. |
| AD-012 | Created in E2 from Decision E2-2; no supersession. |
| AD-013 | Created in E2 from Decision E2-3; no supersession. |
| AD-014 | Created in E3 from Decision E3-1; no supersession. |
| AD-015 | Created in E3 from Decision E3-2; no supersession. |
| AD-016 | Created in E3 from Decision E3-3; no supersession. |
| AD-017 | Created in E4 from Decision E4-1; no supersession. |
| AD-018 | Created in E4 from Decision E4-2; no supersession. |
| AD-019 | Created in E4 from Decision E4-3; no supersession. |

## Variation Points

| ID | Variation point | Source | Status | Superseded by |
| :--- | :--- | :--- | :--- | :--- |
| VP-001 | Active schema per domain: artifact ids, paths, templates, instructions and disciplines vary with the `schema` key. | `openspec-convention.md`; `schema.yaml` | Active | - |
| VP-002 | CLI adapter surface (commands, skills, subagents) varies per agent tool without touching step contracts. | `adapters/opencode.md` | Active | - |
| VP-003 | `artifacts_root` per domain: artifacts may live in the domain directory or elsewhere (for example inside `.agents`). | `domain-config.template.yaml` | Active | - |
| VP-004 | Gate aliases and subgates vary per phase in the gates manifest. | `flows/gates.json` | Active | - |
| VP-005 | Domain resolution source precedence: flag, `UP_DOMAIN`, session binding or unique active domain; ambiguous resolution or an unknown pin fails loudly. | AD-009, AD-011 | Active | - |
| VP-006 | Derived index availability: recovery rebuilds or reads the journal directory when `JournalIndex` is missing, and `ArtifactIndex` is optional and regenerated on demand. | AD-015, I35 | Active | - |
| VP-007 | Parity scope and tolerance: schema mirror and phase flow trees are checked; content differences fail while EOL/BOM differences depend on checkout format and warn. | AD-018, I21, I38 | Active | - |

## Evolution Points

| ID | Evolution point | Trigger | Status | Superseded by |
| :--- | :--- | :--- | :--- | :--- |
| EP-001 | Enforce path containment: reject artifacts whose resolved path escapes the domain tree. | A domain with `artifacts_root` outside the repository or a hardening requirement. | Active | - |
| EP-002 | Expand placeholders for per-instance artifacts so their paths resolve from the state. | More per-instance artifacts persisted without `--file`. | Active | - |
| EP-003 | Structural validation of state files (reject duplicate keys and malformed blocks). | Manual edits or concurrent writers on `state.yaml`. | Active | - |
| EP-004 | Aggregate persisted hash for batch mode recorded on the persistence entry. | An audit requirement stronger than the journal evidence. | Active | - |
| EP-005 | Construction and transition manifests, step contracts and gates. | Start of the construction phase work. | Active | - |
| EP-006 | Strict batch atomicity (all-or-nothing persistence). | A requirement of strict atomicity on a batch. | Active | - |
| EP-007 | Router structural validation: reject duplicate domain entries and malformed router/config files before resolution. | Manual router edits or concurrent domain registration. | Active | - |
| EP-008 | Stack detection profiles for additional repository and CLI types. | A repository or CLI whose stack is not recognized during startProject. | Active | - |
| EP-009 | Executable recovery and step-resolution helper: a script that resolves the active step and returns recovery context from router, state and journal. | A runtime needs deterministic automated recovery beyond the orchestrator procedure. | Active | - |
| EP-010 | Flow-extension scaffolding and install/update automation with release/version governance for MethodRevision pins. | Multiple consumers pin releases or manual submodule/manifest edits become error-prone. | Active | - |

## Validation Checklist

- [x] Every decision has rationale, trade-offs and rejected alternatives
- [x] Every row has a stable id and a status
- [x] No id is renumbered or reused
- [x] Supersessions point to the replacing id (none in E1/E2/E3/E4)
- [x] No decision is restated in the analysis or the history (they reference the ids)