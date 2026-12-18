# Domain Semantics

> Single owner of the **meaning** of the domain. Structure (classes, attributes, associations)
> belongs to the Domain Model; testable constraints belong to the Domain Invariants and are
> cited by id (`I##`), never restated here.

- [Domain Model](./Domain%20Model.md)
- [Domain Invariants](./Domain%20Invariants.md)

## Purpose

This artifact owns the meaning, lifecycle and behavior of the concepts in the Domain Model. It refuses
to own structure (classes, attributes, associations) and testable constraints, which belong to the
Domain Invariants and are only cited here by id. Ownership rule: one statement, one owner.

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E1 draft | 2026-12-15 | First semantics of the Elven-Forge domain: Process, Memory, Validation and Extension. | js-rom |
| E2 draft | 2026-12-16 | E2 delta scoped to S1-S3: Router, SessionBinding, domain resolution lifecycle, project start and inception closure. | js-rom |
| E3 draft | 2026-12-17 | E3 delta scoped to S1-S3: active step lifecycle, construction phase gap, working memory, derived indexes and recovery meaning. | js-rom |
| E4 draft | 2026-12-17 | E4 delta scoped to S1-S3: flow map/manifest meaning, seed mirror, parity check and findings, method revision and installation/update semantics. | js-rom |
| E5 draft | 2026-12-17 | E5 delta scoped to S1-S3: transition delivery meaning, adapter portability and publication of a method revision. | js-rom |
| E6 draft | 2026-12-17 | E6 delta scoped to S1-S2: read-only process status view and approval evidence record; slice upgrades reuse existing semantics. | js-rom |
| E7 draft | 2026-12-17 | E7 delta scoped to S1-S4: early quality findings, strict policy and allowlist semantics; read-only MCP bridge and final gate boundary. | js-rom |
| E8 draft | 2026-12-17 | E8 delta scoped to S1-S4: General Model centered on Proceso with package.name cross-references, per-subdomain cross-references, Trazabilidad subdomain and documentation data metamodel with .md artifacts. | js-rom |
| E8 refinement | 2026-12-18 | Split generic `Trazabilidad` from concrete `TrazabilidadArtefactos`: artifact-type dependency graph, evidence, and ProblemIdea/PlanTask moved to the concrete subdomain; generic TraceNode/TraceLink reused. | opencode + User |
| E8 refinement 2 | 2026-12-18 | Partitioned the artifact dependency graph into `ArtefactosNegocio`, `ArtefactosDiseno`, `ArtefactosUI` and `ArtefactosPruebas`; cross-domain dependencies use `package.name` cross-references. | opencode + User |
| E8 refinement 3 | 2026-12-18 | Artifact subdomain diagrams keep only outgoing cross-references to other artifact subdomains; incoming cross-references were removed. | opencode + User |

## Related Invariants

| Section | Related invariants |
| :--- | :--- |
| Proceso Semantics | I1, I2, I3, I4, I5, I6, I7, I8, I28, I30, I31, I36, I42, I43, I47 |
| Memoria Semantics | I9, I10, I11, I12, I13, I14, I15, I16, I17, I25, I26, I27, I29, I32, I33, I34, I35, I38, I43, I47, I48 |
| Validación Semantics | I18, I19, I20, I21, I22, I36, I37, I38, I39, I49, I50, I51 |
| Trazabilidad Semantics | I52, I53, I54, I55 |
| Trazabilidad de Artefactos Semantics | I52, I57, I58, I59, I60, I61, I62 |
| Extensión Semantics | I23, I24, I40, I41, I44, I45, I46 |

## Proceso Semantics

- **Phase** is one of the four Unified Process stages; it owns an ordered set of steps and the iterations
  that run through them.
- **Iteration** is a timeboxed run of a phase. It starts when the phase opens or the previous iteration
  closes, and records its status until it is closed; a closed iteration is not reopened (I7, I8). Its
  steps are those declared by the phase manifest and step contracts; a phase without them has no
  executable steps, as happens with construction in v1 (I31, EP-005).
- **Step** is one unit of work inside a phase: it has a stable id, a title and its own step contract, and
  it is the unit that the navigator approves or rejects. Within an iteration one step is active at a
  time: the current step stays active while pending; once it leaves pending, the first pending step
  becomes active (I30).
- **Gate** is the approval checkpoint declared by a step. It speaks the canonical token language; the user
  may write a legacy alias and the system normalizes it without renaming what the user wrote (I1, I2).
