# <Name> Process View

- [SW Architecture Document](../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)

## Purpose

<Which use case or scenario this flow covers and why it is architecturally significant.>

## Diagram

```plantuml
@startuml
title Process View - <name>
actor Actor
participant "Component" as C
database "PostgreSQL" as Db

Actor -> C : request
C -> Db : write
Db --> C : committed
C --> Actor : outcome
@enduml
```

## Notes

- Participants and messages: see the diagram.
- Business rules cited (`I##`) live in `Domain Invariants.md`.
