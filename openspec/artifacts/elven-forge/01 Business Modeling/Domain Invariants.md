# Domain Invariants

> Single owner of the **testable constraints** of the domain. Ids are stable: they are never
> reused and never renumbered, because Operation Contracts, the design and the tests consume them.

- [Domain Model](./Domain%20Model.md)
- [Domain Semantics](./Domain%20Semantics.md)

## Purpose

An invariant here is a verifiable constraint on the Elven-Forge domain: something that must hold for the
process, the memory, validation or extension to be correct. It is not a use case flow, not a user
interface rule and not a persistence or implementation choice. Downstream artifacts cite the ids (`I##`)
instead of restating the constraint.

## How to Read This Table

| Column | Meaning |
| :--- | :--- |
| `#` | Stable identifier. Never reused; retired ids are listed at the end. |
| `Invariant` | One verifiable statement. No use case flow, no interface, no technology. |
| `Scope` | Affected use cases; the filtering key for design and tests. |
| `Source` | Normative origin: `RULE##` from `domain-rules.md`, or `Decision E##` for a product or iteration decision. |
| `Verification` | Minimum level that can prove it: `unit`, `integration`, `acceptance`, `static` or `audit`. |
| `Status` | `Active` or `Retired`. |

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | Initial invariant registry I1-I24 recovered from the implementation. | js-rom |
| E2 draft | 2026-12-16 | Added I25-I29 for domain management, schema resolution, inception closure and project start; no ids renumbered or retired. | js-rom |
| E3 draft | 2026-12-17 | Added I30-I35 for current step resolution, undeclared construction steps and recovery boundaries; no ids renumbered or retired. | js-rom |
| E4 draft | 2026-12-17 | Added I36-I41 for flow extension/manifest alignment, method parity and installation/update revision rules; no ids renumbered or retired. | js-rom |
| E5 draft | 2026-12-17 | Added I42-I46 for transition gap/evidence, CLI portability and publication revision rules; no ids renumbered or retired. | js-rom |
| E6 draft | 2026-12-17 | Added I47-I48 for read-only process status and consultable approval evidence; no ids renumbered or retired. | js-rom |
| E7 draft | 2026-12-17 | Added I49-I51 for early quality scope, strict blocking policy and read-only bridge/final gate boundary; no ids renumbered or retired. | js-rom |
| E8 draft | 2026-12-17 | Added I52-I55 for cross-references, documentation metamodel and end-to-end traceability; no ids renumbered or retired. | js-rom |
| C1 implementation | 2026-12-18 | Construction phase implemented: retires I31 (superseded by I56) and adds I56 for the construction flow and deployability gate; no other ids renumbered. | js-rom |
| E8 refinement | 2026-12-18 | Added I57-I62 for the concrete artifact-type dependency graph and its projection to generic TraceNode/TraceLink; no ids renumbered or retired. | opencode + User |

## Invariants