- **Approval** is the fact that a human accepted a step at a moment. It belongs to one phase and one step,
  and it may carry the hash of the approved draft and of what was persisted. Approving and persisting are
  separate acts: approval changes what is accepted, not what exists on disk; a step is approved only in
  order (I3, I4, I5).
- **Budget** is the procedural allowance for a step or a phase (tokens, tool calls, wall clock). It is a
  guide for the driver, not a stored constraint on the work.

- **FlowMap and FlowManifest** describe one Phase in two aligned views: FlowMap is the readable map of steps and gates, FlowManifest is the machine-readable configuration declaring the same step identifiers and gates; a phase may have neither, as construction in v1, and a flow extension must keep both aligned (I36, I31).
- **Inception closure** means the phase hands over to elaboration only after every approved artifact of its batch is verified persisted; an incomplete batch blocks the closure (I28).

- **Transition and DeliveryStep**: Transition is the delivery preparation of built software; it conducts delivery steps for deployment, migration, training and stabilization, each requiring its own approval and evidence before a DeliveryRecord states what was delivered. v1 has no transition manifest or step contracts, so it offers no executable steps until EP-005 (I42, I43).

- **ProcessStatus** is the read-only answer to where the work is: it reports the active domain, phase, iteration, active and pending steps and pending artifacts; with several active domains it names the active one and lists the others without changing the selection or mutating state (I47).
- **Cross-references**: the General Model shows `Proceso` with incoming and outgoing cross-references to other subdomains using `package.name` aliases; subdomain diagrams mirror the cross-references they declare without duplicating structure, and concrete artifact subdomains keep only outgoing cross-references (I52, I53).

## Memoria Semantics

- **Domain** is a product line registered in the router. Its namesake directory holds the domain config,
  the state and the journal; it lives where the router entry says, not necessarily under `openspec/`
  (I9, I10). Its working memory is the live position of work (phase, iteration, active and pending steps,
  latest approvals and summary); recovery reads it first (I13, I34).
- **Schema** is the authority for artifact layout: which artifact ids exist, under which discipline and
  path, and with which template and instruction (I15).
- **SeedMirror** is the copy of the active Schema, its templates and flow files shipped with the method
  revision in the submodule; it is what a consumer project receives on install and what parity
  compares against the project copy (I21, I38).
- **Discipline** groups artifact definitions for a phase or concern; it is a schema concept, not a folder
  convention (I15).
- **ArtifactDefinition** is the schema-level concept of an artifact: its id, path pattern, template,
  instruction and prerequisites. It exists once per schema, independent of any domain.
- **Artifact** is the domain-level instance of an ArtifactDefinition: its status in the lifecycle
  (not_started, in_progress, approved, persisted, refined) and the step that created it. A path is
  resolvable only when every placeholder has a value; otherwise the artifact needs an explicit file (I11,
  I16, I17).
- **JournalEntry** is the episodic memory of an iteration: a step note or an artifact note with its
  evidence. It is append-only and belongs to exactly one iteration; the journal index is derived (I13, I14).
- **JournalIndex** is the derived list of journal entries for an iteration; it can be rebuilt from the
  journal directory and its absence does not lose history (I14, I35).
- **ArtifactIndex** is the derived inventory of artifacts with resolved paths, content hashes and journal
  links; it is optional and regenerated only when a step needs it (I33, I35).
- **Recovery** is the read-only reconstruction of the working context: it resolves the active domain,
  reads working memory and the last two journal entries, and optionally refreshes the artifact index. It
  reports the active step and where work stopped without altering state, approvals, artifacts or journal
  (I32, I33, I34).
- **Ledger** is the cross-iteration record: planned and actual dates, scope, effective days, reliability
  and whether the iteration counts for the average.
- **Evidence** is what supports a claim: a path with line, a commit, or an executed command. It lives in
  the journal and in the artifacts; it is never invented.

- **Router and SessionBinding** are the meaning of domain management: the router records where each domain configuration lives and resolves the domain directory from there; a session may bind one active domain, and an unknown binding fails without falling back to another domain. An unregistered domain or a domain whose active schema does not exist cannot be resolved (I25, I26, I27).
- **Project start** registers the domain in the router and leaves its initial state initialized so that the first step can be resolved; the seed copy and stack detection happen before that first step is offered (I29).

- **DeliveryRecord** is the record of what was delivered in a transition; the domain keeps it as memory backed by the approvals and evidence of the delivery steps (I43).

