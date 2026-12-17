# Technical Memo

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Initial draft | 2026-12-17 | Local Sonar MCP/IDE bridge and final server gate. | js-rom |

## References

[Supplementary Specification](../supplementary-specification.md)

## Issue

- **Quality Attribute:** Supportability
- **Issue Title:** Local Sonar MCP bridge and final server gate

## Solution Summary

The agent accesses local quality findings through the official SonarQube MCP Server
in stdio mode with the `ide,rules` toolsets, `SONARQUBE_READ_ONLY=true` and a user
token from local environment. `analyze_file_list` connects to SonarQube for IDE in
Connected Mode bound to the local Community project. The bridge is read-only and
returns `localQualityFindings`; if the IDE port/binding is unavailable it returns
`bridgeUnavailable` and records skip/warning. Host configuration stays local/ignored
by git and the authoritative quality gate remains Maven scanner + `quality_report.py`
at 14B and 14D.

## Factors

- Local bridge must use the official supported path, not deprecated snippet analysis.
- Configuration must avoid committing tokens or ignored local settings.
- The final server gate must remain authoritative and independent of IDE availability.
- The integration must support Windows with Java 21 and avoid container-to-localhost pitfalls.

## Solution

Configure a self-hosted MCP server over stdio (prefer standalone JAR on Windows; Docker
documented as alternative) with `SONARQUBE_URL`, `SONARQUBE_PROJECT_KEY`,
`SONARQUBE_TOKEN`, `SONARQUBE_IDE_PORT`, `SONARQUBE_TOOLSETS=ide,rules` and
`SONARQUBE_READ_ONLY=true`. `requestLocalAnalysis(filePaths)` resolves the IDE binding,
calls `analyze_file_list` and returns structured findings; `analyze_code_snippet` is
not used because it is deprecated. `verifyQualityIntegration(host)` checks binding,
bridge, scanner and configuration status read-only; failures are never PASS (I51).
Host files under `.vscode`, `opencode.json` and `.env.sonar` remain untracked; setup is
documented without secrets (AD-028). The final server quality gate stays authoritative.

## Motivation

A local bridge gives the agent same-profile feedback during coding while keeping the
framework portable and secure. Separating local configuration from versioned contracts
avoids leaking credentials and preserves reproducibility.

## Unresolved Issues

- `SONARQUBE_IDE_PORT` may change between VS Code windows; refresh guidance and automatic discovery are future work (EP-013).
- An automatic post-edit hook is deferred; the contract mandates invocation in each microcycle.

## Alternatives Considered

- Reading VS Code diagnostics with a custom extension: rejected as brittle and duplicative of the official bridge.
- Remote HTTP MCP server: rejected because IDE bridge tools are stdio-only.
- Using SonarQube Cloud or Vortex: rejected because the approved target is local Community Build.
