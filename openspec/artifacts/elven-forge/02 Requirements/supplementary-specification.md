# Supplementary Specification

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Inception draft | 2026-12-09 | First draft, recovered from the implementation. | js-rom |
| E1 refinement | 2026-12-15 | Adds R-04 (session isolation) and maps open issues to evolution points EP-001 to EP-006. | js-rom |
| E2 refinement | 2026-12-17 | Aligns U-01 with explicit domain selection, adds F-04/F-05, U-03 and R-05 for the E2 scope; adds EP-007 and EP-008. | js-rom |
| E3 refinement | 2026-12-17 | Adds F-06 (active-step resolution) and F-07 (construction capability boundary), refines U-01 and R-03 (read-only recovery and index fallback) and adds EP-009 to open issues. | js-rom |
| E4 refinement | 2026-12-17 | Refines S-01 parity (content vs format, findings by path) and S-02 flow extension; adds F-08 revision-pinned installation/update and EP-010. | js-rom |
| E5 refinement | 2026-12-17 | Adds F-09 (transition capability boundary), R-06 (publication gate) and S-05 (CLI porting conformance), refines F-03 and U-01 with transition/porting/publication results and adds EP-011. | js-rom |
| E6 refinement | 2026-12-17 | Adds F-10 (read-only process status query), R-07 (consultable approval evidence) and S-06 (slice-to-full upgrade preserving contracts) and adds EP-012 to open issues. | js-rom |
| E7 refinement | 2026-12-17 | Adds F-11 (early quality feedback loop), R-08 (strict new-code blocking policy and exact allowlist), S-07 (local Sonar MCP bridge preserving final server gate) and EP-013 to open issues. | js-rom |
| C1 refinement | 2026-12-18 | Implements F-07 (construction manifest, iteration model and deployability gate), keeps the constructionNotAvailable guard for missing manifests and narrows EP-005 to transition. | js-rom |

## Introduction

This document captures all requirements for **Elven-Forge** that are not fully expressed in use cases. The analysis is organized as FURPS+ factor tables to make trade-offs explicit and traceable.

## Table Conventions

- **Measures and Quality Scenarios:** measurable criteria plus source, stimulus, environment, response and response measure.
- **Variability:** expected variation across projects, CLIs, operating systems and releases.
- **Impact on Stakeholders and Other Factors:** who is affected and cross-factor impacts.
- **Priority for Success:** `Critical`, `High`, `Medium`, `Low`.
- **Difficulty / Risk:** `High`, `Medium`, `Low` plus a short reason.

## F - Functionality (Cross-Cutting)

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| F-01 Evidence and traceability of the process | Scenario: when a step is approved, the system records phase, step, canonical token and date; querying the record returns it verbatim. | Varies by phase: batch in inception, per step in elaboration | Enables audit; may slow the flow if recording fails | Critical | Low - append-only journal |
| F-02 Declarative artifact validation | 100% of gated steps either declare checks or record an explicit deferral. Scenario: a step whose artifact misses a required heading fails validation. | Checks vary per step; per-instance artifacts depend on external inputs | Protects quality; resolution gaps force manual validation | Critical | Medium - placeholder resolution |
| F-03 CLI portability | Scenario: a new adapter executes the same step contracts with the same tokens. | Varies per CLI surface | Keeps the method independent from a vendor | High | Medium - adapter contract undocumented |
| F-04 Inception batch closure and handoff | Scenario: inception closes only when every approved artifact of its batch is persisted and `batchComplete=true`; an incomplete batch blocks the handoff and reports pending artifacts. | Varies by phase batch policy | Protects the inception-to-elaboration handoff | Critical | Medium - batch consistency |
| F-05 Deterministic project bootstrap | Scenario: `startProject` registers one domain entry, copies the seed and initializes state before returning the first step; duplicate domain or unknown stack rejects without side effects. | Varies by repository stack | First-run trust; prevents partial setup | High | Medium - stack detection profile |
| F-06 Active-step resolution | Scenario: resolving state returns `current_step` while pending, otherwise the first pending step, and `noPendingStep` when `pending_steps` is empty; only that step's contract is loaded. | Varies by state shape and tailoring | Bounds context and gives every step one routing rule | Critical | Low - rule over state (I30) |
| F-07 Construction phase flow and deployability gate | Scenario: construction declares its own manifest and step contracts; each iteration designs and verifies one fully dressed use case plus one deployment/environment task, and its iteration verification accepts only READY with every D task DONE or approved DEFERRED; a phase without manifest returns `constructionNotAvailable(phase)` without creating Step, Approval, Artifact or JournalEntry. | Varies by phase manifest availability and project tailoring | Turns the documented construction gap into an executable, evidence-gated phase; costs a new manifest, contracts and verification section | High | Medium - construction manifest and tests (AD-029, I56) |
| F-08 Revision-pinned installation and update | Scenario: install pins the submodule to a MethodRevision bringing method and execution in the same revision; update preserves existing domain artifacts; verifyInstallation reports consistent or mismatch. | Varies by consumer project and pinned revision | Adoption path; protects consumer domain history | Critical | Medium - install automation pending (EP-010) |
| F-11 Early quality feedback loop | Scenario: `runEarlyQualityCheck(changedPaths)` returns early findings for changed test and production lines via the read-only local MCP/IDE bridge; a blocking finding repeats the microcycle until fixed or exact-allowlisted; an unavailable bridge is skip/warning and never PASS. | Varies by changed files, editor binding and port | Corrects issues while changes are small; keeps final server gate authoritative | High | Medium - local MCP/IDE dependency (AD-026, I49, I51) |

