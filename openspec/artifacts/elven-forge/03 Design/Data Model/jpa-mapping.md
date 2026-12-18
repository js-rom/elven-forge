# JPA Mapping and Data Model Rationale

## Scope

- **Domain:** `elven-forge`
- **Iteration:** E8 (PASO 12 reopened by navigator)
- **Target:** documentation data layer / metamodel of Unified Process artifact documentation produced by the UP flow.
- **Not target:** business database schema of `registro-horario` or any product persistence.
- **Persistence target:** versioned filesystem repository (Markdown, YAML, PlantUML, JSON journal, git history), not a relational database.

## Source diagrams

- [data-model.plantuml](./data-model.plantuml) - master overview of cross-domain relationships.
- [process-data-model.plantuml](./process-data-model.plantuml) - phases, iterations, steps, gates, approvals, journal, ledger and plan tasks.
- [documentation-data-model.plantuml](./documentation-data-model.plantuml) - schemas, disciplines, artifact definitions, artifacts, documents and self-describing documentation metamodel.
- [traceability-data-model.plantuml](./traceability-data-model.plantuml) - problem ideas, trace nodes, trace links, test cases and code units.
- [artifacts-common-data-model.plantuml](./artifacts-common-data-model.plantuml) - shared revision history, validation checklist, source/trace references and artifact dependency tables.
- [artifacts-negocio-data-model.plantuml](./artifacts-negocio-data-model.plantuml) - detail tables for the 16 business and requirements artifacts.
- [artifacts-diseno-data-model.plantuml](./artifacts-diseno-data-model.plantuml) - detail tables for the 12 design artifacts.
- [artifacts-ui-data-model.plantuml](./artifacts-ui-data-model.plantuml) - detail tables for the 4 UI artifacts.
- [artifacts-pruebas-data-model.plantuml](./artifacts-pruebas-data-model.plantuml) - detail tables for the 8 test, code and verification artifacts.

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| E8 PASO 12 | 2026-12-17 | Initial documentation data model and persistence rationale for UP artifact documentation; no JPA runtime. | js-rom |
| E8 artifact data model | 2026-12-18 | Added common and per-subdomain artifact structure tables reverse-engineered from Logical View, with PK/FK mapping, shared-part ownership and artifact dependency persistence rationale. | opencode + User |

## Entity boundaries and ownership

