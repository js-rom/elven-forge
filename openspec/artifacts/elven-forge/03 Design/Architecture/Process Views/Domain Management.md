# Domain Management Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E2 Architecture Delta](../Deltas/E2%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Cubre UC08 Gestionar los dominios del repositorio (S1-S5). Es significativo porque la seleccion de dominio, el registro unico en el router y la validacion de config/schema determinan donde caen estado, journal y artefactos (Drv-08, Drv-10).

## Diagram

```plantuml
@startuml
title Process View - Domain Management (UC08)
actor "Desarrollador" as Dev
participant "paths : DomainPaths\n(execution.paths)" as DP
participant "pin : SessionPin\n(execution.paths)" as SP
participant "schema : SchemaCatalog\n(storage.schema)" as SC
participant "config : DomainConfig\n(storage.conventions)" as DC

Dev -> DP : registerDomain(domain, configPath)
DP -> DP : validateDomainConfig(domain, configPath)
alt configuracion invalida o schema ausente
  DP --> Dev : invalidDomainConfig(configPath)
else valida
  DP -> SC : schemaPath()
  SC --> DP : schemaPath
  DP -> DP : registerRouterEntry(domain, configPath)
  DP -> DC : artifactsRoot()
  DC --> DP : artifactsRoot
  DP --> Dev : domainRegistered(domain, statePath, journalDir, artifactsRoot)
end
Dev -> DP : listDomains()
DP --> Dev : registeredDomains(domains, activeDomain)
Dev -> DP : selectActiveDomain(domain)
DP -> SP : set(domain)
SP --> DP : activeDomain
DP --> Dev : activeDomainChanged(domain, statePath, journalDir, artifactsRoot)
Dev -> DP : resolveActiveDomain()
alt varios dominios activos sin seleccion
  DP --> Dev : activeDomainRequired(registeredDomains)
else sesion con pin desconocido
  DP -> SP : current()
  SP --> DP : binding
  DP --> Dev : unknownSessionBinding(sessionId)
end
note over DP
  Una entrada por dominio y schema activo obligatorio (I26, I27).
  Ambiguedad o pin desconocido fallan sin fallback (I25).
end note
@enduml
```

## Notes

- Participantes y mensajes: `DomainPaths` valida y resuelve, `SessionPin` conserva el pin de sesion, `SchemaCatalog` resuelve el schema activo y `DomainConfig` aporta `artifactsRoot`.
- Reglas de negocio: una sesion fija como maximo un dominio activo y un pin desconocido falla sin fallback (I25); el router tiene una entrada por dominio registrado (I26); un dominio sin schema activo no se resuelve (I27).
- Decisiones: D01, D02, D13 (AD-001, AD-009, AD-011).
