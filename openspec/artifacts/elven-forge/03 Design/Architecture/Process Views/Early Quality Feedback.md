# Early Quality Feedback Process View

- [SW Architecture Document](../../SW%20Architecture%20Document.md)
- [Design Decisions](../Design%20Decisions.md)
- [E7 Architecture Delta](../Deltas/E7%20Architecture%20Delta.md)
- [Domain Invariants](../../../01%20Business%20Modeling/Domain%20Invariants.md)

## Purpose

Covers E7-S1..E7-S4 support features: early local SonarQube feedback on changed
test and production lines, strict blocking policy, local MCP/IDE bridge and
read-only host verification while preserving the server quality gate at 14B/14D
(Drv-25, Drv-26, Drv-27; I49-I51).

## Diagram

```plantuml
@startuml
title Early Quality Feedback Process View (E7)
actor "Agente (driver)" as Agent
participant "QualityGateEngine" as QGE
participant "SonarQube for IDE\\n(Connected Mode)" as IDE
participant "SonarQube Community\\n(server gate)" as SQ
Agent -> QGE : runEarlyQualityCheck(changedPaths)
QGE -> QGE : collectChangedLines(scope)
QGE -> QGE : readQualityPolicy(policy)
QGE -> QGE : requestLocalAnalysis(filePaths)
QGE -> IDE : analyze_file_list(changedPaths)
IDE --> QGE : localQualityFindings(findings)
alt hallazgo nuevo bloqueante
  QGE -> QGE : classifyFindings(findings)
  QGE --> Agent : blocking findings (fix and repeat)
else solo legacy o allowlist exacta
  QGE --> Agent : earlyQualityFindings(findings, blocked=false)
end
Agent -> QGE : evaluateQualityPolicy(scope, findings)
QGE --> Agent : qualityVerdict(blockedFindings, verdict)
note over QGE
  Under blocking policy all new non-allowlisted BUG, VULNERABILITY,
  SECURITY_HOTSPOT and CODE_SMELL findings block regardless of severity;
  untouched legacy lines are debt only and local feedback never replaces
  the final server quality gate (I49-I51, AD-026..AD-028).
end note
Agent -> SQ : final server analysis (14B/14D)
SQ --> Agent : quality gate + measures + triage
@enduml
```

## Notes

- Participants: `QualityGateEngine` orchestrates early checks, local analysis, policy evaluation and host verification; `SonarQube for IDE` provides read-only local analysis via the official MCP bridge; `SonarQube Community` remains the authoritative server gate.
- Rules: scope is changed lines; all four new finding types block under `blocking` regardless of severity; exact allowlist only; `bridgeUnavailable` is skipped/warning never PASS (I49-I51).
- Decisions: D29, D30, D31 (AD-026, AD-027, AD-028; VP-010; EP-013).
