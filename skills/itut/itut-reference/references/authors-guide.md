# ITU-T Author's Guide - drafting rules

Source: *Author's guide for drafting ITU-T Recommendations* (06/2023), ITU-T
Editing guidelines, TSAG TD294.
<https://www.itu.int/dms_pub/itu-t/oth/0a/0f/T0A0F0000040005PDFE.pdf>

Applies to Recommendations produced by ITU-T alone. Common text developed
jointly with ISO/IEC follows the *Rules for presentation of ITU-T and ISO/IEC
common text* instead - see `rules-recommendation-structure.md`. The guide is
an informative ITU publication; extract its rules, do not reproduce its text.

## Arrangement of elements

| Element | Clause | Mandatory |
|---|---|---|
| Cover page, History, Foreword, Table of contents | - | supplied by TSB |
| Summary | - | **yes** |
| Keywords | - | **yes** |
| Introduction | - | optional |
| Title | - | yes |
| Scope | 1 | yes |
| References | 2 | yes (if any) |
| Definitions | 3 | yes |
| Abbreviations and acronyms | 4 | yes |
| Conventions | 5 | yes |
| Technical content | 6 onwards | yes |
| Annexes (integral) | A, B, C... | optional |
| Appendices (non-integral) | I, II, III... | optional |
| Electronic attachment | - | optional |
| Bibliography | - | optional |
| Index | - | optional, rarely used |

- Introductory material (cover through Introduction) is not part of the
  Recommendation: no normative requirements, lower-case Roman page numbers.
- Core material starts at Arabic page 1, with the title directly above
  clause 1.
- An empty clause is kept and marked, e.g. "None." or "This clause is
  intentionally left blank." - never deleted.

## Number, date of approval and title

- The number is a series letter plus a subject number; a suffix may follow
  (`G.108.2`), and a dual number applies when a Recommendation belongs to more
  than one series (`G.709/Y.1331`). Numbers are agreed with the study group
  chairman and the counsellor.
- Editions are identified by approval date - the year, or month and year when
  needed to tell versions apart.
- The title is short, indicates the main topics, is unique, contains no
  acronyms and does not repeat the series or sub-series title on the cover.

## Summary and Keywords

Both are mandatory and sit before the main body.

- **Summary** - written by the rapporteur or editor; a brief overview of
  purpose and content so a reader can judge whether the Recommendation is
  useful. No normative requirements.
- **Keywords** - a limited number of words or word combinations naming the
  main topics, in **alphabetical order, comma-separated**. Mandatory since
  TSAG's February 2016 decision.

## Boilerplate clauses

Use these sentences verbatim; they are part of the template.

- **Clause 2** (References): "The following ITU-T Recommendations and other
  references contain provisions which, through reference in this text,
  constitute provisions of this Recommendation. At the time of publication,
  the editions indicated were valid. All Recommendations and other references
  are subject to revision; users of this Recommendation are therefore
  encouraged to investigate the possibility of applying the most recent
  edition of the Recommendations and other references listed below. A list of
  the currently valid ITU-T Recommendations is regularly published. The
  reference to a document within this Recommendation does not give it, as a
  stand-alone document, the status of a Recommendation."
- **Clause 3.1**: "This Recommendation uses the following terms defined
  elsewhere:"
- **Clause 3.2**: "This Recommendation defines the following terms:"
- **Clause 4**: "This Recommendation uses the following abbreviations and
  acronyms:"
- **Clause 5**: describe the notation used, or write "None."

## References and citations

Entries are listed in ascending alphanumeric order and follow the
`[Tag]` + full reference shape:

```text
[ITU-T A.5] Recommendation ITU-T A.5 (2019), Generic procedures for including
references to documents of other organizations in ITU-T Recommendations.
```

Tag forms used by the guide: dual-numbered (`[ITU-T G.709]` for
G.709/Y.1331), common text (`[ITU-T H.222.0]` with the `| ISO/IEC 13818-1`
part), series (`[ITU-T M.3016.x]`, `[ITU-T Q.4xx]`), base plus amendments
(`[ITU-T Q.816]`), other SDOs (`[ETSI TS 103 224]`, `[IETF RFC 6038]`,
`[ISO/IEC 14496-3]`). Non-normative entries go to the Bibliography with a
`b-` prefix (`[b-ITU-T G-Suppl.41]`, `[b-Trischitta]`).

Entry order, cross-reference forms and the citation text's non-breaking
characters are owned by `sdo-drafting` -> `references/itut/citations.md`.

## Definitions (Annex B)