| Entity / table | Boundary | Owner | Identifier | Lifecycle |
| :--- | :--- | :--- | :--- | :--- |
| `phases` | UP process | process | `phase_id` | Immutable catalog with ordered steps |
| `iterations` | UP process | process | `iteration_id` | One iteration record per phase/domain cycle |
| `steps` | UP process | process | `step_id` | Ordered within phase; current/pending in state |
| `gates` | UP process | process | `gate_id` | Declared by a step |
| `approvals` | UP process | process | `approval_id` | Append-only approval evidence; idempotent per phase/step |
| `journal_entries` | UP process | process | `entry_id` | Append-only; one JSON note per step/artifact |
| `ledger_iterations` | UP process | process | `ledger_iteration_id` | One ledger summary per iteration; closed iterations immutable |
| `plan_tasks` | UP process | process | `task_id` | Iteration-scoped task with scope ID, estimate and status |
| `schemas` | documentation | documentation | `schema_id` | Active schema version catalog |
| `disciplines` | documentation | documentation | `discipline_id` | Ordered grouping inside a schema |
| `artifact_definitions` | documentation | documentation | `artifact_def_id` | Schema path/template/instruction rule |
| `artifacts` | documentation | domain documentation | `artifact_id` | One persisted artifact path per domain/iteration; status lifecycle |
| `document_artifacts` | documentation | documentation | `document_id` | Materialized `.md`/`.plantuml`/JSON/YAML documentation instance |
| `documentation_metamodels` | documentation | documentation | `model_id` | Self-describing metamodel versions; self row represents `03 Design/Data Model` |
| `metamodel_artifact_types` | documentation | documentation | `(model_id, artifact_def_id)` | Associative N:N metamodel coverage |
| `problem_ideas` | traceability | traceability | `idea_id` | Origin idea/problem statement; optional source document |
| `trace_nodes` | traceability | traceability | `node_id` | Traceable node for any artifact/element; optional target FKs |
| `trace_links` | traceability | traceability | `link_id` | Directed relation between two trace nodes |
| `test_cases` | traceability | traceability | `test_id` | Test case/step definition target |
| `code_units` | traceability | traceability | `code_unit_id` | Code unit target referenced by trace nodes |
| `revision_history` | artifacts | artifacts | `revision_history_id` | 0..1 shared revision history per artifact; entries are dependent |
| `revision_entry` | artifacts | artifacts | `revision_entry_id` | Dependent revision row owned by a revision history |
| `validation_checklist` | artifacts | artifacts | `validation_checklist_id` | 0..1 shared validation checklist per artifact |
| `checklist_item` | artifacts | artifacts | `checklist_item_id` | Dependent checklist row owned by a validation checklist |
| `source_reference` | artifacts | artifacts | `source_reference_id` | 0..* source references owned by an artifact |
| `trace_reference` | artifacts | artifacts | `trace_reference_id` | 0..* trace references owned by an artifact or one of its parts |
| `artifact_type` | artifacts | artifacts | `artifact_type_id` | Lookup of the 40 logical artifact packages/classes |
| `artifact_dependency` | artifacts | artifacts | `dependency_id` | Directed dependency type edge from the Domain Model (269 edges) |
| `dependency_evidence` | artifacts | artifacts | `evidence_id` | Evidence rows justifying an artifact dependency |
| artifact detail tables | artifacts | artifacts | `<table>_id` | 202 per-class tables in the four per-subdomain detail diagrams; each artifact root also has unique `artifact_id` FK to `documentation.artifacts` |

## Identifiers, keys and relational strategy

- Every table has an explicit primary key; associative table `metamodel_artifact_types` uses composite PK `(model_id, artifact_def_id)`.
- Foreign keys:
  - `iterations.phase_id -> phases.phase_id`; `steps.phase_id -> phases.phase_id`.
  - `gates.step_id -> steps.step_id`; `approvals.gate_id -> gates.gate_id`; `journal_entries.iteration_id -> iterations.iteration_id` and optional `step_id -> steps.step_id`.
  - `ledger_iterations.iteration_id -> iterations.iteration_id` (1:0..1); `plan_tasks.iteration_id -> iterations.iteration_id`.
  - `disciplines.schema_id -> schemas.schema_id`; `artifact_definitions.schema_id -> schemas.schema_id` and `discipline_id -> disciplines.discipline_id`.
  - `artifacts.artifact_def_id -> artifact_definitions.artifact_def_id`; optional `iteration_id -> iterations.iteration_id`; optional `created_at_step_id -> steps.step_id`.
  - `document_artifacts.artifact_id -> artifacts.artifact_id`, `discipline_id -> disciplines.discipline_id`, `phase_id -> phases.phase_id`.
  - `documentation_metamodels.schema_id -> schemas.schema_id`; `parent_model_id -> documentation_metamodels.model_id` (self-reference).
  - `metamodel_artifact_types.model_id -> documentation_metamodels.model_id` and `artifact_def_id -> artifact_definitions.artifact_def_id`.
  - `problem_ideas.artifact_id -> artifacts.artifact_id` optional; `test_cases.artifact_id -> artifacts.artifact_id` optional.
  - `trace_nodes` optional FKs to `phases`, `steps`, `artifacts`, `document_artifacts`, `plan_tasks`, `test_cases`, `code_units`; a node must have at least one target reference appropriate to its kind.
  - `trace_links.source_node_id` and `trace_links.target_node_id -> trace_nodes.node_id`.
  - `artifacts.title` extends the `ArtifactMetadata` contract; `artifacts.revision_history_id -> revision_history.revision_history_id` and `artifacts.validation_checklist_id -> validation_checklist.validation_checklist_id` (both nullable and unique per artifact); discipline is derived through `artifact_definitions.discipline_id`.
  - `revision_entry.revision_history_id -> revision_history.revision_history_id`; `checklist_item.validation_checklist_id -> validation_checklist.validation_checklist_id`.
  - `source_reference.artifact_id -> artifacts.artifact_id`; `trace_reference.artifact_id -> artifacts.artifact_id`; `trace_reference.owner_kind` + `owner_id` identify an optional structural owner part.
  - `artifact_dependency.source_artifact_type_id` and `target_artifact_type_id -> artifact_type.artifact_type_id`; `dependency_evidence.dependency_id -> artifact_dependency.dependency_id`.
  - Artifact detail root tables: `<table>_id` PK and unique `artifact_id` FK -> `documentation.artifacts.artifact_id`; each artifact-specific table is a vertical extension of the shared artifact metadata row.
  - Artifact part tables: `<table>_id` PK and owner FKs `<owner_table>_id` -> owner table `<owner_table>_id`; shared part tables use nullable owner FKs per consuming artifact/part table with a CHECK that exactly one owner FK is populated.
  - Artifact detail dependency edges (the 269 `..>` arrows of Logical View) are persisted as rows in `artifact_type`/`artifact_dependency`/`dependency_evidence`, not as columns on every artifact table.
