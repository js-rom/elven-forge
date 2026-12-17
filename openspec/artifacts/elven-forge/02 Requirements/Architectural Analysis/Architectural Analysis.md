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
- [E6 Architectural Analysis History](./History/E6%20Architectural%20Analysis.md)
- [E7 Architectural Analysis History](./History/E7%20Architectural%20Analysis.md)

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | Initial recovery: 9 drivers (Drv-01 to Drv-09), priorities, over/under-engineering risks and open issues. | js-rom |
| E2 draft | 2026-12-17 | E2 delta: Drv-10 to Drv-12, AD-011 to AD-013, VP-005, EP-007 and EP-008 added; open issues retargeted. | js-rom |
| E3 draft | 2026-12-17 | E3 delta: Drv-13 to Drv-15, AD-014 to AD-016, VP-006 and EP-009 added; open issues retargeted. | js-rom |
| E4 draft | 2026-12-17 | E4 delta: Drv-16 to Drv-18, AD-017 to AD-019, VP-007 and EP-010 added; open issues retargeted to E5+. | js-rom |
| E5 draft | 2026-12-17 | E5 delta: Drv-19 to Drv-21, AD-020 to AD-022, VP-008 and EP-011 added; open issues retargeted to E6+. | js-rom |
| E6 draft | 2026-12-17 | E6 delta: Drv-22 to Drv-24, AD-023 to AD-025, VP-009 and EP-012 added; open issues retargeted to E7+. | js-rom |
| E7 draft | 2026-12-17 | E7 delta: Drv-25 to Drv-27, AD-026 to AD-028, VP-010 and EP-013 added; open issues retargeted to E8+. | js-rom |

## References

| Input | Path | Status |
| :--- | :--- | :--- |
| Vision and Business Case | `02 Requirements/vision.md` | Persisted (inception) |
| Use Case Model | `02 Requirements/Use Case Model.md` | Persisted (inception) |
| Supplementary Specification | `02 Requirements/supplementary-specification.md` | Updated in E1, E2, E3, E4, E5, E6 and E7 |
| Domain Model | `01 Business Modeling/Domain Model.md` | Persisted (E1, refined E2, E3, E4, E5, E6 and E7) |
| Architectural Decisions | `02 Requirements/Architectural Analysis/Architectural Decisions.md` | Updated in E7 |
| Technical memos | `02 Requirements/Technical memos/` | 3 from inception, 3 created in E1, 3 created in E2, 3 created in E3, 3 created in E4, 3 created in E5, 3 created in E6, 3 created in E7 |

## Scope and Objectives

