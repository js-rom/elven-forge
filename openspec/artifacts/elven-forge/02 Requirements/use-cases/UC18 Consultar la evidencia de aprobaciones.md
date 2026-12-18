# UC18 Consultar la evidencia de aprobaciones

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Permitir a la Auditoria consultar de forma read-only que pasos se aprobaron, con que token canonico y fecha, y que decisiones relacionadas quedaron registradas en el journal.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> DominioResuelto : dominio activo resuelto
DominioResuelto --> AprobacionesLeidas : registros de aprobaciones leidos
AprobacionesLeidas --> JournalLeido : JournalIndex o journal leido
JournalLeido --> JournalLeido : index.json ausente se reconstruye
JournalLeido --> EvidenciaDevuelta : approvalEvidence(approvals, journalEntries)
EvidenciaDevuelta --> [*] : read-only sin mutaciones
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Auditoria

## Stakeholders and Interests
- **Auditoria:** justificar el estado del trabajo con evidencia persistida.
- **Desarrollador:** conocer las aprobaciones registradas y su evidencia.
- **Mantenedor:** que la evidencia se derive de registros y no de reconstruccion de memoria.
- **Sistema:** mantener la consulta estrictamente read-only.

## Preconditions
- El dominio activo esta registrado y su configuracion resuelve un `Schema` activo (I9, I27).
- Existen registros de `Approval` y journal consultables o directorios legibles (I5, I13).
- El `JournalIndex` puede existir o ser reconstruible desde el directorio (I35).

## Success guarantee
- La operacion devuelve `approvalEvidence(approvals, journalEntries)` como registro consultable del dominio activo (I48).
- Cada aprobacion expone phase, step, canonical token y fecha, con las decisiones relacionadas del journal (I5, I13, I14, I48).
- Un dominio sin aprobaciones devuelve lista vacia de aprobaciones y las decisiones de journal disponibles sin error (I48).
- Si falta el indice del journal, se reconstruye o lee la fuente derivada antes de devolver la evidencia; nunca se modifica estado, aprobaciones, artefactos ni journal (I14, I35, I48).

## Main Success Scenario
1. La Auditoria solicita `getApprovalEvidence()`.
2. El sistema resuelve el dominio activo y lee los registros de aprobaciones del estado.
3. El sistema lee las decisiones relacionadas desde el `JournalIndex` o desde el journal del dominio.
4. El sistema devuelve `approvalEvidence(approvals, journalEntries)` con phase, step, canonical token, fecha y decisiones, sin modificar estado ni evidencia.

## Extensions (or Alternate flows)
- step 2a. El dominio no tiene aprobaciones registradas:
    - step 1. El sistema devuelve `approvalEvidence(approvals=[], journalEntries=decisions)`.
    - step 2. No produce error ni inventa entradas ausentes.
- step 3a. Falta `index.json` del journal o no es legible:
    - step 1. El sistema reconstruye el indice derivado o lee el directorio del journal (I35).
    - step 2. La evidencia se devuelve con las decisiones disponibles y la consulta sigue siendo read-only.

## Special requirements
- La evidencia se obtiene de aprobaciones y journal persistidos, nunca de reconstruir conversacion o memoria (I48).
- La consulta es read-only sobre estado, aprobaciones, journal, artefactos y ledger (I14, I48).
- Una aprobacion conserva fase, paso, token canonico y fecha; un indice de journal ausente no bloquea la consulta y se reconstruye si hace falta (I5, I35).

## Technology and Data Variations List
- `state.yaml` con `approvals`; notas JSON del journal e `index.json` derivado.
- Scripts de lectura y reconstruccion de indice con biblioteca estandar; sin red.
- Salida consultable en texto/JSON para auditoria.

## Frequency of Occurrence
Cuando la Auditoria, el Desarrollador o el Responsable tecnico necesitan consultar evidencias de aprobaciones.

## Miscellaneous
- UC18 no aprueba, no escribe journal ni modifica el ledger; es una vista read-only.
- La ausencia de aprobaciones es un resultado valido, no un error.
