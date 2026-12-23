# PDF-to-EPUB operating manual

Produce a readable, source-faithful EPUB with verified structure, typography,
notes and illustrations. Keep every correction reproducible.

## Start here

1. If resuming, read [the checkpoint](conversion/README.md#checkpoint-and-resume)
   first. Otherwise record a likely source in `tmp/pdfs/<book>/STATUS.md` and
   [run a small prototype](conversion/README.md#prototype-early). Save useful
   partial output immediately.
2. On Linux, check `/etc/os-release`. If a tool or Python import fails on NixOS,
   try [the Nix tool workflow](conversion/README.md#tool-access-on-nixos).
3. Use the tables below to find the guide sections needed for the next step.
   Reopen a guide when the source or a run raises a specific question.
4. Before delivery, follow the [release gates](#release-gates) and
   [validation guide](conversion/guides/validation.md). Check which gates an
   existing recipe actually runs.

## Non-negotiable rules

- Establish which edition governs each passage. Use other transcriptions,
  extractor output, OCR confidence and style classifiers as evidence. Preserve
  wording, translation, hierarchy and substantive content. Follow the
  [front-matter policy](conversion/guides/structure.md#preserve-substantive-front-matter)
  and record deliberate omissions.
- Assign each source fragment a verified role before joining or styling it.
  Account for it as reflowable text, part of an asset, or a reviewed exclusion.
  A physical page can contain several sections or independent streams. Keep
  source coordinates, physical PDF pages, printed folios and reader pagination
  distinct.
- Correct only source-supported defects. For an unmistakable source typo,
  record the original, replacement and location, and disclose the correction.
  Preserve ambiguous wording, dialect, names and intentional notation.
- Generalize detection more aggressively than correction. Fix confirmed defects
  in the recipe or its data. Search the whole book for the same failure class
  and check matching examples that should survive. Retain evidence and reviewed
  exceptions.
- Save artifacts and decisions in resumable batches. Record the next executable
  action in `STATUS.md`.

## Choose the source workflow

Classify the actual source regions. One PDF can contain native text, hidden
OCR, vector illustrations and scanned plates.

| Source or condition | Required approach | Detailed rules |
| --- | --- | --- |
| Structured HTML or EPUB | Verify edition and section coverage. Preserve semantic markup and local assets. Check embedded styles, navigation and auxiliary documents. Remove website or converter material outside the work. | [Sources](conversion/guides/sources.md) |
| Existing EPUB or cleaned transcription plus an authority | Inventory both; align passages; retain only source-supported text and typography; rebuild damaged package/navigation as needed. | [Sources](conversion/guides/sources.md) |
| Reliable digitally typeset PDF | Use positioned characters, fonts, glyphs and baselines; compare retained text and emphasis; inspect tables, scripts and reading order. Do not run OCR spelling cleanup merely for consistency. | [Structure](conversion/guides/structure.md), [Typography](conversion/guides/typography.md) |
| Scan with an OCR text layer | Compare selectable text with rendered pages and independent OCR. Recover missing regions and typography from the image; retain coordinates. | [OCR](conversion/guides/ocr.md), [Typography](conversion/guides/typography.md) |
| Scan without usable text | OCR positioned regions; recover columns, independent streams and formatting; verify against pixels. | [OCR](conversion/guides/ocr.md), [Structure](conversion/guides/structure.md), [Typography](conversion/guides/typography.md) |
| Selectable PDF made from a damaged transcription | Distinguish corruption already visible in the source from new extraction errors. Use a matching original scan when available. | [Sources](conversion/guides/sources.md), [OCR](conversion/guides/ocr.md) |
| Outlined, image-only or designed text region | A blank extraction does not prove a blank page. Recover outlined prose by reviewed OCR; preserve designed pages as images when their arrangement is substantive. | [Sources](conversion/guides/sources.md#outlined-text-in-pdfs), [Illustrations](conversion/guides/illustrations.md) |

Before fresh OCR, check whether a complete, suitable structured edition exists.
Do not substitute another edition or translation merely because it is easier.

## Load rules for the book's features

| Feature or observed failure | Consult when working on it |
| --- | --- |
| Chapter/part boundaries, paragraphs, block quotations, dialogue, notes, indexes, print references or keeping a source-page dedication together | [Structure](conversion/guides/structure.md) |
| Bullets, numbering, nesting, hanging continuations or lists interrupted by columns/images | [Lists](conversion/guides/lists.md), plus typography for label styles |
| Italics, bold, small capitals, fragmented styles, letter-spaced titles, quotations, apostrophes, dashes or punctuation spacing | [Typography](conversion/guides/typography.md) |
| Columns, floating figures, tables, exercise plates, musical notation, marginal notes, shaded panels, captions, image crops, spreads, decorative ornaments or drop caps | [Illustrations and layout](conversion/guides/illustrations.md) |
| Equations, scripts, fractions, stacked coefficients, overlaid operators or equation images | [Mathematics](conversion/guides/mathematics.md), including its failure inventory |
| Pāli, legacy transliteration fonts, detached accents or other scholarly diacritics | [OCR: transliterations](conversion/guides/ocr.md#pāli-and-other-scholarly-transliterations), plus typography rules |
| Academic papers, abstracts, positioned tables or figures | [Sources: academic papers](conversion/guides/sources.md#academic-papers-and-positioned-objects), plus applicable object/math rules |
| Cover, metadata, packaging, corrupt archives, reader checks or final review | [Validation](conversion/guides/validation.md) |

## Required order of work

1. **Inspect and map.** Verify the edition, source coverage and section openings. Inventory notes, figures, tables, equations and omissions. Separate text and objects into source regions before deciding reading order.
2. **Recover and reconstruct.** Keep positioned text, glyphs, style evidence and original assets separate from joined prose. Reconstruct complete semantic blocks, lists and notes. For OCR-derived text, run `apply_common_ocr_corrections` after extraction and again after joining.
3. **Package a full draft early.** Build semantic XHTML, navigation, note links and a locally embedded cover. Use the draft for detailed source comparison. Repair through the recipe, then rebuild.
4. **Review again.** After the first complete build and repair cycle, perform a fresh [whole-book second pass](conversion/guides/validation.md#mandatory-whole-book-second-pass). Record it separately. A first-pass inventory or a check of only reported defects does not count.
5. **Validate the final artifact.** Run the applicable gates below after the last rebuild. Finish the full run before delivery. Share drafts only when explicitly requested. If blocked, checkpoint and report the blocker and remaining work.

For a narrow revision to a verified EPUB, compare it against the verified
baseline and use the [narrow-revision workflow](conversion/README.md#release-orchestration).
For new conversions and substantive rebuilds, complete the full sequence. Further
polishing passes are optional unless requested.

## Release gates

Keep a book-specific QA record with the output filename/checksum, checks run,
results, reviewed exceptions and remaining limitations. Record genuinely absent
features with a reason. To omit an entire gate, follow the
[runner's not-applicable contract](conversion/common/README.md#release-runner).
Resolve candidate findings and report unperformed checks accurately.

Use the release runner with a book-specific configuration for new conversions
and substantive rebuilds. Adapt existing validators instead of replacing their
source checks with generic ones. A runner pass requires fresh automated checks,
the shared audit, a new Calibre text export, and separately recorded second-pass
and visual reviews bound to the final artifact and reviewed evidence. Verify
the release receipt immediately before delivery; changed inputs or evidence
invalidate it. See [the workflow](conversion/README.md#release-orchestration).

| Gate | Required evidence |
| --- | --- |
| Edition and coverage | Every retained chapter/part/preliminary section and its actual opening accounted for; correct order; documented omissions; no unexplained excluded source text. |
| Text and structure | Retained source stream reconciled after documented changes; no duplicated headings, running heads, leaked folios or bleed-through; complete paragraphs, lists and notes in verified order. Character counts alone cannot pass this gate. |
| Textual sanity | Review cross-line joins, leading/trailing spaces, fused/split words, false hyphens, digit/letter confusion, unexpected capitals/scripts/symbols, punctuation clusters, unmatched brackets, repetitions and stranded fragments across the whole packaged text. Apply language-aware rules. |
| Whole-book second pass | Separate post-conversion proofreading record covering the complete packaged reading stream, with checks run, source-reviewed decisions, resulting repairs and final reader verification. No unresolved findings or unperformed checks represented as a pass. |
| Typography | Typographic prose quotes/apostrophes actually applied; measurements and notation classified separately; nested and continued quotations preserved. No unexplained partial-word styling, fragmented titles, extraction-only tracking, short style outliers or style leaks. Test both emphasized and roman boundaries. |
| Objects and layout | Source inventory reconciled with packaged figures/tables/formulas; every crop edge and association reviewed; captions and derived alternative text agree; no duplicate prose inside assets; native quality and spread relationships verified where applicable. |
| Notes and links | Expected entries and reference occurrences checked separately, including repeated references; all forward/back/fragment targets resolve; notes remain readable. A count alone cannot prove correct note order or association. |
| Container and metadata | ZIP integrity; `mimetype` first and uncompressed; XML/XHTML well formed; manifest/spine/navigation/asset references resolve; title, author, language and cover correct; no source filenames, local paths or internal placeholders leaked. |
| Reader export | Export the **packaged EPUB** with Calibre; verify complete retained blocks and corrected contexts, headings, notes and list values. Check spaces and punctuation as well as alphanumeric coverage. |
| Visual review | Inspect cover/title-page typography, navigation and visible contents, all section openings/transitions, note sections, block quotation structure, representative quotations/lists/styles, repaired joins and figure-list captions; inspect every special repair, crop edge and applicable image/math case against the source at usable reader sizes. Text export cannot prove graphical interiors. |
| Reproducibility and delivery | Repairs and exceptions live in the recipe; regressions pass against final output; QA evidence matches its checksum; deliver the actual rebuilt EPUB and report material limitations or source editorial corrections. |

Use shared detectors from [the helper catalog](conversion/common/README.md),
plus book-specific checks. Run the shared packaged-text/style audit as a release
gate: every finding must be repaired or individually source-reviewed; an
inventory-only report is not a pass. Know their limits: the curly-quote audit
does not flag ordinary ASCII quotes; a word-only comparison ignores punctuation; image
counts do not prove crop completeness; font metadata does not prove visible
formatting. Add explicit checks for those gaps.

## Files and output names

```text
AGENTS.md                       # operating contract and routing
conversion/README.md             # engineering workflow
conversion/guides/              # detailed general rules, grouped by topic
conversion/common/              # book-independent code and focused tests
input/                          # supplied source material; preserve originals
tmp/pdfs/<book>/                # recipe, corrections, validators, evidence,
                                # covers, extraction, caches and reader QA
output/epub/                    # final deliverables
```

Book-specific builders, fixtures, OCR drivers, thresholds, covers and overrides
belong under `tmp/pdfs/<book>/`. Only genuinely book-independent algorithms and
tests belong in `conversion/common/`. General instructions must remain outside
`tmp/`; promote methods rather than a book's particular spelling corrections.
The diagram is a layout convention, not a requirement to relocate user files.

Name output `Title - Author.epub` by default. For two authors use
`Title - Author, Author.epub`; for three or more use
`Title - First Author et al.epub`. Keep credited names and order; do not invent
abbreviations. Replace only filename-unsafe characters. Use the identical path
in builder, validator and delivery link. An explicit user filename overrides this.

## Correction and documentation maintenance

When push access is available, promptly commit and push each coherent, checked
repository change to the configured remote branch. Review the diff and checks,
stage only related files, respect ignored source/output directories, and use an
ordinary push. Preserve local work and report a blocked push. Honor explicit
instructions to defer committing or pushing.

During reader-reported and self-discovered repair batches, promote reusable causes,
diagnostics or procedures into the existing topical rule. Link the rule from the
book's status or QA record. Keep exact corrections and ambiguous decisions with
the book. Shared automatic repairs need narrow matching and focused tests,
including valid lookalikes. A validated shared change can ship while book review
continues.

Keep one authoritative home for each kind of instruction. Use this file for policy
and release gates, `conversion/README.md` for workflow, `conversion/guides/` for
source and feature procedures, and `conversion/common/README.md` for actual APIs,
defaults and limitations. Replace obsolete guidance when a rule changes.