E7 is a support/tooling iteration (S1-S4) for early code-quality feedback with SonarQube Community local:
the official SonarQube MCP Server + SonarQube for IDE Connected Mode bridge gives read-only local findings
during 14B/14C microcycles (Drv-25), a strict new-code policy blocks all new BUG, VULNERABILITY,
SECURITY_HOTSPOT and CODE_SMELL findings regardless of severity with exact allowlists (Drv-26), and local
host configuration keeps the final server quality gate at 14B/14D authoritative without committing secrets
(Drv-27). Coverage stays 18/18 UCs full; no new use cases are added. E1-E6 drivers and decisions remain
current; E7 adds Drv-25 to Drv-27 and AD-026 to AD-028.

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
| Drv-22 | Read-only process status query with active-domain distinction | Functionality | Scenario: `inspectProcessStatus()` returns `processStatus(activeDomain, phase, iteration, activeStep, pendingSteps, pendingArtifacts)` without mutating state, journal, approvals or artifacts; with several domains it distinguishes the active one and returns `activeDomainRequired(registeredDomains)` when ambiguous. Measure: 0 mutations; 0 reads of non-active domain state. | E6 | Active | AD-023 |
| Drv-23 | Consultable approval evidence without memory reconstruction | Reliability | Scenario: `getApprovalEvidence()` returns approved steps with phase, step, canonical token, date and related journal decisions from ApprovalRecord and JournalIndex; a missing journal index is rebuilt or read from the directory; querying never mutates approvals, journal or state. Measure: 100% of approvals with phase/step/token/date; 0 memory reconstructions or mutations. | E6 | Active | AD-024 |
| Drv-24 | Slice-to-full upgrade preserving contracts and TBDs | Supportability | Scenario: elevating an existing slice to full adds DSD/UCR and design traceability while preserving its SSD, Operation Contract identifiers and postconditions, and keeping TBD markers for EP-005-dependent capabilities; 18/18 UCs reach full documentation. Measure: 0 contract identifiers/postconditions changed or TBD dropped; 18/18 UCs full. | E6 | Active | AD-025 |
| Drv-25 | Early quality feedback loop over changed test and production lines | Functionality | Scenario: `runEarlyQualityCheck(changedPaths)` returns early findings for changed lines via read-only MCP/IDE bridge; a blocking finding repeats the microcycle until fixed or exact-allowlisted; bridge unavailability yields skip/warning and never PASS. Measure: 0 new blocking findings advance; 0 unavailable bridges recorded as PASS. | E7 | Active | AD-026 |
| Drv-26 | Strict new-code blocking policy with exact allowlist | Reliability | Scenario: under blocking policy every new non-allowlisted `QualityFinding` of BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL blocks regardless of severity; untouched legacy lines are debt only; exact allowlist matches rule#component:line with rationale, approver and date. Measure: 0 non-allowlisted new findings pass; 0 legacy findings on untouched lines block; 0 non-exact allowlist matches. | E7 | Active | AD-027 |
| Drv-27 | Official local MCP bridge preserving authoritative server gate and safe host config | Supportability | Scenario: SonarQube MCP Server stdio with `ide,rules`, read-only and user token analyzes files through SonarQube for IDE Connected Mode; final server scanner + quality_report gate runs at 14B/14D; `.env.sonar`, `.vscode` and `opencode.json` remain untracked. Measure: 0 tokens in git; 0 local-only analyses replacing the final gate; 100% smoke states distinguished from PASS. | E7 | Active | AD-028 |

## Prioritized Drivers

1. **Drv-25, Drv-26 and Drv-27**: early feedback, strict blocking policy and the local MCP bridge make
   new-code quality actionable without replacing the final server gate.
2. **Drv-01, Drv-03, Drv-11 and Drv-14**: state integrity, persistence without loss, closure and
   read-only recovery protect work survival across sessions.
3. **Drv-16, Drv-17 and Drv-21**: flow extension, method parity and the publication gate protect
   the distributed method from silent drift and irreproducible releases.
4. **Drv-22 and Drv-23**: read-only status and consultable approval evidence answer the remaining
   process and audit queries without duplicating state or reconstructing memory.
5. **Drv-08 and Drv-10**: explicit multi-domain isolation and selection prevent cross-domain writes.
6. **Drv-13, Drv-18 and Drv-20**: deterministic active-step resolution, revision-pinned install and
   contract-conformant CLI porting make every run reproducible and resumable.
7. **Drv-02, Drv-12, Drv-15 and Drv-19**: deterministic paths, bootstrap and explicit phase
   capability boundaries define where work lands and what cannot run yet.
8. **Drv-04 and Drv-24**: evidence, auditability and slice-to-full upgrades complete full design
   traceability over existing contracts without reopening closed iterations.
9. **Drv-05, Drv-06, Drv-07 and Drv-09**: parity, portability, context economy and extension cost stay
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
| Persisting a duplicate process status view in state | Over | Drv-22 | Status is derived on read from StateDocument/Step/Artifact; no new state key (AD-023, I47) |
| Reconstructing approval history from agent memory instead of stored approvals/journal | Under | Drv-23 | ApprovalEvidence derived from ApprovalRecord and JournalIndex (AD-024, I48) |
| Reopening closed slice iterations or rewriting their contracts during upgrades | Under | Drv-24 | Reuse original SSD/Operation Contracts and preserve TBDs; add DSD/UCR only (AD-025) |
| Turning read-only queries into mutations or domain auto-selection | Under | Drv-22 / Drv-23 | Read-only paths; ambiguous active domain returns activeDomainRequired (AD-023, AD-024) |
| Parsing VS Code Problems or building a custom diagnostics exporter | Over | Drv-25 | Use official MCP analyze_file_list bridge (AD-026) |
| Letting early local findings replace the final gate or blocking legacy lines | Under | Drv-26 / Drv-27 | Scope to changed lines, exact allowlist and mandatory server gate (AD-027, AD-028) |
| Committing tokens or local host config | Under | Drv-27 | Keep .env.sonar/.vscode/opencode.json untracked and document setup (AD-028) |

