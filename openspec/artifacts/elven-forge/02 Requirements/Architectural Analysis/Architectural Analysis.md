# Architectural Analysis

> Current state only: drivers with measures, priorities, over/under-engineering risks and open issues.
> Decisions live in `Architectural Decisions.md`; per-iteration evidence lives in one file per
> iteration under `History/`. Do not append iteration blocks here.

- [Architectural Decisions](./Architectural%20Decisions.md)
- [E1 Architectural Analysis History](./History/E1%20Architectural%20Analysis.md)
- [E2 Architectural Analysis History](./History/E2%20Architectural%20Analysis.md)
- [E3 Architectural Analysis History](./History/E3%20Architectural%20Analysis.md)
- [E4 Architectural Analysis History](./History/E4%20Architectural%20Analysis.md)
- [E5 Architectural Analysis History](./History/E5%20Architectural%20Analysis.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | Initial recovery: 9 drivers (Drv-01 to Drv-09), priorities, over/under-engineering risks and open issues. | js-rom |
| E2 draft | 2026-12-17 | E2 delta: Drv-10 to Drv-12, AD-011 to AD-013, VP-005, EP-007 and EP-008 added; open issues retargeted. | js-rom |
| E3 draft | 2026-12-17 | E3 delta: Drv-13 to Drv-15, AD-014 to AD-016, VP-006 and EP-009 added; open issues retargeted. | js-rom |
| E4 draft | 2026-12-17 | E4 delta: Drv-16 to Drv-18, AD-017 to AD-019, VP-007 and EP-010 added; open issues retargeted to E5+. | js-rom |
| E5 draft | 2026-12-17 | E5 delta: Drv-19 to Drv-21, AD-020 to AD-022, VP-008 and EP-011 added; open issues retargeted to E6+. | js-rom |

## References

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted (inception) |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted (inception) |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E1, E2, E3, E4 and E5 |
| Domain Model | `01 Business Modeling/Domain Model.md` | Persisted (E1, refined E2, E3, E4 and E5) |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E5 |
| Technical memos | `02 Requirements/Technical memos/` | 3 from inception, 3 created in E1, 3 created in E2, 3 created in E3, 3 created in E4, 3 created in E5 |

## Scope and Objectives

E5 focuses on the next three pending ranking use cases: S1 UC05 Ejecutar la transicion, S2 UC13
Portar el flujo a otro CLI and S3 UC16 Publicar una version del framework. Objectives: keep
transition as an explicit capability boundary with per-step approval and evidence prepared for
EP-005 (Drv-19), verify CLI porting against the reference adapter contracts without changing step
contracts per CLI (Drv-20) and gate publication of a MethodRevision on green parity, closed
iteration history and an immutable tag (Drv-21). The E1-E4 drivers and decisions remain current;
E5 adds Drv-19 to Drv-21 and AD-020 to AD-022.

## Architecture Drivers

| ID | Driver | FURPS+ | Measure / quality scenario | Since | Status | AD refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Drv-01 | State integrity across gates and approvals | Reliability | Scenario: recording the same gate twice leaves exactly one Approval entry; a token out of order is rejected and writes nothing. Measure: zero duplicated approvals. | E1 | Active | AD-003 |
| Drv-02 | Deterministic artifact path resolution | Security | Scenario: every Artifact of an approved Step resolves to a path under artifacts_root or fails with an explicit unresolved error; no path is invented. Measure: 0 unresolved paths silently ignored. | E1 | Active | AD-002 |
| Drv-03 | Persistence without silent loss | Reliability | Scenario: a write failure leaves the failed Artifact in approved, reports an incomplete batch, and a retry writes only the pending ones. Measure: 0 Artifacts marked persisted without a file. | E1 | Active | AD-004, AD-005 |
| Drv-04 | Evidence and auditability | Functionality | Scenario: querying an approval returns phase, step, canonical token and date, plus hashes when present; every persisted step has a JournalEntry. Measure: 100% of approved steps with evidence. | E1 | Active | AD-005, AD-010 |
| Drv-05 | Method parity between seed and host | Supportability | Scenario: any content difference between seed and host schema fails the parity check; EOL or BOM only yields a warning. Measure: 0 content differences. | E1 | Active | AD-006 |
| Drv-06 | Portability across agent CLIs with no external dependencies | Supportability | Scenario: every script runs on Python 3 standard library only and a new CLI is supported by adding an adapter. Measure: 0 third-party runtime dependencies. | E1 | Active | AD-007 |
| Drv-07 | Context economy and bounded validation cost | Performance | Scenario: the orchestrator loads only the contract of the current Step; validating one step takes under 2 seconds on a 44-artifact domain. Measure: 1 contract loaded per step. | E1 | Active | AD-008 |
| Drv-08 | Isolated sessions over several active domains | Usability | Scenario: two sessions pinned to different active domains each resolve their own domain without `--domain`; an unknown pin fails loudly. Measure: 0 cross-domain writes. | E1 | Active | AD-009 |
| Drv-09 | Method extensibility without code changes | Supportability | Scenario: adding a Step, Skill or Rubric touches only contracts and manifests; parity checks confirm alignment. Measure: 0 code changes required per new step. | E1 | Active | AD-008 |
| Drv-10 | Explicit domain registry and unambiguous active-domain selection | Usability | Scenario: registering a domain with an invalid config writes no router entry; resolving with multiple active domains without selection returns activeDomainRequired; a session pin to an unknown domain returns unknownSessionBinding without fallback. Measure: 0 silent domain selections or cross-domain resolutions. | E2 | Active | AD-011 |
| Drv-11 | Inception batch closure integrity | Reliability | Scenario: closing inception succeeds only when every approved artifact of the batch is persisted and verifyBatch returns batchComplete=true; an incomplete batch keeps closeInception blocked and reports pendingArtifacts. Measure: 0 closed inception iterations with an approved artifact outside persisted. | E2 | Active | AD-012 |
| Drv-12 | Deterministic project bootstrap | Functionality | Scenario: startProject registers one domain entry, copies the seed and initializes state before returning the first step; duplicate domain or undetected stack rejects without router or state changes. Measure: 0 projects started with duplicate router entry, uninitialized state or partial seed. | E2 | Active | AD-013 |
| Drv-13 | Deterministic active-step resolution with minimal context | Functionality | Scenario: resolving a state returns `current_step` when it is still pending, the first pending step when it is not, and `noPendingStep` when `pending_steps` is empty; only the resolved step's contract is loaded. Measure: 100% of resolutions match I30; 1 contract loaded per active step. | E3 | Active | AD-014 |
| Drv-14 | Read-only recovery of working context | Reliability | Scenario: recovery after compaction or a new session resolves the active domain, reads state and the last two journal entries, returns active, pending and approved steps plus latest approvals, and modifies no state, artifact or journal; a missing journal index is rebuilt from the directory. Measure: 0 memory mutations during recovery; 0 recovery failures caused by a missing derived index. | E3 | Active | AD-015 |
| Drv-15 | Explicit construction-phase capability boundary | Functionality | Scenario: starting construction with no construction manifest or step contracts returns `constructionNotAvailable(phase)` without offering a step, recording an approval or creating an artifact; construction-dependent postconditions remain TBD until EP-005. Measure: 0 construction steps offered or approved without manifest and contracts. | E3 | Active | AD-016 |
| Drv-16 | Declarative flow extension with aligned map, manifest and contracts | Supportability | Scenario: adding a step, skill or rubric updates the contract and both FlowMap and FlowManifest/Gates; parity checks step ids, gate ids, contract sections and produced artifact ids, rejecting mismatches without partial state. Measure: 0 extensions with mismatched step/gate ids or unknown artifact ids; 0 code changes required per extension. | E4 | Active | AD-017 |
| Drv-17 | Method parity separates content errors from format warnings | Reliability | Scenario: parity compares host schema with the seed mirror and validates flow map, manifest and contracts; missing files or content differences fail with findings by path, while only EOL/BOM differences warn and do not block. Measure: 0 content differences reported as warnings; 0 format-only warnings blocking parity. | E4 | Active | AD-018 |
| Drv-18 | Revision-pinned installation and update without artifact rewrites | Functionality | Scenario: install pins one MethodRevision and brings method and execution in the same revision; update moves the installation to the new revision while preserving existing domain artifacts; verifyInstallation reports match or mismatch against the declared revision. Measure: 0 artifact rewrites during install/update; 0 silent revision mismatches. | E4 | Active | AD-019 |
| Drv-19 | Explicit transition-phase capability boundary with per-step approval and evidence | Functionality | Scenario: starting transition with no transition manifest or step contracts returns `transitionNotAvailable(phase)` without offering a DeliveryStep, recording an approval or creating a DeliveryRecord; every delivery step requires its own approval and evidence once declared; transition contracts stay TBD until EP-005. Measure: 0 transition delivery steps offered or approved without manifest and contracts; 0 recorded deliveries without per-step approval and evidence. | E5 | Active | AD-020 |
| Drv-20 | CLI porting verified against reference adapter contracts | Supportability | Scenario: porting the flow to another CLI maps commands, skills and subagents to an Adapter and a PortabilityCheck confirms every step executes the same Contract as the reference adapter; incomplete surface or contract divergence rejects without changing step contracts or registering the adapter. Measure: 0 step contract changes required per CLI; 0 ported adapters with contract divergence. | E5 | Active | AD-021 |
| Drv-21 | Publication gated by green parity, closed iteration and immutable tag | Reliability | Scenario: publishVersion(tag) records a Publication on a MethodRevision only when parity is green and the iteration is closed in the ledger with its history; parity errors, open iteration or existing tag reject without creating or rewriting a tag. Measure: 0 publications with non-green parity or open iteration; 0 rewritten tags. | E5 | Active | AD-022 |

## Prioritized Drivers

1. **Drv-01, Drv-03, Drv-11 and Drv-14**: state integrity, persistence without loss, closure and
   read-only recovery protect work survival across sessions.
2. **Drv-16, Drv-17 and Drv-21**: flow extension, method parity and the publication gate protect
   the distributed method from silent drift and irreproducible releases.
3. **Drv-08 and Drv-10**: explicit multi-domain isolation and selection prevent cross-domain writes.
4. **Drv-13, Drv-18 and Drv-20**: deterministic active-step resolution, revision-pinned install and
   contract-conformant CLI porting make every run reproducible and resumable.
5. **Drv-02, Drv-12, Drv-15 and Drv-19**: deterministic paths, bootstrap and explicit phase
   capability boundaries define where work lands and what cannot run yet.
6. **Drv-04**: evidence and auditability remain the product's differentiator against plain agent
   frameworks.
7. **Drv-05, Drv-06, Drv-07 and Drv-09**: parity, portability, context economy and extension cost stay
   bounded by the declarative layout.

## Over-Engineering / Under-Engineering Risks

| Risk | Type | Driver | Mitigation |
| :--- | :--- | :--- | :--- |
| State files have no structural validation; duplicate keys are read as last-one-wins | Under | Drv-01 | Tracked as EP-003; no code change in E1 because the parser reads only known fields and the recording bug was fixed |
| Path containment is not enforced before writing | Under | Drv-02 | Tracked as EP-001; AD-002 already forbids inventing paths |
| Building a global transaction manager for artifact batches | Over | Drv-03 | Rejected: idempotent per-artifact persistence with an incomplete-batch report (AD-004, memo Reliability) |
| Expanding placeholder grammar for every per-instance artifact now | Over | Drv-02 | Deferred to EP-002; explicit `--file` works today (AD-002) |
| Forcing one active domain or mandatory `--domain` on every command | Over | Drv-08 | Rejected: session pin keeps several active domains usable (AD-009) |
| Computing a cryptographic aggregate hash on every batch right now | Over | Drv-04 | Deferred to EP-004; journal evidence plus hashes when present is accepted (AD-010) |
| Router duplicate entries and malformed config have no structural validation | Under | Drv-10 | Tracked as EP-007; unique entry and active schema are required on registration (AD-011, I26, I27) |
| Stack detection covers only known repository/CLI profiles | Under | Drv-12 | Tracked as EP-008; unknown stack rejects without partial writes (AD-013) |
| Auto-selecting a domain when several are active to reduce friction | Over | Drv-10 | Rejected: ambiguous resolution returns activeDomainRequired and requires explicit selection (AD-011, I25) |
| Lazy state initialization on the first approved step | Over | Drv-12 | Rejected: domain state is initialized before the first step is offered (AD-013, I29) |
| Assuming derived journal and artifact indexes always exist | Under | Drv-14 | Recovery rebuilds or reads the journal directory and treats ArtifactIndex as optional (AD-015, I35) |
| Auto-switching to another domain when a recovery pin is unknown | Over | Drv-14 | Rejected: unknown pin fails without memory access (AD-015, I32) |
| Loading all pending step contracts to choose the active one | Over | Drv-13 | Rejected: only the resolved step contract is loaded (AD-014, I6, I30) |
| Implementing construction manifests and gates during E3 | Over | Drv-15 | Deferred to EP-005; UC04 slice keeps TBD and constructionNotAvailable (AD-016, I31) |
| Treating EOL or BOM differences as parity errors | Under | Drv-17 | Parity separates format warnings from content errors and reports by path (AD-018, I38, I39) |
| Allowing map/manifest drift during flow extension | Under | Drv-16 | Flow parity checks both views and rejects mismatched ids without partial state (AD-017, I36) |
| Scaffolding flow extensions with a code generator in E4 | Over | Drv-16 | Deferred to EP-010; declarative contract/manifest edits plus parity validation cover E4 (AD-017) |
| Auto-rewriting artifacts or silently resolving revision mismatch on update | Over | Drv-18 | Rejected: update preserves artifacts and mismatch is reported explicitly (AD-019, I40, I41) |
| Treating transition without a manifest as executable with placeholder steps | Under | Drv-19 | startTransition returns transitionNotAvailable; UC05 slice keeps TBD (AD-020, I42, I43) |
| Letting each CLI change step contracts to pass portability | Under | Drv-20 | PortabilityCheck compares against the reference adapter; step contracts are immutable per CLI (AD-021, I23, I44) |
| Publishing with non-green parity, open iteration or a rewritten tag | Under | Drv-21 | Publication gate rejects and tags are immutable (AD-022, I45, I46) |
| Building transition manifests or release automation inside E5 | Over | Drv-19 / Drv-21 | Deferred to EP-005 and EP-010; documented boundary and check cover E5 (AD-020, AD-022) |
| Building a CLI descriptor compiler or adapter generator in E5 | Over | Drv-20 | Deferred to EP-011; declarative portFlow and PortabilityCheck cover E5 (AD-021) |

## Unresolved Issues

| Issue | Target | Ref |
| :--- | :--- | :--- |
| Path containment is not implemented before writing artifacts | E6+ / step 7 | EP-001 |
| Placeholders for per-instance artifacts are not expanded from state | E6+ / step 7 | EP-002 |
| State files have no structural validation | E6+ / step 7 | EP-003 |
| Batch mode keeps `draft_hash: null` without an aggregate hash | E6+ / step 7 | EP-004 |
| Construction and transition have no manifests or step contracts; E3 UC04 documents the expected flow with TBD | construction phase | EP-005 |
| Strict batch atomicity would need rollback or staging | later iteration | EP-006 |
| Router structural validation for duplicate entries and malformed config | E6+ / step 7 | EP-007 |
| Stack detection profiles for additional repository and CLI types | E6+ / step 7 | EP-008 |
| Automated recovery and active-step resolution helper is not a script | E6+ / step 7 | EP-009 |
| Flow-extension scaffolding and install/update automation plus release/version governance | E6+ / step 7 | EP-010 |
| Adapter porting descriptor and conformance checker for CLIs beyond the reference adapter | E6+ / step 7 | EP-011 |
| Metrics baseline for the business success criteria | E6+ / step 18 | SS Open Issues |

## Iteration Index

| Iteration | Scope | Decisions | Evolution points | Memos | History |
| :--- | :--- | :--- | :--- | :--- | :--- |
| E1 | Architecture recovery of Elven-Forge, S1-S4 | AD-001 to AD-010 | VP-001 to VP-004 / EP-001 to EP-006 | 3 new + 3 inherited | [E1](History/E1%20Architectural%20Analysis.md) |
| E2 | Domain management, inception lifecycle and project start, S1-S3 | AD-011 to AD-013 | VP-005 / EP-007 to EP-008 | 3 new | [E2](History/E2%20Architectural%20Analysis.md) |
| E3 | Construction slice, context recovery and active-step resolution, S1-S3 | AD-014 to AD-016 | VP-006 / EP-009 | 3 new | [E3](History/E3%20Architectural%20Analysis.md) |
| E4 | Flow extension, method parity and revision-pinned install/update, S1-S3 | AD-017 to AD-019 | VP-007 / EP-010 | 3 new | [E4](History/E4%20Architectural%20Analysis.md) |
| E5 | Transition boundary, CLI porting and publication gate, S1-S3 | AD-020 to AD-022 | VP-008 / EP-011 | 3 new | [E5](History/E5%20Architectural%20Analysis.md) |

## Validation Checklist

- [x] Every driver has a measure, a source iteration and at least one decision
- [x] Driver ids (`Drv-##`) are unique and never reused; no iteration-local factor id is used here
- [x] Decisions, variation points and evolution points live only in `Architectural Decisions.md`
- [x] Per-iteration factor tables and narratives live only in `Architectural Analysis History`
- [x] Every open issue names a target and a reference
