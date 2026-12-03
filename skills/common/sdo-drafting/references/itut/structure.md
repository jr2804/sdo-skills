# ITU-T template structure and batch workflow

Template layout (contribution and liaison statement), heading conventions and
officecli batch patterns for ITU-T documents.

## Assets

- `assets/itut/template.docx` -- the SG12 DDP template with project edits on
  top: ITU-T branding, the 9-row header table, abstract table, running header
  and footer, plus worked content. Use it for SG12 contributions and as the
  structural reference for other groups; for any other study group start from
  that group's DDP template (see below). Do **not** modify the original; always
  work on a copy.
- `assets/itut/itu-t-sg12-contribution-template.docx` -- the unmodified SG12
  DDP template as downloaded, for reproducible offline use and clean-style
  baselines.
- `assets/itut/itu-t-sg12-liaison-statement-template.docx` -- downloaded official ITU-T
  Liaison Statement template (not study-group specific) for drafting outgoing LS documents.
- `itut-reference/assets/itu-t-recommendation-skeleton.docx` --
  downloaded official ITU-T Recommendation skeleton for style-baseline checks.

## Canonical ITU-T template sources (online)

**Pick the template from the ITU-T templates page**, never from memory: it is
the single index of every current template.

- All ITU-T templates:
  <https://www.itu.int/en/ITU-T/studygroups/Pages/templates.aspx>
- How the templates are meant to be used:
  <https://www.itu.int/en/ITU-T/studygroups/Pages/templates-info.aspx>

The page hosts **one DDP template per study group** (TSAG, SG2, SG3, SG5,
SG11, SG12, SG13, SG15, SG17, SG20, SG21). A contribution is posted in the
*target* group's template, so download that group's file -- the vendored SG12
copy does not stand in for another group.

| Deliverable | Template on the page | Direct file |
|---|---|---|
| Contribution (DDP submission), SG12 | DDP template for SG12 | `https://www.itu.int/dms_pub/itu-t/oth/0A/0F/T0A0F00002F0012MSWE.docx` |
| TD or other non-DDP submission | ITU-T basic template | `https://www.itu.int/dms_pub/itu-t/oth/0a/0f/T0A0F00000A0004MSWE.docx` |
| Liaison Statement | ITU-T Liaison Statement template | `https://www.itu.int/dms_pub/itu-t/oth/0a/0f/T0A0F00000B0006MSWE.docx` |
| Recommendation | Recommendation skeleton | `https://www.itu.int/en/ITU-T/studygroups/Documents/Doc-ITUT-Recs-Skelet.docx` |

The same page also carries templates that are **not vendored here** -- download
them when the deliverable calls for one: Supplement skeleton, ITU-T | ISO/IEC
common text skeleton, Implementer's Guide, Technical Paper, Technical Report,
Focus Group document, the A.1 / A.13 / A.25 work-item justification forms, and
the new/revised Question text template. For an SG other than SG12, swap `0012`
in the DDP file name for that SG's number -- but confirm the link on the page,
since not every SG has a DDP template.

### Template selection rule

- **Meeting contribution** to a given study group: start from that group's DDP
  template taken from the page. The vendored
  `assets/itut/itu-t-sg12-contribution-template.docx` is the SG12 file: use it
  for SG12, and only as a structural reference for other groups.
- **TD or other non-DDP submission**: start from the ITU-T basic template.
- **Outgoing Liaison Statement**: start from
  `assets/itut/itu-t-sg12-liaison-statement-template.docx` (the LS template is
  not study-group specific; refresh from the page).
- **Recommendation drafting or style refresh checks**: use
  `itut-reference/assets/itu-t-recommendation-skeleton.docx`
  to confirm style definitions (including appendix and bibliography headings).
- Use the online links only to refresh the local files; all vendored copies were
  re-checked against upstream on 2026-12-03 and still match (the Recommendation
  skeleton differs only in regenerated custom-XML item IDs).

______________________________________________________________________

## Template structure

ITU-T contribution documents use a structured header **table** (not
paragraphs). This differs from 3GPP.

### Header table (`/body/tbl[1]`)

9 rows with the following cell layout:

| Row | Cell | Content |
|-----|------|---------|
| tr[1]/tc[3] | Document number | 3rd run is the highlighted placeholder; set text to `0xxx` |
| tr[4]/tc[2] | Question(s) | e.g. `Question 9/12` |
| tr[4]/tc[3] | Place and date | e.g. `Geneva, 09-17 June 2026` |
| tr[6]/tc[2] | Source organization | e.g. `HEAD acoustics GmbH` |
| tr[7]/tc[2] | Title | Contribution title |
| tr[8]/tc[2] | Contact 1 | Tab-separated: `Name\tOrganization\tCountry` |
| tr[8]/tc[3]/p[1]/r[4] | Tel number | Highlighted run |
| tr[8]/tc[3]/p[1]/r[8] | E-mail | Highlighted run |
| tr[9] | Contact 2 | Clear with `""` if unused |

### Abstract table (`/body/tbl[2]`)

1 row x 2 cells: `"Abstract:"` label (tc[1]) + content (tc[2]/p[1]).

### Running header

`/header[1]/p[@paraId=00100052]/r[4]` -- document number (e.g. `SG12-C0xxx`).

### Instruction paragraphs to delete

Remove all 8 yellow-highlighted instruction paragraphs (paraIds
`0010003A` through `00100048`) using `remove` commands in a setup batch
before adding content.

### Horizontal rule

`/body/p[@paraId=0010004C]` -- `_______________________` separator.

### First content paragraph

