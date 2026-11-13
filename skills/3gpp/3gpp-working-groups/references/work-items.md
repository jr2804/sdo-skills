# Work Items Reference

Work item hierarchy, creation, status and completion rules. WI codes on CR
cover sheets: `3gpp-change-request`. Rapporteur duties:
`references/rapporteurs.md`. Source: TR 21.900 clause 6.

## Hierarchy

| Type | Output | Responsibility |
|------|--------|----------------|
| Study Item (SI) | TR (feasibility study) | any group |
| Feature | new Technical Specification(s) | prime TSG; service aspects usually SA1 |
| Building Block | TS/TR part or CRs | single TSG |
| Work Task | TS/TR and/or CRs | single Working Group |

A Feature is a self-contained, marketable functionality. Building Blocks
subdivide it into coherent technical functionality per system element. Work
Tasks are the lowest level of the breakdown.

## Creation

1. A member submits a **Work Item Description (WID)** to the relevant TSG
   or TSG WG, which studies and refines it before passing it on
2. The TSG assigns prime and secondary responsibility
3. No substantial work starts before the TSG decision

The TSG shall not approve a WID unless it carries, to the extent possible:

- a precise scope
- an estimated schedule with milestones
- a named rapporteur (the manager of the work)
- at least 4 member organizations supporting and actively participating

## Task Allocation

- **Service requirements**: a single group, usually SA1, reporting directly
  to the TSG
- **System/architectural requirements**: allocated immediately to a single
  body (usually SA2) to keep the architecture consistent, even though they
  depend on the service requirements
- **Protocol specifications**: derived from the architecture; new protocols
  are allocated by the TSG based on SA2 proposals

## Deliverables (Stages)

| Stage | Content |
|-------|---------|
| Stage 1 | service requirements (user, operator, service provider viewpoint) |
| Stage 2 | architecture and interface specifications |
| Stage 3 | detailed protocol specifications |
| Stage 4 | test specifications (optional, after the core specs) |

## Status Values

| Status | Meaning |
|--------|---------|
| approved | TSG approved, work may begin |
| under change control | in progress, tracked |
| completed | all deliverables produced |
| abandoned | discontinued |

WI sheet updates need approval by the responsible WG/TSG.

## Late Completion

If a Feature cannot be completed by the Release freeze:

- **Abandon**: move to a later Release and raise CRs removing any stubs
  already implemented, or
- **Exception sheet**: request a delay of at most 2 TSG plenary cycles,
  committing to high priority; the sheet must let the TSG assess the request

## Early Implementation

A work item may be designated "candidate for early implementation" by its
TSG. Release mechanics and the Early Implementation Technical Report:
`3gpp-releases`.