| # | Invariant | Scope | Source | Verification | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| I1 | A gate belongs to a phase and a step declared in the gates manifest; a token that matches no step of the phase is not valid. | UC06 | Decision E1-4 | unit | Active |
| I2 | A legacy gate alias normalizes to the canonical token form without renaming what the user wrote. | UC06 | Decision E1-4 | unit | Active |
| I3 | A step can only be approved when it is the current step; a token for a later step is rejected as out of order. | UC06, UC03 | Decision E1-4 | integration | Active |
| I4 | Recording the same approval twice does not create a second entry for the same phase and step. | UC06 | Decision E1-5 | unit | Active |
| I5 | Every approval records phase, step, canonical token and date, and carries the draft and persisted hashes when they exist. | UC06, UC11 | Decision E1-5 | integration | Active |
| I6 | Every step has exactly one declared step contract, and the orchestrator loads only the contract of the current step. | UC03 | Decision E1-9 | static | Active |
| I7 | An iteration belongs to one phase and at most one iteration per domain is active at a time. | UC03 | Decision E1-11 | integration | Active |
| I8 | The ledger records each iteration with status, dates, reliability and whether it counts for the average; a closed iteration is never reopened. | UC03, UC16 | Decision E1-11 | static | Active |
| I9 | A domain directory is resolved from the router; it holds the domain config, the state and the journal. | UC08, UC11 | Decision E1-1 | integration | Active |
| I10 | An artifact path resolves as `{artifacts_root}/{path}` with `artifacts_root` relative to the repository root; empty means the domain directory. | UC11 | Decision E1-2 | integration | Active |
| I11 | If a placeholder has no value the path is not resolvable and an explicit file is required; the system never invents a path. | UC11, UC10 | Decision E1-3 | unit | Active |
| I12 | An approved artifact becomes persisted only when its file exists at the resolved path; an incomplete batch leaves unwritten artifacts unmarked. | UC11 | Decision E1-6 | integration | Active |
| I13 | The state holds no history: the evidence of every step lives in the journal of its iteration. | UC03, UC06, UC11 | Decision E1-7 | static | Active |
| I14 | The journal is append-only and its index is derived; a step note or artifact note is never edited once written. | UC03, UC11 | Decision E1-7 | audit | Active |
| I15 | An artifact id is unique inside a domain and belongs to exactly one discipline of the active schema. | UC11, UC08 | Decision E1-12 | static | Active |
| I16 | A persisted artifact has one master path per iteration: no iteration folders and no delta merge. | UC03, UC11 | Decision E1-6 | static | Active |
| I17 | An iteration-scoped artifact resolves to a new file per iteration through its placeholders. | UC03, UC11 | Decision E1-3 | static | Active |
| I18 | Validation separates errors from warnings; a failed declared check is an error, never a warning. | UC10, UC03 | Decision E1-8 | integration | Active |
| I19 | A declared check evaluates the artifact the step produces or the artifacts it binds to; no declared check is skipped silently. | UC10 | Decision E1-8 | integration | Active |
| I20 | A rubric referenced by a step exists under the rubrics area and its verdict is advisory unless the step or the navigator makes it blocking. | UC10, UC06 | Decision E1-8 | static | Active |
| I21 | Schema seed and host copies stay byte-identical except line endings or BOM; any content difference blocks the change. | UC16 | Decision E1-10 | static | Active |
| I22 | Every artifact id a step declares as produced exists in the active schema, and manifests stay aligned with the schema. | UC03 | Decision E1-9 | static | Active |
| I23 | An adapter exposes the CLI surface (commands, skills, subagents) without changing any step contract. | UC13 | Decision E1-13 | static | Active |
| I24 | Every skill declares its identity (name, description, version) in front matter and is resolved from the domain catalog. | UC12, UC13 | Decision E1-14 | static | Active |
| I25 | A session pins at most one active domain; a pin to an unknown domain fails without falling back to another domain. | UC08 | Decision E2-1 | integration | Active |
| I26 | The router holds one entry per registered domain and each entry points to its config file; an unregistered domain is not resolved. | UC08, UC01 | Decision E2-1 | static | Active |
| I27 | A registered domain declares an active schema; if that schema does not exist, domain resolution fails. | UC08, UC01 | Decision E2-1 | integration | Active |
| I28 | An inception iteration closes only after every approved artifact of its batch is verified persisted; an incomplete batch blocks the handover. | UC02 | Decision E2-2 | integration | Active |
| I29 | Starting a project registers the domain in the router and initializes its state before the first step is offered. | UC01, UC02 | Decision E2-3 | integration | Active |
| I30 | An active step is `current_step` while it remains in `pending_steps`; otherwise it is the first step in `pending_steps`; when `pending_steps` is empty, no step is active. | UC09, UC03, UC02 | Decision E3-1 | integration | Active |
| I32 | Recovery resolves the active domain through the router and session binding before reading memory; an ambiguous or unknown binding fails and no other domain's state, journal or artifacts are read. | UC07, UC08 | Decision E3-2 | integration | Active |
| I33 | Recovery does not modify domain state, approvals, artifacts or journal; only the derived artifact index may be regenerated. | UC07 | Decision E3-2 | integration | Active |
| I34 | Recovery reports the active step, pending and approved steps, the latest approvals and the last two journal entries, or all entries when fewer exist. | UC07 | Decision E3-2 | integration | Active |
| I35 | A missing journal index or artifact index does not block recovery: the journal index is rebuilt or the journal directory is read directly, and the artifact index is regenerated only when a step needs it. | UC07 | Decision E3-2 | integration | Active |
| I36 | A flow extension keeps the readable flow map and the machine manifest aligned: both declare the same step identifiers and gates; a new step is not valid until its contract exists and both views list it. | UC12, UC14 | Decision E4-1 | static | Active |
| I37 | Every step contract contains the six required sections (Inputs, Output contract, Preconditions, Rubric, Evidence required, Anti-patterns), and every artifact id a step declares as produced exists in the active schema. | UC12 | Decision E4-1 | static | Active |
| I38 | A missing file or a content difference between the project schema copy and the seed mirror is a parity error; a line-ending or BOM difference is a format warning and does not block parity. | UC14 | Decision E4-2 | integration | Active |
| I39 | A parity check reports findings separately by path and kind (missing, content, format); a non-green parity blocks a method change from being considered finished. | UC14 | Decision E4-2 | integration | Active |
| I40 | An installation pins one submodule revision; installing or updating moves method and execution to the same revision without rewriting existing domain artifacts. | UC15 | Decision E4-3 | integration | Active |
| I41 | An installed method can be compared with the revision the method declares; installed and declared revisions match for a consistent installation and a mismatch is reported rather than silently resolved. | UC15 | Decision E4-3 | integration | Active |
| I42 | Transition has no declared manifest or step contracts in v1, so it offers no executable transition steps and cannot approve transition gates until EP-005 defines them. | UC05 | Decision E5-1 | static | Active |
| I43 | Each transition delivery step (deployment, migration, training, stabilization) requires its own approval and evidence before the transition can record what was delivered. | UC05 | Decision E5-1 | integration | Active |
| I44 | Porting to another CLI maps commands, skills and subagents to an adapter and passes only when every step executes with the same contract as the reference adapter; step contracts are not changed per CLI. | UC13 | Decision E5-2 | integration | Active |
| I45 | A publication is declared only from a MethodRevision with green parity and a closed iteration with its ledger and history evidence; it leaves one tagged revision for consumers. | UC16 | Decision E5-3 | integration | Active |
| I46 | A publication tag identifies one coherent and reproducible MethodRevision; republishing never rewrites an existing publication tag. | UC16 | Decision E5-3 | audit | Active |
| I47 | A process status query reports the active domain, phase, iteration, active and pending steps and pending artifacts from the current state; with several active domains it names the active one and lists the others without changing selection or mutating state, journal, artifacts or approvals. | UC17 | Decision E6-1 | integration | Active |
| I48 | Approval evidence is a consultable read-only record of approved steps with phase, step, canonical token, date and related journal decisions; querying it is derived on read and never mutates approvals, journal or state. | UC18 | Decision E6-2 | integration | Active |
| I49 | Early quality findings are scoped to files and lines changed by the iteration; findings on untouched legacy lines are reported as debt and never block the iteration. | E7-S1, E7-S3 | Decision E7-1 | integration | Active |
| I50 | Under blocking quality policy, any new non-allowlisted finding of type BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL blocks progression regardless of severity; an allowlist entry applies only to its exact rule#component:line with rationale, approver and date. | E7-S1, E7-S3 | Decision E7-2 | integration | Active |
| I51 | Early quality feedback is read-only local MCP analysis through SonarQube for IDE Connected Mode and never replaces the final server quality gate; an unavailable bridge is recorded as skipped and never as a pass. | E7-S1, E7-S2 | Decision E7-3 | integration | Active |
| I52 | Every TraceLink connects two existing TraceNode instances with source and destination; no orphan links or links to missing nodes exist, and cross-references between diagrams use `package.name` aliases without duplicating external attributes. | E8-S1, E8-S2, E8-S3 | Decision E8-1, E8-3 | static | Active |
| I53 | Every DocumentArtifact declares its type/format in the documentation metamodel and its path; all `.md` artifacts, including those under `03 Design/Data Model`, are traceable documentation instances when present. | E8-S2, E8-S4 | Decision E8-4 | static | Active |
| I54 | DocumentationMetamodel distinguishes metamodel level (ArtifactDefinition/Schema/Discipline and metamodel definitions) from instance level (Artifact/DocumentArtifact/.md documents); the Data Model includes itself as a self-referential instance without level ambiguity. | E8-S4 | Decision E8-4 | static | Active |
| I55 | In the covered scope every design, test or code TraceNode has at least one upward TraceLink to a requirement or ProblemIdea, and every requirement has at least one downward link to design/test/code or an explicit deferral rationale. | E8-S3 | Decision E8-3 | static | Active |
| I56 | Construction declares its own manifest and step contracts: every iteration designs and verifies one fully dressed use case plus one deployment/environment task as a master-only delta over the architecture baseline, and its iteration verification accepts only READY with every deployment task DONE or approved DEFERRED. | UC04 | Decision C1-1 | static | Active |
| I57 | Every ArtifactType has a unique name and belongs to exactly one discipline and one phase. | E8-S3 | Decision E8-5 | static | Active |
| I58 | Every ArtifactDependency connects two existing ArtifactType instances with source and target; no dependency points to a missing type. | E8-S3 | Decision E8-5 | static | Active |
| I59 | Every ArtifactDependency is directed from the consumer artifact type to the provider artifact type and is backed by at least one DependencyEvidence record. | E8-S3 | Decision E8-5 | audit | Active |
| I60 | Every ArtifactDependency declares targetCardinality ONE or MANY; a single evidence instance never establishes cardinality ONE. | E8-S3 | Decision E8-5 | static | Active |
| I61 | Self-dependencies and cycles in the artifact dependency graph are preserved when supported by evidence; traversal never discards or rewrites them as a strict tree. | E8-S3 | Decision E8-5 | static | Active |
| I62 | Every ArtifactType projects to one generic TraceNode and every ArtifactDependency projects to one generic TraceLink, preserving source, target and relation. | E8-S3 | Decision E8-5 | static | Active |

## Retired or Unassigned Identifiers

| # | Status | Note |
| :--- | :--- | :--- |
| I31 | Retired | Superseded by I56 (Decision C1-1): construction now has a declared manifest, step contracts and gates. |

## Validation Checklist

- [x] Every row has a stable id, a scope, a source and a verification level
- [x] Ids are unique and in ascending order; none is renumbered or reused
- [x] Every `RULE##` cited exists in `domain-rules.md` (no RULE## cited in E1/E2/E3/E4/E5/E6/E7/E8; sources are Decision E1-##, Decision E2-##, Decision E3-##, Decision E4-##, Decision E5-##, Decision E6-##, Decision E7-## and Decision E8-##)
- [x] Every `Decision E##` cited exists in the Domain Model decisions table
- [x] No row restates a use case flow or an implementation choice
- [x] Retired and unassigned ids are documented in the last section