`/body/p[@paraId=0010004E]` -- empty paragraph after the rule; first
content goes after this.

> **Key finding:** The ITU-T template may NOT contain a `Body Text` style.
> If absent, use `Normal` for body paragraphs. Always verify with
> `mise x github:iOfficeAI/OfficeCLI -- officecli get <doc> /styles --depth 1` on any new template.

______________________________________________________________________

## Liaison Statement template structure

The LS template (`assets/itut/itu-t-sg12-liaison-statement-template.docx`) uses an
11-row header table. This differs from the contribution template above.

### Header table (`/body/tbl[1]`)

| Row | Cell | Content | Style |
|-----|------|---------|-------|
| tr[1]/tc[2] | Question(s) | e.g. `4/12` | `TSBHeaderQuestion` |
| tr[1]/tc[4] | Meeting | e.g. `Geneva, 9-17 June 2026` | `VenueDate` (right-aligned) |
| tr[2]/tc[2] | Study Group | e.g. `12` | `Normal` |
| tr[2]/tc[4] | Working Party | e.g. `WP1/12` | `Normal` |
| tr[3]/tc[2] | Source | e.g. `ITU-T Study Group 12` | `TSBHeaderSource` |
| tr[4]/tc[2] | Title | LS title | `TSBHeaderTitle` |
| tr[5] | "LIAISON STATEMENT" banner | merged across all 6 columns, centred | `Normal` + bold |
| tr[6]/tc[2] | For action to | e.g. `ITU-T Q10/21` | `LSForAction` |
| tr[7]/tc[2] | For information to | e.g. `ITU-T SG21` | `LSForInfo` |
| tr[8]/tc[2] | Approval | e.g. `Q4/12 rapporteur group meeting...` | `LSApproval` |
| tr[9]/tc[2] | Deadline | e.g. `1 September 2026` | `LSDeadline` |
| tr[10]/tc[2] | Contact 1 — Name/Org/Country | Tab-separated fields | `Normal` |
| tr[10]/tc[3] | Contact 1 — Tel/E-mail | Tab-separated with labels | `Normal` + tabs @ 794 twips |
| tr[11] | Contact 2 | Clear with `""` if unused | `Normal` |

**Note:** The LS template has 6 table columns (not 2). Cells use `colspan`
and `rowspan`:

- tr\[1\]: 4 visible cells with colspans 1/2/2/1
- tr[3] onward: cells span across all 6 columns

Populate via officecli batch targeting the style names rather than paraIds:

```json
[
  { "command": "set", "path": "/body/tbl[1]/tr[1]/tc[2]/p",
    "props": { "text": "4/12" } },
  { "command": "set", "path": "/body/tbl[1]/tr[4]/tc[2]/p",
    "props": { "text": "LS on ...", "style": "TSBHeaderTitle" } }
]
```

### LS-specific fields

- **Abstract** is in a separate table (`/body/tbl[2]`), same structure as
  the contribution template.
- The LS body follows after the abstract table, with no instruction
  paragraphs to delete (unlike the contribution template).
- The first body paragraph is at `/body/p[paraId=70FBDF66]` in the template.

______________________________________________________________________

## Heading conventions (ITU-T-specific)

- **No hard-coded numbers in heading text.** The template's heading styles
  have automatic outline numbering. Write just the title: `"Introduction"`
  not `"1\tIntroduction"`.
- `Headingb` style is used for sub-headings *within a proposed clause
  block* (e.g. `"7.5.4 Maximum absolute prediction error (maxabs)"`,
  subsection labels `"a)\tUnconstrained least-squares fit"`). These appear
  in the TOC as `Heading_b` entries but do NOT get automatic numbering.

______________________________________________________________________

## Batch workflow patterns

### General workflow

1. **Start from template**: `Copy-Item "docs\template.docx" -Destination "<output>.docx" -Force`
2. **Resident mode**: `mise x github:iOfficeAI/OfficeCLI -- officecli open <doc>` before editing; `mise x github:iOfficeAI/OfficeCLI -- officecli close <doc>` at end.
3. **Batch mode**: pipe JSON arrays to `mise x github:iOfficeAI/OfficeCLI -- officecli batch <doc>`. Each JSON
   array must contain at most 12 JSON command objects. If more are needed,
   split into sequential batch calls.
4. **Validate frequently**: `mise x github:iOfficeAI/OfficeCLI -- officecli validate <doc>` after every major
   batch update.

### Common errors

| Error | Root Cause | Fix |
|-------|-----------|-----|
| Conclusion heading missing | Batch added heading + table together; table `set` commands failed (index didn't exist yet) | Split: add heading separately, then table, then fill with dedicated batch |
| Paragraphs reversed in `add` with `after` | Each `add` with `after: anchor` inserts immediately after the anchor, pushing any previously added paragraphs down | Submit `add` commands in **reverse reading order** (last paragraph first, first paragraph last). The first add ends up furthest from the anchor, the last add ends up closest. |
| `\left\right` with subscripts crashes equation | OMML parser limitation | Use plain `(` `)` delimiters |
| "Body Text" style not found | Template uses `Normal` as body style | Use `Normal` for body paragraphs |
| Running header shows placeholder | Header paragraph r[4] not updated | Target `/header[1]/p[@paraId=00100052]/r[4]` and set text |
| `ind.left` + `alignment` in one command | Schema ordering bug in officecli | Split into separate `add` + `set` calls |

### Indentation for proposed clause text

Text inside a proposed new/amended clause uses `"ind.left":"720"`
(720 twips = 0.5 inch). Sub-items use `"ind.left":"1080"`.

______________________________________________________________________