## U - Usability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| U-01 Actionable errors | Scenario: an unknown domain lists the registered ones; several active domains without selection return `activeDomainRequired`; an unknown session pin fails without fallback; invalid config returns `invalidDomainConfig`; construction without manifest returns `constructionNotAvailable(phase)`. | Varies by failure class | Reduces dead ends; costs message work | High | Low |
| U-02 Controlled friction | 0 artifact writes before an approval gate. Scenario: asking to skip a gate requires explicit confirmation. | Varies by skill | Protects judgment; may feel slow | High | Medium - discipline depends on the agent |
| U-03 Explicit active-domain selection | Scenario: with several active domains and no pin, resolution refuses to choose silently and requires an explicit selection. | Varies by active domains and sessions | Prevents cross-domain writes | High | Medium - session binding file |

## R - Reliability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R-01 State integrity | Scenario: recording the same gate twice leaves exactly one approvals block and one entry. | Independent of phase | Silent data loss if broken; affects auditing | Critical | High - proven defect |
| R-02 Persistence without loss | Scenario: a write failure marks only the affected artifact and reports an incomplete batch. | Varies by filesystem and OS | Prevents half-persisted state | Critical | High - no transactions |
| R-03 Compaction recovery | Scenario: after compaction or a new session, recovery resolves the active domain, reads state and the last two journal entries (or all if fewer) in at most three reads, reports active, pending and approved steps and latest approvals, and modifies no state, artifact or journal; a missing journal index is rebuilt or read from the directory. | Independent of phase; journal index may be absent | Without it, sessions restart from scratch; recovery must stay read-only | High | Medium - read-only boundary and index fallback (I32-I35) |
| R-04 Session isolation with several active domains | Scenario: two sessions pinned to different active domains resolve their own domain with no flag; a pin to an unknown domain fails without falling back. | Varies by number of active domains and sessions | Prevents cross-domain writes; adds a session binding file per session | High | Medium - session-keyed file under `.atl` |
| R-05 Inception batch closure integrity | Scenario: an incomplete inception batch leaves the failed artifact in `approved`, reports `pendingArtifacts` and blocks `closeInception`; retry writes only pending artifacts. | Varies by batch size and filesystem | Prevents half-persisted phase handoff | Critical | High - no global transaction |
| R-08 Strict new-code blocking policy | Scenario: under blocking policy, any new non-allowlisted BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL blocks regardless of severity; untouched legacy lines do not block; allowlist requires exact rule#component:line with rationale, approver and date. | Varies by finding type, severity and allowlist | Prevents new debt; makes exceptions auditable | High | Medium - exact allowlist and regression tests (AD-027, I50) |

