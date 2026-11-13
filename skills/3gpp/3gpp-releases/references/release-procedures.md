# Release Procedures Reference

Propagation between Releases, freezing, closing and withdrawal of
specifications, and which CR categories each stage allows. Lifecycle states
and version format: `3gpp-specifications`. CR categories:
`3gpp-change-request`. Source: TR 21.900 clauses 4.9-4.10.

## Release and Major Version

The major version `x` of a spec version is the Release identity: Rel-99 =
`99`, Rel-4 = `4`, Rel-18 = `18`.

## Creating a New Release Version (Propagation)

- **No technical change** to the previous Release: the new major version is
  created with `y.z` set to `0.0` (e.g. `5.0.0`), produced by MCC
- **With technical changes**: CRs are approved against the new Release and
  the new major version carries them
- A spec (or version) **not propagated** to the next Release gets no new
  version there; the original version stays in the closed Release

## CR Categories per Lifecycle Stage

| Stage | Allowed | Notes |
|-------|---------|-------|
| under change control | A, B, C, F, TEI | all categories |
| frozen | F, A | F = frequent-and-serious misoperation (FASMO) or wrong implementation of an approved CR; B/C only for alignment with the Release or internal consistency, by TSG consensus |
| closed | none | no CRs at all; spec kept for reference |
| withdrawn | n/a | no new versions; not propagated |

## Freezing and Closing

- A TSG declares a spec **frozen** when it is sufficiently stable; a new
  major version may still be developed in parallel for new features
- A spec is declared **closed** when no longer maintained; prerequisite:
  all specs in previous Releases are closed too

## Withdrawing Specifications or Functionality

- First ensure no other 3GPP specification references the target - raise
  CRs to remove any references found
- The withdrawal must be the explicit objective of a Work Item: either a
  WID that defines functionality obsoleting the spec, or a WID solely for
  the withdrawal (not a TEI or general enhancement WID)
- Notice goes on the 3GPP site: specs and versions affected, decision date,
  and the responsible TSG for correspondence
- The removal itself happens through normal CRs; a B/C CR touching
  withdrawn text must state the withdrawal in its "Summary of change"; a
  mirror (A) CR for a Release where it is withdrawn shall not be produced
- For functionality inside specs, the same applies: CRs remove references
  and move applicable text to other specs

## Early Implementation

A feature may be implemented in an earlier Release than the Release its
Work Item targets. The deliverables then include an Early Implementation
Technical Report identifying the affected spec parts and how to handle
them. Work item side: `3gpp-working-groups`.
