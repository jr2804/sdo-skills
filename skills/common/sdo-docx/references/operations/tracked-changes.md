# OOXML Tracked Changes Patterns

Correct XML structures for revision marks in .docx documents. These must be
applied via `officecli raw-set` -- high-level commands cannot produce them.
Keep every edit minimal -- word- or phrase-level, never a wholesale
delete-and-reinsert (`references/operations/tracked-changes-advanced.md`).
That file also covers edits inside other authors' revisions, fields,
equations, author renaming and verification in Word.

## Critical rule: paragraph mark and runs are marked separately

| Scope | Paragraph mark (`<w:pPr>/<w:rPr>`) | Content runs |
|-------|-------------------------------------|--------------|
| Entire paragraph inserted | `<w:ins .../>` | wrapped in `<w:ins>`, text in `<w:t>` |
| Run inserted within existing paragraph | -- | wrapped in `<w:ins>`, text in `<w:t>` |
| Entire paragraph deleted | `<w:del .../>` | wrapped in `<w:del>`, text in `<w:delText>` |
| Run deleted within existing paragraph | -- | wrapped in `<w:del>`, text in `<w:delText>` |

**A marker on the paragraph mark covers only the paragraph mark.** Its runs
need their own `<w:ins>`/`<w:del>` wrapper; otherwise Word shows the text as
unchanged and only the pilcrow as revised. Inside `<w:pPr>`, `<w:rPr>` comes
after `<w:pStyle>` (schema order).

______________________________________________________________________

## Pattern 1: Inserted paragraph (entire paragraph is new)

```xml
<w:p>
  <w:pPr>
    <w:pStyle w:val="NO"/>
    <w:rPr>
      <w:ins w:id="1" w:author="Author Name" w:date="2026-05-22T10:00:00Z"/>
    </w:rPr>
  </w:pPr>
  <w:ins w:id="2" w:author="Author Name" w:date="2026-05-22T10:00:00Z">
    <w:r>
      <w:t xml:space="preserve">NOTE: New note text added to the document.</w:t>
    </w:r>
  </w:ins>
</w:p>
```

**Key points:**

- `<w:ins/>` inside `<w:pPr>/<w:rPr>` marks the new paragraph mark; the
  `<w:ins>` around the runs marks the text
- Content uses normal `<w:t>` (not `<w:delText>`)
- `w:id` must be unique across all tracked changes in the document
- Leave the preceding paragraph untouched: a deletion marker on its
  paragraph mark would merge it with the new paragraph on accept

______________________________________________________________________

## Pattern 2: Deleted paragraph (entire paragraph removed)

```xml
<w:p>
  <w:pPr>
    <w:rPr>
      <w:del w:id="2" w:author="Author Name" w:date="2026-05-22T10:00:00Z"/>
    </w:rPr>
  </w:pPr>
  <w:del w:id="3" w:author="Author Name" w:date="2026-05-22T10:00:00Z">
    <w:r>
      <w:delText xml:space="preserve">Old paragraph text that is being removed.</w:delText>
    </w:r>
  </w:del>
</w:p>
```

**Key points:**

- `<w:del/>` inside `<w:pPr>/<w:rPr>` deletes the paragraph mark (the
  paragraph merges with the next one on accept); the `<w:del>` around the
  runs deletes the text
- Content MUST use `<w:delText>` (not `<w:t>`) -- otherwise text appears
  as still present with only the deletion marker
- `xml:space="preserve"` is critical on `<w:delText>` to preserve leading/
  trailing spaces

______________________________________________________________________

## Pattern 3: Inserted run (text added within existing paragraph)

```xml
<w:p>
  <w:pPr>
    <w:pStyle w:val="Normal"/>
  </w:pPr>
  <w:r>
    <w:t>Existing text remains unchanged.</w:t>
  </w:r>
  <w:ins w:id="3" w:author="Author Name" w:date="2026-05-22T10:00:00Z">
    <w:r>
      <w:rPr>
        <w:rFonts w:ascii="Calibri" w:hAnsi="Calibri"/>
        <w:sz w:val="22"/>
      </w:rPr>
      <w:t xml:space="preserve"> New text inserted at this point.</w:t>
    </w:r>
  </w:ins>
  <w:r>
    <w:t>More existing text after the insertion.</w:t>
  </w:r>
</w:p>
```