## P - Performance

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| P-01 Context cost per step | At most one step contract is loaded per step; later steps are not read. | Varies by step size | Bounds token use; competes with completeness | High | Low |
| P-02 Validation time | A step validates in under 2 seconds on a 44-artifact domain. | Varies by artifact count | Keeps the loop tight | Medium | Low |
| P-03 Resolution time | Domain resolution including the router read stays under 100 ms. | Varies by domain count | Negligible | Low | Low |

## S - Supportability

| Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| S-01 Seed mirror and flow parity | Scenario: host schema and seed mirror compare byte-wise except EOL/BOM and FlowMap/FlowManifest/contracts stay aligned; missing or content differences fail with findings by path, format differences only warn. | Varies by project checkout and phase tree | Guarantees the distributed method and flow definitions are the ones in use | Critical | Medium - dual schema/flow scope (VP-007) |
| S-02 Method extensibility | Scenario: adding a step, skill or rubric updates contract, FlowMap, FlowManifest and gates without code changes; mismatched ids or incomplete contracts reject without partial state. | Varies by step or skill/rubric kind | Lowers cost of evolution; protects method coherence | High | Medium - parity burden |
| S-03 Flow observability | Gate and validation runs are recorded as events; the flow audit reconstructs days per step. | Varies by project | Enables process improvement | Medium | Medium - metrics baseline missing |
| S-04 No external dependencies | Runtime requires only the Python standard library. | Independent of project | Zero installation; may limit libraries | High | Low |
| S-07 Local Sonar MCP bridge with authoritative server gate | Scenario: official MCP Server stdio (`ide,rules`, read-only, user token, IDE port) analyzes changed files through SonarQube for IDE Connected Mode; final server scanner + `quality_report.py` gate runs at 14B/14D; local config has no secrets in git. | Varies by Windows/Linux, IDE port and binding | Same-profile feedback without replacing closure gate | High | Medium - local dependency and tool pinning (AD-028, I51) |

## + - Constraints and External Factors

| Subcategory | Factor | Measures and Quality Scenarios | Variability | Impact on Stakeholders and Other Factors | Priority for Success | Difficulty / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Implementation constraints | + Technology: Python 3 standard library only | Scenario: a checkout runs every script with no install step. | Varies by Python minor version | Limits libraries; keeps portability | Critical | Low |
| Distribution | + Git submodule, no package registry | Scenario: a consumer pins a revision and inherits method and execution. | Varies by host repo | Couples release to git | Critical | Low |
| Environment | + Windows and Linux, paths with spaces and accents | Scenario: a domain under a path with accents resolves and persists correctly. | Varies by filesystem | Encoding bugs surface here | High | Medium |
| Legal/regulatory | + MIT license, no formal certification | The method eases audit but does not certify compliance. | Varies by adopter | Adopters keep responsibility | Medium | Low |
| Interfaces | + Agent CLI contract (reference adapter: OpenCode) | Scenario: commands and subagents map onto the adapter surface. | Varies per CLI | Portability depends on it | High | Medium |

## Open Issues and Follow-ups

- R1 path containment is not implemented (EP-001).
- R2 placeholders for per-instance artifacts are not expanded automatically (EP-002).
- R4 batch persistence has no rollback; idempotent retry is assumed sufficient (AD-004, EP-006).
- R5 inception approvals carry `draft_hash: null`; aggregate hash is EP-004 (AD-010).
- State structural validation: duplicate keys are read silently (EP-003).
- Transition manifests are pending (EP-005); the construction manifest, contracts and gates are implemented (AD-029, I56).
- Automated recovery and active-step resolution helper is not a script (EP-009).
- Flow-extension scaffolding, install/update automation and release governance are pending (EP-010).
- Adapter porting descriptor and conformance checker are pending (EP-011).
- Executable read-only query/report tooling for process status and approval evidence is pending (EP-012).
- Automatic post-edit hook and IDE port discovery for early MCP analysis are pending (EP-013).
- Metrics baseline for the business success criteria is not defined (E2 step 18).
- Open-source governance model is not decided.
- Router structural validation for duplicate entries and malformed config is not implemented (EP-007).
- Stack detection profiles for additional repository and CLI types are pending (EP-008).
