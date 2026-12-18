# Release Plan

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| Release draft | {{date}} | First draft for the current release plan. | {{author}} |
| | | | |

---

## Release Context

- **Release:** {{release-version}}
- **Phase:** {{phase}}
- **Target Date:** {{target-date}}
- **Release Manager:** {{owner}}
- **Deployment Backlog:** `06 Deployment/deployment-backlog.md`

> A release groups one or more completed iterations into a coherent, shippable increment. Its scope must trace to use cases and iterations already completed.

---

## Release Objective

<One or two sentences describing the business or technical outcome of this release.>

---

## Scope

<List the use cases, scenarios, or features included in this release, with their completion status.>

| Use Case / Feature | Scenario | Iteration | Status |
| :--- | :--- | :--- | :--- |
| <UC name> | <Scenario> | {{iteration}} | <Completed \| In progress> |
| <UC name> | <Scenario> | {{iteration}} | <Completed \| In progress> |

---

## Build Artifact

- **Artifact:** {{artifact-id}}
- **Version:** {{version}}
- **Build Command:** {{build-command}}

---

## Release Contents

<List the concrete deliverables: binaries, configuration, documentation, database migrations.>

---

## Dependencies and Prerequisites

<List external dependencies, approvals, or prior releases this release depends on.>

---

## Release Readiness Checklist

- [ ] All in-scope use cases completed and tested.
- [ ] Regression suite green.
- [ ] Deployment plan approved.
- [ ] Data migration plan approved.
- [ ] Rollback plan verified.
- [ ] Release notes drafted.

---

## Risks and Issues

| Risk / Issue | Impact | Owner | Status |
| :--- | :--- | :--- | :--- |
| <Risk> | <Impact> | <Owner> | <Open \| Resolved> |

---

## Approval

| Role | Name | Date | Decision |
| :--- | :--- | :--- | :--- |
| <Stakeholder> | <Name> | {{date}} | <Approved \| Rejected> |
