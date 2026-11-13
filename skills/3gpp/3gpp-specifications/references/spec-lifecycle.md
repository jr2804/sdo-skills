# Specification Lifecycle Reference

How a 3GPP specification is created, versioned and retired. Numbering rules
and file naming: `references/spec-numbering.md`. Source: 3GPP Working
Procedures (TR 21.900 clause 4).

## Creation

- A new specification is created in a Working Group, which appoints a
  **rapporteur** (duties: `3gpp-working-groups`)
- The initial draft version is `0.0.0`; drafts continue as `0.1.0`,
  `0.1.1`, `0.1.2`, then `0.2.0`, and so on
- Drafts `0.1.0`, `0.2.0`, `0.3.0` are presented to the responsible group;
  `0.1.1`-style drafts may stay internal to the drafting group

## Major Version Meanings

| Version | Meaning |
|---------|---------|
| `0.y.z` | Draft - pre-change-control, under WG development |
| `1.0.0` | First presentation to the TSG for information (about 60% stable) |
| `1.y.z` | Continued development after the TSG information stage |
| `2.0.0` | Presented to the TSG for approval |
| `x.0.0`, x >= 3 | TSG approved, under change control |

Once approved, the major version is the Release identity: a spec approved
for Release 4 jumps straight from `2.0.0` to `4.0.0` - there is no Release
1999 version `3`. Rel-99 keeps major version `99`.

## Version Fields

```text
x.y.z
```

| Field | Meaning | Incremented when |
|-------|---------|------------------|
| x | Release identity | TSG approval, or propagation to a new Release |
| y | Technical changes | A Change Request is approved |
| z | Editorial changes | MCC editorial fix only |

## Specification States

| State | Description |
|-------|-------------|
| draft | Pre-change-control, under development |
| under TSG WG change control | Draft with WG-level control; TSG internal |
| under TSG change control | Approved; every technical change needs a CR |
| frozen | Stable; only essential corrections allowed |
| closed | No further CRs, kept for reference |
| withdrawn | Obsolete; no new versions |

Every version of a specification is either **TSG internal** or **authorized
for publication**. Versions 0, 1 and 2 are always TSG internal, and so is a
version under TSG WG change control.

## Stage Rules and Retirement

Which CR categories each stage allows, and the freeze, close and withdrawal
procedures: `3gpp-releases`. CR procedure: `3gpp-change-request`.
