# UC05 Ejecutar la transición

[Use Case Model](../Use%20Case%20Model.md)

## Goal
Preparar la entrega de lo construido conduciendo los pasos de despliegue, migracion, formacion y estabilizacion, cada uno con su aprobacion y su evidencia, y dejar constancia de lo entregado. En v1 no hay manifiesto ni contratos de paso de transicion, por lo que la solicitud se rechaza con `transitionNotAvailable` y el flujo planificado queda marcado `TBD (EP-005)`.

```plantuml
@startuml
[*] --> Solicitada
Solicitada --> Rechazada : transitionNotAvailable(phase) (v1 EP-005)
Solicitada --> Planificada : manifiesto y contratos (TBD EP-005)
Planificada --> PasoEntregaActivo : currentDeliveryStep(step, contract)
PasoEntregaActivo --> PasoEvidenciado : verifyDeliveryStep conforme
PasoEntregaActivo --> PasoEntregaActivo : errores de verificacion
PasoEvidenciado --> PasoAprobado : approveStep(token)
PasoEvidenciado --> PasoEvidenciado : token invalido o fuera de orden
PasoAprobado --> PasoEntregaActivo : quedan DeliveryStep
PasoAprobado --> ListaParaCerrar : todos aprobados y evidenciados
ListaParaCerrar --> Entregada : closeTransition(domain)
ListaParaCerrar --> ListaParaCerrar : cierre rechazado
Entregada --> [*] : deliveryRecorded(record)
Rechazada --> [*]
@enduml
```

## Scope
Elven-Forge: el framework de agentes y su metodo empaquetado.

## Level
User goal

## Primary actor
Desarrollador (navigator)

## Stakeholders and Interests
- **Desarrollador:** entregar el sistema de forma controlada y reversible.
- **Agente:** disponer de contratos de paso y evidencia clara para cada entrega.
- **Mantenedor:** mantener la frontera de capacidad de v1 sin simular pasos inexistentes.
- **Auditoria:** conservar aprobacion y evidencia por cada paso de entrega.

## Preconditions
- El `Domain` esta registrado en el `Router` y su configuracion resuelve un `Schema` activo (I9, I27).
- Para el flujo planificado existe un manifiesto de transicion y contratos de paso declarados (TBD por EP-005, I42).
- En v1 no existen manifiesto ni contratos de paso para Transicion; esta ausencia es la frontera explicita de capacidad (I42, EP-005).

## Success guarantee
- En v1, `startTransition(domain)` se rechaza con `transitionNotAvailable(phase)` sin crear `Transition`, `DeliveryStep`, `DeliveryRecord`, `Gate`, `Approval`, `Artifact` ni `JournalEntry`, y sin ofrecer ningun paso de entrega como actual ni cargar contrato (I6, I30, I42, EP-005).
- En el flujo planificado (`TBD EP-005`), `startTransition(domain)` deja la `Transition` en `in_progress` y el primer `DeliveryStep` activo con `currentDeliveryStep(step, contract)`.
- `verifyDeliveryStep(step, evidence)` registra la evidencia y devuelve `verificationResult(errors, warnings)`; los errores mantienen el `DeliveryStep` pendiente y no crean `Approval` (I13, I14, I43).
- `approveStep(token)` de UC06 mueve el `DeliveryStep` aprobado de pendientes a aprobados con `approvalResult(estado, nextStep)`; cada `DeliveryStep` requiere su propia aprobacion y evidencia antes del cierre (I3, I4, I5, I43).
- `closeTransition(domain)` verifica la entrega, crea el `DeliveryRecord` de lo entregado, cierra la `Transition` y el registro del `Ledger` sin reabrirse, y devuelve `deliveryRecorded(record)` (`TBD EP-005`).
- Ninguna operacion modifica `Artifact` ni reescribe contratos historicos.

