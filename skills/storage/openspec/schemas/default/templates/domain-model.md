# Domain Model

## Related Artifacts

- [Domain Semantics](./Domain%20Semantics.md) — meaning, lifecycles and business behavior
- [Domain Invariants](./Domain%20Invariants.md) — testable constraints with stable ids

> This file owns **structure only**: conceptual classes, attributes, associations and multiplicities.
> Meaning lives in the Domain Semantics; constraints live in the Domain Invariants. Do not restate
> either of them here.

## Revision History

| Version | Date | Description | Author |
| :--- | :--- | :--- | :--- |
| {{iteration}} draft | {{date}} | <Added, changed or removed concepts.> | <author> |

## Modeling Goal

<What the active model represents for this iteration and which decisions shaped it.>

## General Model

```plantuml
/' Global model with all major concepts and cross-subdomain relationships here. '/
```

## Workflow Trace

1. Conceptual classes identified
2. UML classes drawn
3. Associations and attributes added

## Sub-domain Diagrams

<!-- for large domains, this section MUST come after General Model -->

<!-- mandatory when the domain is split into sub-domains; one diagram per sub-domain -->
{for sub-domain in sub-domains}
## Sub-domain {{sub-domain-name}}
```plantuml
/' Keep local classes inside {{sub-domain-name}} package. '/
/' Cross-sub-domain associations must be outside the package. '/
/' External classes must use prefix with line break before dot: '/
/' OtherSubdomain '/
/' .ClassName '/
```
{end sub-domain}

## Trace to Use Cases

| Use Case | Concepts | Invariants | Semantics |
| :--- | :--- | :--- | :--- |
| UC.. | `<Concept>`, `<Concept>` | I.. | <Section name> |

## Validation Checklist

- [ ] Both discovery techniques used (category list + noun phrases)
- [ ] No software classes or methods in diagrams
- [ ] Out-of-scope concepts excluded
- [ ] If large domain: General Model is present in first section
- [ ] One diagram per sub-domain (if large domain, after General Model)
- [ ] Cross-sub-domain associations outside local package
- [ ] External class references follow:

```text
OtherSubdomain
.ClassName
```