- No inheritance hierarchy is required at physical level; node kinds are classified by `trace_nodes.node_kind` and the `documentation_metamodels` vs `document_artifacts` split keeps metamodel and instance levels separate.
- Use relational-style ownership (`1 *-- 0..*`) when child records have no independent lifecycle (iterations, steps, gates, approvals, journal entries, document instances, model type entries); use plain association (`--`) when the target exists independently (artifact definitions, tests, code units, trace nodes).

## Constraints and indexes

| Constraint / index | Purpose / invariant |
| :--- | :--- |
| `UNIQUE (iteration_id)` on `ledger_iterations` | One ledger summary per iteration (I8) |
| `UNIQUE (gate_id, canonical, approved_at)` on `approvals` | Approval audit without duplicate active records (I4, I5) |
| `UNIQUE (domain_id, path)` on `artifacts` | One artifact path per domain/iteration (I16) |
| `UNIQUE (schema_id, name)` on `disciplines`; `UNIQUE (schema_id, artifact_key)` on `artifact_definitions` | Stable schema/discipline/artifact keys |
| `UNIQUE (name, version)` on `documentation_metamodels` | Versioned metamodel identity, including Data Model self row |
| `UNIQUE (source_node_id, target_node_id, relation)` on `trace_links` | No duplicate relation between same nodes (I52) |
| `CHECK` target reference on `trace_nodes` | A trace node has at least one target FK according to `node_kind` (I52, I55) |
| Index `trace_nodes(node_kind)`, `trace_nodes(artifact_id)`, `trace_nodes(document_id)`, `trace_nodes(plan_task_id)`, `trace_nodes(phase_id, step_id)` | Traceability queries by artifact, phase and task |
| Index `trace_links(source_node_id)` and `trace_links(target_node_id)` | Upstream/downstream traversal (I55) |
| Index `journal_entries(iteration_id, entry_date)`, `journal_entries(step_id)` | Journal recovery and latest notes (I13, I14, I35) |
| Index `artifacts(artifact_def_id, iteration_id)`, `document_artifacts(artifact_id, discipline_id, phase_id)` | Documentation inventory and phase/discipline document queries |
| Index `plan_tasks(iteration_id, scope_id)` | Iteration Plan scope traceability (I55) |
| `UNIQUE (revision_history_id)` / `UNIQUE (validation_checklist_id)` on `artifacts` where not null | At most one shared history/checklist per artifact |
| `UNIQUE (subdomain, artifact_package)` on `artifact_type` | One lookup row per artifact package/class |
| `UNIQUE (source_artifact_type_id, target_artifact_type_id, relation)` on `artifact_dependency` | Stable directed dependency edge set (I52, I58) |
| `CHECK` one owner FK populated on shared artifact part tables | Shared parts (`open_issue`, `unresolved_issue`, architecture parts, test parts, etc.) belong to exactly one consuming artifact/part |
| `UNIQUE (artifact_id)` on every artifact detail root table | Vertical extension preserves one row per persisted artifact |
| Index `source_reference(artifact_id)`, `trace_reference(artifact_id)`, `trace_reference(owner_kind, owner_id)` | Artifact structure lookup and part-owner resolution |
| Index `artifact_dependency(source_artifact_type_id)`, `artifact_dependency(target_artifact_type_id)` | Dependency graph traversal |