- Check the ITU Terms and Definitions database before writing a definition
  (<https://www.itu.int/ITU-R/go/terminology-database>). Do not redefine an
  existing term and do not reuse the name of an existing concept.
- A definition has three parts: the term, the class of object or concept it
  belongs to, and the characteristics that distinguish it from others in that
  class.
- One concept per definition; only what makes it unique. Extra explanation
  belongs in a note, figure or equation.
- Positive, accurate, non-circular (never paraphrase the term in its own
  definition), standalone (understandable without the rest of the text), and
  in the same part of speech as the term.
- Expand abbreviations used inside a definition; do not define SI unit
  symbols; keep protocol detail out of clause 3; put variables and notation
  into clause 5, Conventions.
- A term used but not defined takes its dictionary meaning.
- Style: clause number, tab, **bold lower-case term**, colon, definition
  ending in a period; several explanations separated by semicolons; terms in
  alphabetical order. Run-level construction: `sdo-drafting` ->
  `references/itut/terms.md`.

## Annexes and Appendices

| | Annexes | Appendices |
|---|---|---|
| Status | integral part of the Recommendation | not integral |
| Designation | `Annex A`, `Annex B`... | `Appendix I`, `Appendix II`... |
| Statement under the title | "(This annex forms an integral part of this Recommendation.)" | "(This appendix does not form an integral part of this Recommendation.)" |
| Numbering inside | clause `A.2`, `Figure B.3`, `Equation C-1` | clause `II.3`, `Table IV.2`, `Equation III-1` |
| Approval | same procedure as the Recommendation | study group agreement is enough |

- Annexes and appendices come after the main body; numbering restarts in
  each of them.
- The Bibliography is an appendix in this sense but is **not** labelled as
  one, and carries no integral/non-integral statement.
- The sole reference to a normative reference must not come from an appendix.
- Common text differs: it uses *non-integral annexes* (continuing the letter
  sequence) instead of Roman-numeral appendices -
  `rules-recommendation-structure.md`.

## Electronic attachments

Disclosed only electronically (software source, test data, formal-language
descriptions, user guides, pro formas). May be normative or informative, and
may correspond to a clause, an annex, an appendix or an unnumbered item. If it
is covered by copyright or a patent, the owner files the TSB software
copyright and licensing declaration or a patent statement.

## Typography and structure

- Fonts: serif (Times New Roman) 12 pt for text; Arial 8 pt for URIs; Courier
  New 9 pt for ASN.1, XML documents and schemas. Avoid unnecessary italic and
  bold. Embed special fonts.
- Clause numbers bold, digits separated by periods, no trailing period on a
  single number; the bold title follows on the same line; avoid untitled
  clauses.
- Lists: at most three levels. One-level lists may be dashed, bulleted or
  numbered; a second level is at least lettered (`a)`, then `i)`).
- Numbers: the guide recommends the apostrophe as thousands separator
  (`1'000'000`) instead of spaces, commas or dots - this differs from the
  general ITU convention of spaces (`3 426 000`), which is what
  `sdo-writing` prescribes for other documents. Arabic numerals and
  non-Latin characters are never italic.
- Quantities and units follow the SI; symbols used in an expression are
  listed with their explanations below it.
- Equations are set in MathType and, when numbered, carry the main clause
  number plus a sequence number at the right margin (`(6-3)` = third
  equation in clause 6). The DOCX mechanism is in `sdo-drafting` ->
  `references/itut/equations.md`.
- Figures: number and title centred **below** the figure, first letter of the
  title capitalised; parts are `Figure 6-a`, `Figure 6-b`; 9 pt Times New
  Roman inside the figure; legible in greyscale; supply an editable source
  file; keep ITU's figure index in the lower-right corner when the figure
  derives from a previously published one.
- Tables: number and title centred **above** the table; column headings bold
  and centred; repeat number, title and headings when a table spans pages;
  give every row an index number when a table is wider than the page.
- Notes and footnotes: notes follow the clause or paragraph they belong to
  and never contain normative requirements; a single note is `NOTE` plus a
  space and a dash, several are `NOTE 1`, `NOTE 2`... numbered consecutively
  within the clause. Footnotes use superscript Arabic numerals numbered
  through the Recommendation, in a font one or two points smaller; the same
  footnote is not repeated on a page. Notes to figures and tables are
  independent, may contain requirements, and may use superscript letters.
  Concrete ITU-T label form: `sdo-drafting` -> `references/itut/style-map.md`.
- Formal language descriptions use only characters the compiler accepts, in
  the Courier New 9 pt code style.

## Revisions, amendments and corrigenda

- Any revision must be marked against the published text (strikethrough,
  underlining, revision bars). Ask TSB for the last published source file
  before revising; when the target is an unpublished draft, mark the changes
  with revision marks as well.
- Amendments and corrigenda are published in consolidated form, merged into
  the latest published version with the changes in revision marks. Delta
  format (unchanged text replaced by ellipses, fixed italic header) is a
  fallback.
- **Never renumber** existing clauses, tables or figures in an amendment or
  corrigendum: deletions leave the gap unused, insertions are numbered with
  appended letters (`6.1a`, `6.1b`). Only a complete new edition is
  renumbered sequentially.
- An amendment or corrigendum does not change the Recommendation's title.

## Quality checklist before approval (Annex D)

Before a draft goes to approval, consent or determination, the rapporteur
confirms that it:

- has been thoroughly reviewed for technical accuracy
- is technically sound with as few options as feasible
- does not conflict with an already approved Recommendation
- has no case studies, and only short illustrative examples, in the normative
  part
- follows this guide and uses the ITU-T template
  (<https://www.itu.int/en/ITU-T/studygroups/Pages/templates.aspx>)
- has been spell-checked and is grammatically correct
- has definitions checked against the ITU Terms and Definitions database
  (Annex B)
- spells out every acronym, including those in figures and tables
- uses every clause 2 reference somewhere in the normative part
- qualifies every clause 2 reference in accordance with ITU-T A.5

## XML namespaces (Annex C)

Namespaces defined in ITU-T Recommendations use
`http://www.itu.int/xml-namespace/itu-t/x.nnn.pp/name` (series letter, main
number, optional sub-number, namespace name), preferably all lower case; the
responsible study group allocates further arcs.

## Related

- `rules-recommendation-structure.md` - common-text rules, clauses, lists,
  figure/table/note mechanics
- `../SKILL.md` - element order, document types, approval
- `sdo-drafting` - `references/itut/` for style names, terms, numbering,
  citations, equations
- `sdo-writing` - ITU English Language Style Guide conventions