- **ApprovalEvidence** is the consultable audit record of approvals: for each approved step it exposes phase, step, canonical token, date and related journal decisions; it is derived on read and never mutates approvals, journal or state (I48).

## Validación Semantics

- **Check** is a declared validation rule. It is attached to a step or shared by an artifact definition,
  and its outcome is an error or a warning; a declared check that fails is always an error (I18, I19).
- **Rubric** is the human-facing quality criteria of an artifact or step. It grades with weights and is
  advisory unless the step or the navigator promotes its verdict to blocking (I20).
- **Contract** is a cross-cutting agreement (roles, evidence, staging, handoff) that steps and skills obey.
  It is declarative: it describes what is required, not how it is implemented (I22).
- **Parity** is a correctness property of the method: host and seed schema copies stay identical up to
  line endings or BOM, the flow map, manifest and step contracts stay aligned, and each manifest stays
  aligned with the schema (I21, I22, I36, I37). A **ParityCheck** evaluates a scope and reports
  **ParityFinding** entries per path; missing or content differences are errors and line-ending or BOM
  differences are format warnings, so a non-green parity blocks the change from being considered
  finished (I38, I39).

## Extensión Semantics

- **Skill** is a portable capability loaded on demand by the orchestrator: a procedure for a discipline
  with a declared identity (name, description, version) (I24).
- **Adapter** carries the CLI-specific surface (commands, skills, subagents) so the step contracts stay
  independent of the tool. Porting the method to a new CLI is writing an adapter, not rewriting steps (I23).
- **Flow extension** is the declarative addition of a Step, Skill or Rubric to a Phase: it updates the
  Step contract, the readable FlowMap, the machine FlowManifest and the Gates while keeping produced
  artifact ids aligned with the active Schema (I36, I37).
- **MethodRevision** is a versioned snapshot of the method (schemas, steps, skills, adapters and seed
  copy); **Installation** is a consumer project's pinned submodule of that method. Installing or updating
  moves the Installation to a MethodRevision without rewriting existing domain artifacts, and the
  installed revision can be checked against the revision the method declares (I40, I41).

- **Adapter porting** maps the commands, skills and subagents of a CLI to an Adapter; a PortabilityCheck verifies that every step executes with the same Contract as the reference adapter, without changing step contracts per CLI (I23, I44).
- **Publication** declares that a MethodRevision is ready for third parties: it requires green parity and a closed iteration with ledger and history evidence and leaves a tagged revision for consumer projects; it is not a file copy (I45, I46).

- **Slice-to-full upgrades** reuse the existing SSD, Operation Contracts and Process Views of the slice; completing DSD and UCR adds design traceability without changing the original contract identifiers or removing TBD markers that still depend on EP-005.

## Quality Feedback Semantics

- **QualityFinding** is one reported static-analysis finding in the iteration slice: it identifies the rule, kind (BUG, VULNERABILITY, SECURITY_HOTSPOT or CODE_SMELL), severity, component path, line and whether it came from local IDE analysis or the server gate. Its lifecycle is reported, triaged, fixed or allowlisted; a finding disappears only when the next analysis no longer reports it or an exact allowlist entry justifies it (I49, I50).
- **QualityPolicy** states the scope and blocking behaviour: under the approved blocking policy, every new non-allowlisted finding of the four classes blocks progression regardless of severity, while findings on legacy lines not touched by the iteration remain debt and do not block (I49, I50). Early feedback is a local read-only projection; it never substitutes for the final server quality gate (I51).
- **QualityGate** is the evaluation result over a quality scope with its verdict; it aggregates the surviving findings after policy and allowlist checks for the iteration's new code. The gate at 14B/14D is authoritative for closure, while the early bridge only informs the microcycle loop (I50, I51).
- **QualityAllowlistEntry** records an exact-location decision (rule, component, line) with reason, approver and date; it justifies only that location and is not a blanket waiver for new code (I50).

## Trazabilidad Semantics

