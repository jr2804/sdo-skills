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

## Reference-list entries

List entries in ascending alphanumeric order, one per paragraph, in the
`[Tag]` + full-reference shape:

```text
[ITU-T A.5] Recommendation ITU-T A.5 (2019), Generic procedures for including
references to documents of other organizations in ITU-T Recommendations.
```

- The approval year in parentheses follows the Recommendation number.
- Dual-numbered Recommendations keep both numbers (`G.709/Y.1331`).
- Common-text entries carry the ISO/IEC part after a vertical bar
  (`ITU-T H.222.0 (2021) | ISO/IEC 13818-1:2022`).
- Other SDOs follow the same shape with their own tag (`[ETSI TS 103 224]`,
  `[IETF RFC 6038]`).
- Bibliography entries repeat the shape with a `b-` tag (`[b-ITU-T
  G-Suppl.41]`, `[b-Trischitta]`).

The clause 2 boilerplate paragraph and the tag repertoire are in
`itut-reference` -> `references/authors-guide.md`.

## Citing inside the document

- Same Recommendation: give only the element number -- "see Table 4", "see
  clause 5", "see clause 5.4.7". No tag, no recommendation number.
- Another Recommendation: include the tag -- "see Figure 1 of [b-ITU-T
  A.8]", "see clause 2.2.10 of [ITU-T A.5]".
- Cross-reference fields (`REF`) are the mechanical form of these
  references, see `sdo-docx`.

## Keep every citation on one line

Wherever the citation appears as document text, Word must never break it
across lines:

- Every hyphen inside `ITU-T` and `b-ITU-T` is a **non-breaking hyphen**
  (U+2011), so the prefix can never split at its hyphen.
- The space between `ITU-T` and the Recommendation number is a
  **non-breaking space** (`\u00a0`), so the prefix is never separated from
  the number: `ITU-T&#160;P.1120` (non-breaking hyphen + `&#160;`).

Non-breaking characters and their two OOXML encodings (plain character vs.
`<w:noBreakHyphen/>` element) are covered by
`sdo-docx/references/formatting/text-formatting.md`.
