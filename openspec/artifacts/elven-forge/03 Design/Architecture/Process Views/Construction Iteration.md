# Construction Iteration Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [Architectural Decisions](../../../02%20Requirements/Architectural%20Analysis/Architectural%20Decisions.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)
- [Construction flow](../../../../flows/construction.flow.yaml)

## Purpose

Covers UC04 Execute a construction iteration S1 (iterative design, implementation, verification and the deployment/environment increment) and S2 (manifest guard). It is significant because each iteration `C#` designs the selected fully dressed use case as a delta over the architecture baseline, executes one bounded deployment/environment task and closes only with the deployability gate (Drv-15; I56, AD-029).

## Diagram

```plantuml
@startuml
title Process View - Construction Iteration (UC04)

actor "Desarrollador (navigator)" as Dev
actor "Agente (driver)" as Agent
participant "orchestrator : up-construction" as ORC
participant "manifest : FlowManifest\n(flows/construction.checks.json)" as FM
participant "state : StateDocument\n(state.yaml)" as ST
participant "ledger : LedgerDocument\n(Construction Iterations Ledger)" as LG
participant "journal : JournalRecord\n(journal/C#)" as JR
participant "validate : validate_step.py\ngate.py" as VAL

Dev -> ORC : /up-construction
ORC -> FM : load phase manifest
alt no manifest or step contracts declared
  ORC --> Dev : constructionNotAvailable(phase)
  note over ORC
    No Step, Approval, Artifact or JournalEntry is created.
  end note
else manifest and contracts available
  ORC -> ST : resolveCurrentStep(iteration)
  ST --> ORC : currentStep(step, contract)
  ORC --> Dev : progress + draft for current step only
  Agent -> VAL : validate artifact / run tests / verify task
  VAL --> Agent : validation result(errors, warnings)
  Dev -> VAL : gate token OK <step>
  VAL -> ST : record approval + hashes
  ORC -> JR : append journal record(evidence)
  ORC -> LG : open / close iteration record
  ORC --> Dev : next step or iteration ready
end

@enduml
```

## Notes

- Participants and messages: the `up-construction` orchestrator resolves the current step from `state.yaml`, loads only that step contract (shared contracts live in `steps/shared/`) and routes work; `validate_step.py` and `gate.py` enforce checks, guards and approvals; `journal/C#` keeps append-only evidence; `Construction Iterations Ledger` tracks iteration dates, effective days and deployment tasks.
- Business rules: construction declares its own manifest and step contracts (I56, AD-029); each iteration designs and verifies one fully dressed use case (`S1`) plus one mandatory deployment/environment task (`D1`) from the `Deployment Backlog`; design artifacts are updated master-only as deltas over the architecture baseline; iteration verification requires design/UI conformance, plan coverage, exit criteria and `Deployability (15)` with every D task `DONE` or approved `DEFERRED`; construction prepares and rehearses deployment without deploying to production.
- Decisions: D05, D06, D18, AD-003, AD-008, AD-029; legacy AD-016 superseded and invariant I31 retired in favor of I56; EP-005 now tracks only transition.
