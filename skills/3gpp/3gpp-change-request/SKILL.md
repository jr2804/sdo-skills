---
name: 3gpp-change-request
description: Change Request procedure, workflow, status tracking, CR database, revision handling, and step-by-step instructions. Use when working with 3GPP Change Requests to modify specifications, understanding CR lifecycle, revising an existing CR, or querying CR status.
  Use when the user asks for the CR number format, a CR cover sheet, the CR
  submission checklist, CR status codes, CR categories (F / A / B / C / TEI), mirror
  CRs, work item codes, the CR databases, how a CR is drafted, agreed and
  approved, or how to revise a CR (CR revision number, "revision of" marker,
  the portal's "Is revision of:" field and the CR template generator), or who
  revision marks in a CR are attributed to (agreed state, drafted changes).
---

# 3GPP Change Requests

> **Quick Start**: For workflow overview and submission checklist, see
> [references/workflow.md](references/workflow.md); for the number format, status
> table, document structure and databases, see
> [references/cr-format.md](references/cr-format.md); for the checklist, pitfalls
> and best practices, see
> [references/cr-checklist.md](references/cr-checklist.md); for revising an
> existing CR, see
> [references/cr-revision.md](references/cr-revision.md).

## Overview

Change Requests (CRs) are documents submitted to 3GPP Working Groups to create revised versions of specifications. They represent the formal mechanism for modifying 3GPP specs after initial approval.

## What is a CR?

A CR is a **temporary document** (tdoc) to a meeting which specifies in precise detail changes to be made to a specification. It consists of:

- **CR Cover Sheet**: Describes why a change is needed and summarizes how the change is made
- **Attached Parts of Spec**: Word™ "Track Changes" (revision marks) identifying affected sections
- **Summary of Changes**: Brief explanation of the proposed modification

## Why Changes Are Needed

Three main reasons for creating a CR:

1. **Add a new feature** to a Release still under development
2. **Correct / clarify / enhance** an existing feature in a Release still under development
3. **Correct an error** in a spec which is functionally frozen

## CR Number Format

```text
<specnumber_no_dot>*_CR*<4-character_CR_number>*[r*<revision_number>*]
```

Component breakdown, examples, document sections and the file naming
convention: `references/cr-format.md`.

## CR Categories

Five categories: **F** (corrective), **A** (mirror), **B** (new feature),
**C** (functional enhancement) and **TEI** (technical enhancement or
improvement without its own work item). A mirror CR applies the same change
to another Release of the same spec. Definitions, frozen-spec rules and the
TEI usage restrictions: `references/cr-format.md`.

## Mirror CRs

A spec maintained in several parallel Releases needs one mirror CR per
Release, all sharing the same Work Item code. Concepts and checklist:
`references/cr-checklist.md`.

## Change Request Workflow

1. **Create CR**
   Member organization creates CR document, with the portal document type
   **CR**
2. **Submit to WG**
   WG discusses and agrees CR is valid
3. **WG Presents to TSG**
   WG presents CR at TSG plenary for approval
4. **TSG Approval**
   TSG approves CR (becomes decision)
5. **MCC Incorporates**
   MCC incorporates CR into new spec version
6. **Publish**
   New spec version becomes available

Detailed steps, status transitions and the quick checklist:
`references/workflow.md`.

## Revising a CR

Three rules: the CR number stays the same, the CR revision number increases,
and it stays the same CR - a revision is a new version of an existing CR, not
a new CR.

Never build the revised cover sheet by hand. Set **Is revision of:** on the
portal (it fills the CR number, the revision number and the meeting), then
download the cover sheet from the template generator for the new TDoc - that
page is the recommended starting point for every revision. The one thing it
does not cover is the right-aligned `revision of <tdoc-nbr>` marker on the
second cover line.

Procedure, cover-sheet fields, the marker's DOCX structure, file name and
worked example: `references/cr-revision.md`.

## Reference Files

- `references/cr-format.md` - CR number format, components and examples, CR
  status table, CR categories (F / A / B / C / TEI) and TEI rules, document
  sections, revision history, file naming convention, work item codes, CR
  databases, resources
- `references/cr-checklist.md` - CR submission checklist, common pitfalls, best
  practices, mirror CR and editorial concepts
- `references/cr-revision.md` - revising a CR: what changes, the portal
  procedure, the "revision of" marker on the cover sheet, file name
- `references/cr-revision-marks.md` - authorship of revision marks (agreed
  state under the meeting name), review of drafted changes, maintenance CR
  versus new work
- `references/workflow.md` - CR lifecycle, six-step submission and approval
  process, status transitions, quick checklist

## Cross-References

- `3gpp-basics` - 3GPP organization and structure
- `3gpp-working-groups` - Working Group responsibility for specs
- `3gpp-tdocs` - CRs as meeting documents (tdocs)
- `3gpp-releases` - Understanding Release structure
- `3gpp-portal-authentication` - Some CR documents may require EOL access
- `3gpp-specifications` - Spec numbering and structure
- `sdo-drafting` - TDoc template, frontmatter and revision workflow