## Main Success Scenario
1. El Desarrollador solicita `startTransition(domain)` tras disponer de un incremento desplegable.
2. El sistema comprueba el manifiesto y los contratos de paso de transicion (`TBD EP-005`), crea la `Transition` `in_progress` y propone el primer `DeliveryStep` declarado (`TBD EP-005`).
3. El sistema devuelve `currentDeliveryStep(step, contract)` (`TBD EP-005`).
4. El Agente prepara la entrega o evidencia del `DeliveryStep` y llama a `verifyDeliveryStep(step, evidence)`.
5. El sistema devuelve `verificationResult(errors, warnings)`; si no hay errores, el Agente solicita la aprobacion del paso.
6. El Desarrollador emite el token y el sistema ejecuta `approveStep(token)` de UC06, devolviendo `approvalResult(estado, nextStep)` y moviendo el `DeliveryStep` aprobado de pendientes a aprobados.
7. El sistema repite los pasos 2-6 para los pasos de entrega declarados (despliegue, migracion, formacion y estabilizacion).
8. El Desarrollador solicita `closeTransition(domain)`.
9. El sistema verifica que todos los `DeliveryStep` tienen aprobacion y evidencia (`TBD EP-005`), crea el `DeliveryRecord`, cierra la `Transition` y el registro del `Ledger`, y devuelve `deliveryRecorded(record)` (`TBD EP-005`).

## Extensions (or Alternate flows)
- step 1a. v1 no declara manifiesto ni contratos de paso para Transicion:
    - step 1. El sistema rechaza la operacion con `transitionNotAvailable(phase)` (I42, EP-005).
    - step 2. No se crea ni modifica `Transition`, `DeliveryStep`, `DeliveryRecord`, `Gate`, `Approval`, `Artifact` ni `JournalEntry`; no se ofrece ningun `DeliveryStep` como actual ni se carga ningun contrato (I6, I30, I42).
- step 2a. El manifiesto o contrato de paso no esta declarado o no es valido (`TBD EP-005`):
    - step 1. El sistema rechaza el inicio sin crear `DeliveryStep` ni evidencia de inicio.
    - step 2. La `Transition` no entra en `in_progress` y no se propone paso actual (I42).
- step 5a. `verifyDeliveryStep` devuelve errores:
    - step 1. El `DeliveryStep` permanece pendiente, no se crea `Approval` y el Agente corrige la evidencia.
    - step 2. El Agente repite `verifyDeliveryStep(step, evidence)`.
- step 6a. El token de aprobacion es invalido o llega fuera de orden:
    - step 1. El sistema rechaza el gate segun UC06 y el `DeliveryStep` permanece pendiente; no se registra `Approval` (I3).
- step 9a. Falta algun `DeliveryStep` por aprobar o evidenciar, o la verificacion de entrega no esta declarada (`TBD EP-005`):
    - step 1. El sistema rechaza `closeTransition(domain)` sin crear `DeliveryRecord` ni `deliveryRecorded(record)`.
    - step 2. La `Transition` y el `Ledger` permanecen sin cierre y no se registra evidencia de entrega (I7, I8, I43).

## Special requirements
- En v1 la frontera de transicion es explicita: `transitionNotAvailable`, sin simular manifiestos, pasos ni gates (`EP-005`, I42).
- El flujo planificado y sus postcondiciones permanecen `TBD (EP-005)` hasta que existan manifiesto y contratos de paso; no se inventan pasos de entrega.
- Cada `DeliveryStep` requiere su propio gate, aprobacion y evidencia antes de registrar la entrega (I43).
- `approveStep` se reutiliza de UC06 y conserva la separacion entre aprobar, verificar y persistir (I3, I4, I5).
- La evidencia se conserva en el journal/ledger y el cierre no reescribe artefactos historicos.
- La Transicion no comienza de forma implicita al cerrar Construccion.

## Technology and Data Variations List
- Flujo y contratos de Transicion en los manifiestos del metodo; actualmente `TBD EP-005`.
- Estado YAML, ledger JSON y journal JSON append-only; evidencias de despliegue, migracion, formacion y estabilizacion versionadas en git.
- SSD, Operation Contracts y UCR E5 conservan los textos `TBD` historicos sin reescribirse.

## Frequency of Occurrence
Una vez por transicion de dominio cuando la capacidad este habilitada; en v1 la solicitud se rechaza de forma controlada.

## Miscellaneous
- UC05 permanece en frontera de capacidad v1: el flujo planificado esta pendiente de manifiesto y contratos (EP-005, I42).
- La evidencia `TBD` de esta UC queda explicita en el dominio; no se debe simular un cierre de Transicion sin manifiesto.
- El cierre de Transicion no inicia ningun otro proceso de forma implicita.
