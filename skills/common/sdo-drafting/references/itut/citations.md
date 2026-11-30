# ITU-T Recommendation citations

How a cited ITU-T Recommendation appears as document text in contributions,
liaison statements and Recommendations. Mechanics of the References section
(entry style, SEQ fields, bookmarks, ordering) live in
`sdo-docx/references/formatting/citations.md`.

## Citation forms

- Within text: `[ITU-T P.1120]` -- square brackets around the prefix and
  number.
- Informative (bibliography) citations carry a `b-` prefix in the bracket
  label: `[b-ITU-T P.SDS-MV]`.
- In the normative reference list: `Recommendation ITU-T P.1120` followed by
  the title.

## Keep every citation on one line

Wherever the citation appears as document text, Word must never break it
across lines:

- Every hyphen inside `ITU-T` and `b-ITU-T` is a **non-breaking hyphen**
  (U+2011), so the prefix can never split at its hyphen.
- The space between `ITU-T` and the Recommendation number is a
  **non-breaking space** (`\u00a0`), so the prefix is never separated from
  the number: `ITU‑T&#160;P.1120` (non-breaking hyphen + `&#160;`).

Non-breaking characters and their two OOXML encodings (plain character vs.
`<w:noBreakHyphen/>` element) are covered by
`sdo-docx/references/formatting/text-formatting.md`.
