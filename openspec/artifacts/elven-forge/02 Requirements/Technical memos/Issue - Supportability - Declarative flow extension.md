# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Declarative flow extension. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Supportability
- **Issue Title:** Declarative flow extension

## Solution Summary

Flow extension is declarative and parity-gated: adding a Step, Skill or Rubric updates its contract,
the readable FlowMap, the machine FlowManifest and Gates together. The system checks step and gate
identifiers, the six contract sections and produced artifact ids against the active Schema, rejecting
mismatches without leaving a half-extended flow.

## Factors

- Adding a step touches contracts, manifests, gates and schema artifact ids.
- The readable FlowMap and machine FlowManifest can drift and break routing.
- Extension must not require production code changes.

## Solution

An extension carries the new Step/Skill/Rubric definition and contract. Validation requires the six
contract sections, checks that produced artifact ids exist in the active Schema, and compares FlowMap
with FlowManifest (step ids and gates). A parity mismatch returns `flowParityMismatch(findings)`; an
incomplete contract returns `invalidStepContract(step, findings)`; both reject without creating the
Step or modifying the flow. Successful extension returns `flowExtended(phase, parityStatus)` with a
green parity. The behavior is constrained by I6, I22, I24, I36 and I37 and implemented by AD-017 from
Decision E4-1.

## Motivation

A method whose readable map and executable manifest disagree is no longer executable with confidence.
Making extension declarative and parity-gated keeps the method open to change without code edits and
without silent drift.

## Unresolved Issues

- Code-generated extension scaffolding is deferred to EP-010.
- Construction/transition manifests remain EP-005.

## Alternatives Considered

- Allow FlowMap and FlowManifest to drift and reconcile later: rejected because routing can disagree with contracts.
- Leave unknown artifact ids to runtime: rejected because it surfaces a structural error too late.
- Generate steps with code in E4: deferred to EP-010 to keep E4 documentary.
