# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Adapter porting with contract conformance. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Supportability
- **Issue Title:** Adapter porting with contract conformance

## Solution Summary

Porting the flow to another CLI maps its commands, skills and subagents to an Adapter and checks
with a PortabilityCheck that every step executes with the same Contract as the reference adapter.
An incomplete CLI surface or a contract divergence rejects the port without registering the adapter
or changing step contracts per CLI.

## Factors

- Each CLI offers a different surface of commands, skills and subagents.
- Step contracts must stay independent of the CLI; portability lives in the adapter (I23, I24).
- Manual adapter mapping can drift from the reference contracts; tooling is not yet defined (EP-011).

## Solution

`portFlow(cli, surface)` describes the CLI surface, maps commands, skills and subagents to an
Adapter and runs a PortabilityCheck against the reference adapter contracts. A complete conformant
surface returns `flowPorted(cli, adapter, contractStatus)`. A missing command, skill or subagent
returns `adapterSurfaceIncomplete(cli, findings)` without registering the Adapter. A contract
divergence returns `contractDivergence(adapter, findings)` without changing any step Contract.
Behavior is constrained by I23, I24 and I44 and implemented by AD-021 from Decision E5-2; EP-011
tracks a descriptor/conformance tool later.

## Motivation

The rank lists UC13 as valuable for adoption: a method usable in only one agent tool is tied to a
vendor. Verifying the CLI surface and contract equality before registering an adapter prevents a
port from silently changing the flow.

## Unresolved Issues

- CLI surface descriptor and conformance checker are EP-011.
- Concrete CLI profiles beyond the OpenCode reference adapter are not enumerated.

## Alternatives Considered

- Changing step contracts per CLI: rejected because it breaks method portability (I23).
- Accepting incomplete surface descriptions: rejected because missing commands break step execution.
- Treating porting as copying commands into the core: rejected because it couples steps to a CLI.