## Artifact structure persistence (E8 detail mapping)

- The Logical View artifact structures are persisted by **202 detail tables** across four per-subdomain files: `artifacts-negocio-data-model.plantuml` (64 tables), `artifacts-diseno-data-model.plantuml` (57), `artifacts-ui-data-model.plantuml` (29) and `artifacts-pruebas-data-model.plantuml` (52).
- Every Logical View class maps to one table with the same domain name in snake case; class attributes map to columns, with `String -> string`, `int -> int`, `boolean -> boolean` and `Double -> decimal`. Collisions of natural `<table>_id` attributes (for example `factor_id`) reuse the attribute as PK instead of duplicating it.
- Every artifact root table has surrogate PK `<table>_id` and unique `artifact_id` FK to `documentation.artifacts.artifact_id`; the `ArtifactMetadata` contract is shared through `documentation.artifacts` and not repeated in each subtype table. `SourceReference` and `TraceReference` rows are common child tables keyed by `artifact_id`; `TraceReference.owner_kind`/`owner_id` locates an owning part row where applicable.
- Local Logical View compositions map to child FK columns `<owner_table>_id`; when a part is shared by multiple consuming tables within a subdomain, the part table carries one nullable owner FK per consumer and a CHECK constraint that exactly one owner is set. References from a structural part to an independent artifact (for example `scenario_realization.design_sequence_diagram_id`) map to a regular association FK.
- Artifact dependencies from the Domain Model (269 directed edges across the 40 artifact packages) are stored in `artifacts_common.artifact_type`, `artifact_dependency` and `dependency_evidence`; they mirror the `TrazabilidadArtefactos` concepts and are not duplicated as per-table FK columns.
- Shared revision history and validation checklist tables are referenced by nullable unique FKs on `documentation.artifacts`; their entries/items are dependent child rows. `source_reference` and `trace_reference` are common child tables keyed by `artifact_id`.
- The per-subdomain diagrams intentionally omit repeated common table definitions; their legend points to `artifacts-common-data-model.plantuml` and `data-model.plantuml`.

## JPA / persistence mapping and skip rationale

- **No Spring Data JPA runtime exists in Elven-Forge.** The framework is a Python standard-library method over versioned files; there is no relational database, no Java entity manager, and no `@Entity`/`@Table`/`@ManyToOne` annotations.
- This document is therefore the **logical persistence mapping contract**: it records ownership, identifiers, keys, lifecycle, indexes and query paths for the documentation data layer so future file/repository adapters can implement it consistently.
- The source of truth remains the documentation files under `.agents/openspec/artifacts/{domain}/` plus journal/state/ledger JSON and YAML; `journal/index.json`, artifact indexes and trace views are derived and rebuildable, not master tables. Artifact detail tables are the relational projection of the Markdown/YAML/PlantUML document structures; writes remain file-based and idempotent per resolved artifact path.
- Fetch/loading strategy for a future adapter: load by aggregate boundary when writing (process iteration/journal/ledger; documentation schema/artifact/document; traceability node/link), query trace subgraphs by `node_id`/`trace_links` and by `artifact_id`/`document_id`; do not eagerly load the whole traceability graph for a single artifact unless the scenario requires end-to-end trace.
- Concurrency/consistency: git commits are the version boundary; artifact writes remain idempotent per resolved artifact path; derived indexes are reconstructed from files; no global transaction manager is introduced.
- Migration notes: E8 introduces no per-iteration database migrations; future storage adapters must preserve the master-only artifact path and the `03 Design/Data Model` self-describing metamodel rule.
- `jpa-mapping` is recorded as present with this skip rationale instead of inventing a product database mapping.
