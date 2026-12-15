# System Sequence Diagram - UC10 Validar un artefacto

[Use Case](../use-cases/UC10%20Validar%20un%20artefacto.md)

## Scenario 1 â€” VALIDACIÃ“N CONFORME

```plantuml
@startuml
title SSD - UC10 Validar un artefacto - S1 VALIDACION CONFORME

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: validateArtifact(step, artifact)
System -> System: locateArtifact(step, artifact)
System -> System: applyChecks(artifact, checks)
System --> Agente: validationResult(errors, warnings)

note over System
Errores vacio; los avisos no bloquean. El artefacto puede pedir gate.
end note
@enduml
```

## Scenario 2 â€” VALIDACIÃ“N CON INCUMPLIMIENTOS

```plantuml
@startuml
title SSD - UC10 Validar un artefacto - S2 VALIDACION CON INCUMPLIMIENTOS

actor "Agente (driver)" as Agente
participant "System" as System

Agente -> System: validateArtifact(step, artifact)
System -> System: locateArtifact(step, artifact)
System -> System: applyChecks(artifact, checks)
System --> Agente: validationResult(errors, warnings)

Agente -> System: validateArtifact(step, correctedArtifact)
System -> System: locateArtifact(step, correctedArtifact)
System -> System: applyChecks(correctedArtifact, checks)
System --> Agente: validationResult(noErrors, warnings)

note over System
Un check declarado que falla es error, nunca aviso.
El Agente repite la operacion hasta que errores queda vacio.
end note
@enduml
```

## Traceability

- S1 VALIDACION CONFORME: pasos 1-4 del Main Success Scenario de UC10; el paso 5 (repetir hasta que pasa) se agota en S1.
- S2 VALIDACION CON INCUMPLIMIENTOS: extension del paso 4 cuando algun check declarado falla; incluye la repeticion del paso 5.
- Notes:
  - `validateArtifact`, `locateArtifact` y `applyChecks` son los nombres estables para Operation Contracts (I18, I19).
  - `validationResult(errors, warnings)` separa errores de avisos; el artefacto no se localiza por ruta hardcodeada sino desde el estado (I15, I16, I17).
  - Invariantes relevantes: I10, I11, I18, I19, I20.
