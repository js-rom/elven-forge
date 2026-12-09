# SW Architecture Document - Elaboration {{iteration}}

> Current-state 4+1 documentation. Decisions live in `Design Decisions.md`, process flows in
> `Process Views/` and per-iteration evidence in `Deltas/`. This document never accumulates
> per-iteration sections.

- [Design Decisions](./Design%20Decisions.md)
- [Process Views](./Process%20Views/)
- [Architecture Deltas](./Deltas/)
- [Architectural Analysis](../02%20Requirements/Architectural%20Analysis/Architectural%20Analysis.md)

## Sources

| Source | What it provides | Iteration |
| :--- | :--- | :--- |
| <artifact> | <drivers / decisions / scenarios / persistence> | <E##> |

## 1. Scope and Architecture Drivers

### Current scope ({{iteration}})

- <scope of the current iteration>

### Key drivers

- **<driver> (Drv-##):** <what it forces>

## 2. Significant Decisions and Rationale

Las decisiones `D##` viven en [Design Decisions](./Design%20Decisions.md) con iteracion, estado,
supersesion y mapeo a `AD-##`. Este documento no las repite.

| View | Decisions vigentes |
| :--- | :--- |
| Use Case / Process | D.. |
| Logical / Development | D.. |
| Presentation | D.. |
| Physical / Data | D.. |

## 3. Architecture Overview

### Processing elements

- <element>

### Data elements

- <element>

### Connectors

- <connector>

```plantuml
@startuml
/' Overview diagram of the current state, or a link to the authoritative package diagram. '/
@enduml
```

## 4. 4+1 Views

### 4.1 Use Case View

**Intent** / **Scope** / **Main diagram(s)** / **Key constraints** / **Decisions and rationale**

### 4.2 Logical View

**Main diagram(s):** links to `Logical View/*.plantuml`; do not embed the package diagram here.

### 4.3 Development View

**Main diagram(s)** / **Key constraints** / **Decisions and rationale**

### 4.4 Process View

**Main diagram(s)**

| Scenario | Flow | Iteration |
| :--- | :--- | :--- |
| UC.. | [<name>](Process%20Views/<name>.md) | E## |

**Key constraints / rules** / **Decisions and rationale**

### 4.5 Physical View

**Main diagram(s)** / **Key constraints** / **Decisions and rationale**

## 5. Style and Pattern Decisions

| Style / Pattern | Context fit | Quality impact | Selected / Rejected | Rationale |
| :--- | :--- | :--- | :--- | :--- |
| <pattern> | <fit> | <impact> | Selected | <rationale> |

## 6. MVC and Presentation Architecture

<Selected variant and rationale; link the process views instead of repeating flows.>

## 7. Package Principles and Dependency Governance

**Package principles** / **Allowed dependency directions** / **Forbidden dependencies** / **Cycle breaking strategy**

## 8. Quality Attributes and Scenarios

| Attribute | Source | Stimulus | Environment | Artifact | Response | Response measure |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |

## 9. Risks, Trade-offs, and Technical Debt

- **Risk / trade-off:** <statement and mitigation>

## 10. Validation and Evolution Plan

- <what is validated in which step>

## 11. Traceability Matrix (Use Cases / Quality Attributes -> Views -> Decisions)

| Driver / Scenario | View | Decision | Artifact |
| :--- | :--- | :--- | :--- |
| <scenario> | <views> | D.. | <artifact> |

## Validation Checklist

- [ ] The four 4+1 views describe the current state
- [ ] Decisions live only in `Design Decisions.md`
- [ ] Process flows live only in `Process Views/`
- [ ] Per-iteration evidence lives only in `Deltas/`
- [ ] Sources are a compact table, not a per-iteration link dump
- [ ] No section is appended per iteration