**Key points:**

- `<w:ins>` wraps complete `<w:r>` elements as a child of `<w:p>`
- The inserted `<w:r>` should inherit or explicitly set the same
  formatting as surrounding runs
- Content uses normal `<w:t>` (not `<w:delText>`)

______________________________________________________________________

## Pattern 4: Deleted run (text removed within existing paragraph)

```xml
<w:p>
  <w:pPr>
    <w:pStyle w:val="Normal"/>
  </w:pPr>
  <w:r>
    <w:t>Text before the deletion.</w:t>
  </w:r>
  <w:del w:id="4" w:author="Author Name" w:date="2026-05-22T10:00:00Z">
    <w:r>
      <w:delText xml:space="preserve">This text is marked for deletion.</w:delText>
    </w:r>
  </w:del>
  <w:r>
    <w:t xml:space="preserve"> Text after the deletion.</w:t>
  </w:r>
</w:p>
```

**Key points:**

- `<w:del>` wraps complete `<w:r>` elements as a child of `<w:p>`
- Content MUST use `<w:delText>` (not `<w:t>`) -- `<w:t>` with `<w:del>`
  does not render as tracked-deleted
- `xml:space="preserve"` is critical on `<w:delText>`

______________________________________________________________________

## Pattern 5: Inserted paragraph preceded by run-level deletion

When inserting a new paragraph after existing text and also deleting some
of the preceding paragraph's runs, combine patterns:

```xml
<!-- Preceding paragraph with a deleted suffix -->
<w:p>
  <w:pPr>
    <w:pStyle w:val="Normal"/>
  </w:pPr>
  <w:r>
    <w:t>Text that stays.</w:t>
  </w:r>
  <w:del w:id="5" w:author="Author Name" w:date="2026-05-22T10:00:00Z">
    <w:r>
      <w:delText xml:space="preserve"> text being removed.</w:delText>
    </w:r>
  </w:del>
</w:p>

<!-- New fully inserted paragraph -->
<w:p>
  <w:pPr>
    <w:pStyle w:val="Normal"/>
    <w:rPr>
      <w:ins w:id="6" w:author="Author Name" w:date="2026-05-22T10:00:00Z"/>
    </w:rPr>
  </w:pPr>
  <w:ins w:id="7" w:author="Author Name" w:date="2026-05-22T10:00:00Z">
    <w:r>
      <w:t>New paragraph with revision mark visible.</w:t>
    </w:r>
  </w:ins>
</w:p>
```

______________________________________________________________________

## Required attributes

| Attribute | Value | Notes |
|-----------|-------|-------|
| `w:id` | Positive integer | Must be unique across ALL tracked changes in the document. Compute max + 1 across all `w:ins`/`w:del` **and** all `w:bookmarkStart`/`w:bookmarkEnd` elements -- bookmark ids share the same space. |
| `w:author` | Author name string | Must match the document's current author or the name shown in the revision. Use `mise x github:iOfficeAI/OfficeCLI -- officecli get <doc> "//w:ins/@w:author"` to find existing author names. |
| `w:date` | ISO 8601 timestamp | `2026-05-22T10:00:00Z` format. Use current date/time. |

______________________________________________________________________

## Finding the next available `w:id`

```bash
mise x github:iOfficeAI/OfficeCLI -- officecli query doc.docx "inserts" --json
# Parse the max `w:id` across all <w:ins> and <w:del> elements.
# Include <w:bookmarkStart>/<w:bookmarkEnd>: their w:id values share the
# same space. Use max_id + 1 for the new change marker.
```

______________________________________________________________________

## Common mistakes

| Wrong | Why it fails |
|-------|-------------|
| New paragraph marked only in `<w:pPr>/<w:rPr>`, runs not wrapped | Only the pilcrow is shown as inserted; the text looks unchanged. Wrap the runs in `<w:ins>` too. |
| `<w:pPr><w:rPr>...</w:rPr><w:pStyle .../></w:pPr>` | Schema order violated: `<w:pStyle>` comes first, `<w:rPr>` near the end. |
| `<w:del><w:r><w:t>text</w:t></w:r></w:del>` | Run-level deletion with `<w:t>` instead of `<w:delText>` -- text not shown as deleted. |
| `xml:space` missing on `<w:delText>` | Leading/trailing spaces in deleted text are stripped. |
| Deletion marker on the preceding paragraph mark when inserting a paragraph | Accepting merges the preceding paragraph into the new one. Mark only the new paragraph. |
| Reusing `w:id` values | Revision markers collide; some changes may not render correctly. The id space also includes `<w:bookmarkStart>`/`<w:bookmarkEnd>`. |

