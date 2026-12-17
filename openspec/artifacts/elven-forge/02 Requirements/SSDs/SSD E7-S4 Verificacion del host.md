# System Sequence Diagram - E7-S4 Verificacion del host

- [Iteration Plan](../../08%20Project%20Management/07%20E7%20Plan.md)
- [Domain Invariants](../../01%20Business%20Modeling/Domain%20Invariants.md)

## Scenario 1 - VERIFICACION END-TO-END DISPONIBLE

```plantuml
@startuml
title SSD - E7-S4 Verificacion del host - S1 VERIFICACION END-TO-END DISPONIBLE

actor "Navigator" as Nav
participant "System" as System

Nav -> System: verifyQualityIntegration(host)
System -> System: readHostBinding(host)
System -> System: probeEarlyBridge()
System -> System: probeServerGate()
System --> Nav: qualityIntegrationEvidence(bridgeStatus, gateStatus, configStatus)

note over System
La verificacion comprueba binding Connected Mode, MCP, scanner y ausencia de
secretos versionados sin modificar el codigo del host (I51).
end note
@enduml
```

## Traceability

- S1 VERIFICACION END-TO-END DISPONIBLE: alcance S4; evidencia de configuracion local y smoke tests del puente y gate.
- Operations: `verifyQualityIntegration(host)`; self-messages `readHostBinding`, `probeEarlyBridge`, `probeServerGate`.
- Invariants: I51.