- **Cross-references between subdomains**: the General Model is centered on the `Proceso` module; references to other subdomains use explicit `package.name` aliases (`Memoria.Domain`, `Validacion.Contract`, `Extension.Publication`, `Trazabilidad.TraceNode`, `TrazabilidadArtefactos.ArtifactType`, etc.). Each subdomain diagram shows its own classes and the cross-references it declares without duplicating external attributes; concrete artifact subdomains render only outgoing cross-references to other artifact subdomains (I52, I62).
- **TraceNode** is the generic traceable node for any artifact or element (requirements, use cases, scenarios, contracts, domain concepts, invariants, rules, design artifacts, tests, code and `.md` documents); its `kind`, `phase`, `artifactPath`, `format` and `status` identify what it represents. **TraceLink** is a directed generic link between two `TraceNode` instances with a `relation` and optional rationale; links never point to missing nodes (I52). The generic subdomain defines this vocabulary but not the concrete method artifact types.
- **DocumentArtifact** is a documentation artifact instance (`.md`, `.plantuml`, etc.) with path, format, discipline and phase; all `.md` artifacts, including those under `03 Design/Data Model`, are traceable documentation instances when present (I53). **DocumentationMetamodel** is the self-describing metamodel of the documentation data layer represented by `03 Design/Data Model`: it defines artifact types, formats, paths and disciplines at metamodel level and includes the Data Model itself as a self-referential instance. Metamodel level (`Memoria.ArtifactDefinition`, `Memoria.Schema`, `Memoria.Discipline`, documentation metamodel definitions) and instance level (`Memoria.Artifact`, `DocumentArtifact`, `.md` files) must remain distinct (I53, I54).
- In the covered scope every design, test or code node traces back to at least one requirement or `ProblemIdea`, and every requirement traces forward to design/test/code or has an explicit deferral rationale (I55). The traceability graph is conceptual and read-only with respect to the artifacts it references.

## Trazabilidad de Artefactos Semantics

- **ArtifactType** is a kind of artifact or work product of the Elven-Forge method (for example `DomainModel`, `DomainSemantics`, `DomainInvariants`, `UseCase`, `SSD`, `OperationContract`, `UseCaseRealization`, `DataModel`, `TestPlan`, `AcceptancePlan`, `UnitTest`, `IntegrationTest`, `AcceptanceTest` or `ImplementationCode`). It has a name, discipline and phase, and is the node of the concrete dependency graph; it is materialized as a generic `TraceNode` (I57, I62).
- **Artifact subdomains** partition the concrete artifact dependency graph by discipline: `ArtefactosNegocio` (business modeling and requirements artifacts), `ArtefactosDiseno` (logical, architecture and data design artifacts), `ArtefactosUI` (design system, visual, interaction and technology mapping artifacts) and `ArtefactosPruebas` (test plans, tests, implementation code and iteration verification). Dependencies whose endpoints belong to different artifact subdomains are shown only as outgoing cross-references from the consumer artifact subdomain using a `package.name` alias; the target subdomain diagram does not duplicate the incoming edge and no external attributes are duplicated (I52, I58, I62).
- **ArtifactDependency** is a directed dependency between two `ArtifactType` values: the source artifact type mentions, consumes or relies on content defined or owned by the target artifact type. Direction is always `sourceArtifactType -> targetArtifactType`. The dependency records its `relation`, `targetCardinality` (`ONE` or `MANY`) and rationale, and is materialized as a generic `TraceLink` (I58, I60, I62). A source may depend on itself, and cycles are preserved when supported by evidence (I61).
- **DependencyEvidence** records the concrete evidence that justifies an edge: cited identifier family or values (`UC##`, `I##`, `RULE##`, `AD-##`, `D##`, `S#`, `PC`, `T-##`, `A-##`), document references, test-to-invariant mappings, feature tags, code imports or executable bindings, together with the artifact or locator where it appears. It is evidence of a dependency, not a separate identifier-resolution model. Every dependency has at least one evidence record (I59).
- **ProblemIdea** is the origin of the traceability chain: the problem or idea statement that justifies requirements and subsequent artifacts. **PlanTask** is a task of the Iteration Plan with id, scope, estimate and status; it belongs to `Proceso.Iteration` and is linked to the trace nodes it plans or verifies. Both concepts belong to the concrete subdomain, not to generic `Trazabilidad`; they use `TraceNode` when projected onto generic traceability (I52, I55).
- The concrete artifact dependency graph is read-only with respect to the artifacts it cites. Rebuilding it from artifact contents and evidence is deterministic and does not mutate the artifacts, definitions, tests or code it references.

## Validation Checklist

- [x] Every section describes meaning or behavior; no class list, no attributes, no associations
- [x] No invariant is restated: each formal constraint is cited as `I##`
- [x] No use case step sequence is repeated; behavior lives in the use case and its Operation Contracts
- [x] Every concept named here exists in the Domain Model
- [x] Vocabulary matches the Glossary; new terms are proposed for it
- [x] Related invariants table links every section to existing ids