______________________________________________________________________

## Pattern 6: Modifying text already inside `<w:ins>` — inherit context, don't wrap

When existing text inside `<w:ins w:author="X">` needs to be modified
(e.g. replacing a hardcoded reference tag with a REF field), **do not add
a new `<w:ins>` wrapper**. Instead, replace the run span in-place. The
new runs automatically inherit the surrounding `<w:ins>` context,
preserving the original author and date without any extra markup.

Use this only when the change belongs to author X (fixing X's own,
unreviewed draft). When the change must stay visible under another author,
split X's insertion around a new `<w:ins>` instead -- see
`references/operations/tracked-changes-advanced.md`.

**Before (hardcoded reference inside existing ins):**

```xml
<w:ins w:id="1860" w:author="Ungerechts, Torsten" w:date="2026-05-07T...">
  <w:r><w:t>signal level according to [ITU-T P.56].</w:t></w:r>
</w:ins>
```

**After (REF field replacing tag — same ins context, no new wrapper):**

```xml
<w:ins w:id="1860" w:author="Ungerechts, Torsten" w:date="2026-05-07T...">
  <w:r><w:t>signal level according to [</w:t></w:r>
  <w:r><w:fldChar w:fldCharType="begin"/></w:r>
  <w:r><w:instrText xml:space="preserve"> REF REF_ITUT_P56 \h </w:instrText></w:r>
  <w:r><w:fldChar w:fldCharType="separate"/></w:r>
  <w:r><w:t xml:space="preserve">ITU-T P.56</w:t></w:r>
  <w:r><w:fldChar w:fldCharType="end"/></w:r>
  <w:r><w:t>].</w:t></w:r>
</w:ins>
```

**Implementation:** Replace from `fr.start` (start of first involved run)
to `lr.end` (end of last involved run). Everything before `fr.start`
contains the open `<w:ins>` tag; everything after `lr.end` contains its
closing `</w:ins>`. The new runs sit naturally inside that context.

**Key rule:** the brackets `[` and `]` are **kept as literal text** in
adjacent runs. Only the tag text between them is replaced by the REF field.
Never add extra brackets around the REF field.

**Auto-skip deleted text:** Deleted text uses `<w:delText>`, not `<w:t>`.
Any scanner based on `re.findall(r'<w:t[^>]*>([^<]+)</w:t>', pxml)` will
automatically skip deleted content — no special filtering needed.

**Idempotency:** After a paragraph is fixed, the REF field's display text
(e.g. `<w:t>ITU-T P.56</w:t>`) still appears in the `<w:t>` stream and
would re-match a tag pattern scan. Guard against double-replacement by
checking `' REF REF_' in pxml` before scanning for tags to replace.

______________________________________________________________________

## Tracked style changes: `<w:pPrChange>`

Fixing a mis-styled paragraph with Track Changes wraps the OLD paragraph
properties in `<w:pPrChange>` inside the new `<w:pPr>`:

```xml
<w:p>
  <w:pPr>
    <w:pStyle w:val="Note"/>
    <w:pPrChange w:id="1870" w:author="Reimes, Jan" w:date="2026-12-01T10:00:00Z">
      <w:pPr>
        <w:jc w:val="both"/>
      </w:pPr>
    </w:pPrChange>
  </w:pPr>
  <w:r><w:t>NOTE 1 – An example note corrected to the Note style.</w:t></w:r>
</w:p>
```

The visible `<w:pPr>` carries the corrected formatting; the inner
`<w:pPr>` records what was there before.

**Schema guardrail:** the inner `<w:pPr>` uses `CT_PPrBase` and must NOT
contain `<w:rPr>`, a nested `<w:pPrChange>`, or `<w:sectPr>`. When
copying the old properties, strip those three elements. `officecli
validate` may not flag the extra elements, but Word reports the part as
corrupt.
