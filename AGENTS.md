# PDF-to-EPUB operating manual

Produce a readable, source-faithful ebook with correct reading order, structure,
notes, typography and illustrations. An EPUB that merely opens is incomplete.
Treat extraction as source recovery. Keep every correction reproducible.

## Start here

1. Read this file and the [prototype workflow](conversion/README.md#prototype-early).
   On Linux, check `/etc/os-release` for NixOS. If the current environment lacks
   a conversion tool or Python module, try the [Nix tool workflow](conversion/README.md#tool-access-on-nixos)
   before treating it as a blocker.
2. Identify the likely source and choose one representative page or section.
   Once you can name a useful, reversible extraction or build step, write
   the first artifact and run that step. Record any provisional source choice
   in `STATUS.md` and resolve it before release.
3. Read the relevant guide section when you reach the feature it governs.
   Reopen a guide for a specific question raised by the source or a test run.
   Keep the next action in `STATUS.md` so rereading does not restart planning.
4. Use the [release gates](#release-gates) on every conversion or rebuild.
   Read [validation details](conversion/guides/validation.md) before release.

The guides are part of this manual. Their separation reduces unrelated reading;
it does not make applicable instructions optional. Existing book recipes vary:
verify which checks they actually run rather than assuming a previous builder
already enforces the current manual. The [release runner](conversion/common/README.md#release-runner)
enforces execution and evidence freshness; book-specific checks and actual
source/visual review still establish correctness.

## Non-negotiable rules

- Preserve the governing source's prose, edition, translation and hierarchy.
  A cleaner transcription is evidence, not automatically the authority.
- Never assume one physical PDF page belongs to one chapter or one text stream.
- Preserve semantic structure rather than print geometry. Keep physical page
  numbers separate from printed folios and reflowed reader pagination.
- Preserve authored prefaces, introductions, forewords, acknowledgments and
  other substantive front matter. Omit generic advertisements and blank leaves
  unless needed or requested. Follow the [publication-details rule](conversion/guides/structure.md#preserve-substantive-front-matter)
  for optional publisher matter. Record omissions individually.
- Do not silently rewrite prose. Confirm obvious source typos in context, repair
  them narrowly, record the source location and report editorial corrections.
  Preserve ambiguous wording, dialect, names and intentional notation.
- Generalize detection more aggressively than correction. A suspicious mark
  triggers review; it does not authorize a global replacement.
- Put a correction in the builder, never only in the generated EPUB. Keep
  source evidence, reviewed exceptions and regression assertions with the book.
- Save conversion state to disk as you go. Start `STATUS.md` in the work
  directory, save the intermediate text, evidence and decisions as each stage
  or review batch finishes, and record the next action. After an interruption,
  read that file first and resume from the last verified checkpoint. Follow
  [the checkpoint workflow](conversion/README.md#checkpoint-and-resume).
- Validate the final package and a reader-generated export. Text coverage,
  structure, emphasis and image correctness need separate evidence.
- A reported defect triggers a whole-book search for the same failure class.
  Rebuild and revalidate after repair; do not patch only the example.

## Choose the source workflow

Classify by what the PDF actually contains, not its filename or selectable-text
status. A book can require several routes on different pages.

| Source or condition | Required approach | Detailed rules |
| --- | --- | --- |
| Complete authoritative HTML edition | Verify edition and every chapter; recover semantic markup and local illustrations; remove website chrome. | [Sources](conversion/guides/sources.md) |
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

Start with a small prototype before the full-book stages below. Write the
first useful material to disk immediately, even if it is raw, incomplete, or
contains syntax errors. Run the prototype early and use actual output or
errors to choose the next small edit. Save each increment as you go. Once a
draft EPUB exists, use it for detailed proofreading and visual review. Keep
drafts in the working directory. A prototype or draft is an internal checkpoint.
Continue through the full build, required whole-book review and final validation
in the same run. Share the EPUB only after the applicable gates pass, unless
the user explicitly requests a preview. If blocked, save the checkpoint and
report the specific blocker and remaining work without handing off the draft.

1. **Inspect and inventory.** Determine page count, edition, text reliability,
   layouts and typefaces. Inspect representative and suspicious rendered pages.
   Inventory retained sections, notes, figures, tables, equations and omissions.
2. **Map ownership and boundaries.** Record physical pages and source regions.
   Split shared pages at verified headings. Identify body, notes, captions,
   sidebars and graphics as independent streams before ordering text.
3. **Recover text and style evidence.** Preserve original coordinates separately
   from joined text. Use trustworthy embedded fonts first; use independent OCR
   and calibrated pixel evidence where needed. Store ambiguous decisions.
4. **Reconstruct complete semantic blocks.** Join physical lines within prose,
   quotation paragraphs and list items; preserve real verse and dialogue breaks.
   Recover whole lists and continued panels. Place floats at safe boundaries.
5. **Apply reviewed corrections and formatting.** For OCR-derived text, call
   `apply_common_ocr_corrections` after extraction and again after joining.
   Recover complete emphasis spans after structural transfers; preserve genuine
   mixed styles. Apply prose typography across inline markup without losing links.
6. **Assemble and package.** Generate headings once, semantic XHTML, navigation,
   visible linked notes, local responsive assets and at least a minimal cover image.
7. **Perform a fresh whole-book second pass before delivery.** This is mandatory;
   do not wait for the user to request another proofread. After the first complete
   conversion and its repairs, review the entire packaged reading stream again,
   including preliminaries, notes and every chapter. Recheck OCR/spelling
   candidates, paragraph joins, lists, quotations, punctuation, repetitions,
   notation and emphasis in context. Check roman surroundings as well as styled
   words, and complete structures rather than repaired examples alone. Resolve
   findings against the source, repair the recipe and inspect the rebuilt reader
   result. Record the second pass separately in QA; reusing the first inventory,
   checking only reported defects or merely opening the EPUB does not count.
8. **Run every applicable release gate below on the final artifact.** After any
   change, rerun affected source/style/object checks, rebuild, then rerun package
   validation and reader export. A stale successful report is not evidence.

For a narrow revision to a verified EPUB, review the affected passages and
prove that the rest of the package is unchanged before reusing earlier review
evidence. For a new conversion or a substantive rebuild, complete the full
whole-book review above. Resolve findings that affect the release, then deliver.
Further polishing passes are optional unless the user requests them.

## Release gates

Keep a book-specific QA record with the output filename/checksum, checks run,
results, reviewed exceptions and remaining limitations. Mark a feature genuinely
absent as not applicable with a reason. Generating a candidate report is not the
same as resolving its findings. Do not claim a pass for an unperformed check.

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

When push access is available, automatically commit and push completed, validated
repository changes to the configured remote branch without asking again. Review
the diff, run applicable checks, and include only task-related files. Respect
ignored source/output directories; do not force-add them. Use an ordinary push;
never force-push or overwrite unrelated work. If access or a remote change blocks
the push, preserve the local work and report the blocker. Follow any explicit
user instruction to defer committing or pushing.

For every reader report, find the defect in the package and source, identify
its cause, audit that failure class throughout the book, repair the recipe,
add positive and negative regressions where useful, rebuild, validate and inspect
the reader result. Apply the same maintenance step to defects found during your
own review. As soon as a source-verified finding yields a reusable rule, update
the relevant topical guide in the same work session. Record the guide section
in the book's status or QA record so the evidence and the shared rule can be
found again. Safe shared repairs require constrained matching and focused
tests, including valid lookalikes; ambiguous repairs remain book-specific.

Commit and push each coherent, checked guide or shared-code update promptly
when push access is available. A validated documentation fix can ship while
the book is still being repaired. Book delivery, a future review pass, or
more examples are unnecessary prerequisites. Keep publication independent
of book-specific artifacts and follow the push safeguards above.

Keep one authoritative rule per topic. Extend its section rather than appending
a chronological lesson at the end of this file. Put policy and release gates
here, source/feature procedures in `conversion/guides/`, orchestration in
`conversion/README.md`, and actual APIs, defaults, tests and limitations in
`conversion/common/README.md`. Reconcile obsolete or conflicting rules when
updating; do not let an old blanket omission or automatic-correction rule
survive beside its narrower replacement.