## Unresolved Issues

| Issue | Target | Ref |
| :--- | :--- | :--- |
| Path containment is not implemented before writing artifacts | E8+ / step 7 | EP-001 |
| Placeholders for per-instance artifacts are not expanded from state | E8+ / step 7 | EP-002 |
| State files have no structural validation | E8+ / step 7 | EP-003 |
| Batch mode keeps `draft_hash: null` without an aggregate hash | E8+ / step 7 | EP-004 |
| Construction and transition have no manifests or step contracts; E3 UC04 documents the expected flow with TBD | construction phase | EP-005 |
| Strict batch atomicity would need rollback or staging | later iteration | EP-006 |
| Router structural validation for duplicate entries and malformed config | E8+ / step 7 | EP-007 |
| Stack detection profiles for additional repository and CLI types | E8+ / step 7 | EP-008 |
| Automated recovery and active-step resolution helper is not a script | E8+ / step 7 | EP-009 |
| Flow-extension scaffolding and install/update automation plus release/version governance | E8+ / step 7 | EP-010 |
| Adapter porting descriptor and conformance checker for CLIs beyond the reference adapter | E8+ / step 7 | EP-011 |
| Executable read-only query/report tooling for process status and approval evidence | E8+ / step 7 | EP-012 |
| Metrics baseline for the business success criteria | E8+ / step 18 | SS Open Issues |
| Automatic post-edit hook and IDE port discovery for early MCP analysis | E8+ / step 7 | EP-013 |

## Iteration Index

| Iteration | Scope | Decisions | Evolution points | Memos | History |
| :--- | :--- | :--- | :--- | :--- | :--- |
| E1 | Architecture recovery of Elven-Forge, S1-S4 | AD-001 to AD-010 | VP-001 to VP-004 / EP-001 to EP-006 | 3 new + 3 inherited | [E1](History/E1%20Architectural%20Analysis.md) |
| E2 | Domain management, inception lifecycle and project start, S1-S3 | AD-011 to AD-013 | VP-005 / EP-007 to EP-008 | 3 new | [E2](History/E2%20Architectural%20Analysis.md) |
| E3 | Construction slice, context recovery and active-step resolution, S1-S3 | AD-014 to AD-016 | VP-006 / EP-009 | 3 new | [E3](History/E3%20Architectural%20Analysis.md) |
| E4 | Flow extension, method parity and revision-pinned install/update, S1-S3 | AD-017 to AD-019 | VP-007 / EP-010 | 3 new | [E4](History/E4%20Architectural%20Analysis.md) |
| E5 | Transition boundary, CLI porting and publication gate, S1-S3 | AD-020 to AD-022 | VP-008 / EP-011 | 3 new | [E5](History/E5%20Architectural%20Analysis.md) |
| E6 | Status query, approval evidence and slice-to-full upgrades, S1-S8 | AD-023 to AD-025 | VP-009 / EP-012 | 3 new | [E6](History/E6%20Architectural%20Analysis.md) |
| E7 | Early quality feedback, strict policy and local Sonar bridge, S1-S4 | AD-026 to AD-028 | VP-010 / EP-013 | 3 new | [E7](History/E7%20Architectural%20Analysis.md) |

## Validation Checklist

- [x] Every driver has a measure, a source iteration and at least one decision
- [x] Driver ids (`Drv-##`) are unique and never reused; no iteration-local factor id is used here
- [x] Decisions, variation points and evolution points live only in `Architectural Decisions.md`
- [x] Per-iteration factor tables and narratives live only in `Architectural Analysis History`
- [x] Every open issue names a target and a reference
