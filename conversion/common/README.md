# Shared helper catalog

This catalog describes helper APIs and their limits. Use the
[conversion workflow](../README.md) to choose where a helper belongs in a recipe.

| Task | Interfaces |
| --- | --- |
| Assemble a package or run a release | [EPUB assembly](#epub-assembly), [release runner](#release-runner) |
| Recover positioned text or normalize OCR | [Extraction and geometry](#extraction-geometry-and-reading-order), [OCR and spacing](#ocr-text-and-spacing) |
| Recover emphasis and repair notes | [Formatting evidence](#formatting-evidence-and-semantic-spans), [reviewed note recovery](#reviewed-note-recovery) |
| Inspect the packaged result | [Inline and package audits](#inline_auditpy), [quality detectors](#quality-detectors-and-package-policy-checks) |

## Dependencies and tests

Use Python 3. Most helpers use the standard library. Pixel analysis also needs
Pillow. EPUB packaging and OCR hOCR parsing need lxml. `scan_styles.py` needs NumPy. Digital font
inspection needs fontTools and a compatible PyMuPDF document supplied by the
caller. Batch recovery invokes external Poppler and Tesseract executables.
`common/tessdata/eng.traineddata` supplies the bundled English OCR model;
other languages and scholarly alphabets need reviewed source-specific handling.

From the repository root, with these dependencies available:

```sh
python3 -m unittest discover -s conversion/common -p 'test_*.py'
```

Focused tests are listed below. Modules use both repository-qualified and
sibling imports; use discovery from the root, or explicitly provide the root
and `conversion/common` on `PYTHONPATH` when invoking an individual test.

## EPUB assembly

Use `epub_tools.doc(title, language='en')` and `epub_tools.el(tag, text)` to
create XHTML, then call `epub_tools.package(work, output, title, authors,
documents, headings, assets=(), ...)`. Pass the documents as an ordered mapping
from root-level XHTML filenames to document elements. Pass TOC entries as
`(href, label, depth)` triples starting at depth 1. Declare image and font files
relative to `work`; provide a JPEG or PNG via `cover_asset` (default `cover.png`).
An optional `work/base-style.css` replaces the bundled default stylesheet.
`extra_css` appends book-specific styles. Ensure the output directory exists.
For a single short work, pass `include_contents_page=False` to begin reading
after the cover while keeping the reader's EPUB and legacy navigation.

The helper writes the cover page and both navigation formats, assembles the
spine and manifest, and returns the finished ZIP’s SHA-256. Pass a timezone-aware
`modified` datetime when a rebuild should reproduce the same bytes under the
same Python and compression runtime. Pass an `identifier` when there is a
known publication identifier. The fallback derives one from the book metadata.

New builders can import from `conversion.common.epub_tools`. To migrate a
local copy of the older packager, remove the unused `cover_lines` argument and
use keywords for subtitle, date, stylesheet additions, and the cover path.
Run the container, cover, and reader checks after migration.

[Runnable example](../recipes/README.md) ·
`python3 -m unittest discover -s conversion/common -p 'test_epub_tools.py'`

## Release runner

`release.py run CONFIG` executes a release against an **already built EPUB**;
`release.py verify REPORT` checks whether a successful receipt still matches
every bound file. Both exit nonzero on failure. Copy
[release.example.json](release.example.json) into `tmp/pdfs/<book>/release.json`
and adapt it; the template is not a ready-to-run book validator. Paths resolve
from the configuration directory, except review evidence paths, which resolve
from their review record's directory. The default command working directory is
the configuration directory; a check can set `cwd` explicitly.

The runner performs ZIP/XML/manifest/spine/navigation/fragment and basic
metadata/cover-declaration checks, the strict shared packaged audit, and a fresh
Calibre text export. It validates direct TOC labels and nested-list structure with
`navigation.validate_toc(root)`, including nonempty labels and destinations;
this does not independently parse a reader’s TOC or compare a legacy NCX.
It then runs book-specific commands sequentially without a
shell. Each successful command must create a **new** JSON report; the runner
deletes its old report first. Commands receive these argument placeholders:
`{epub}`, `{reader_text}`, `{work_dir}`, `{config_dir}`. Use argument arrays,
not shell command strings. Select the needed Python/runtime in that array.

Configure checks to cover every following gate, using these exact identifiers:

| Evidence supplied by book checks | Gate identifiers |
| --- | --- |
| Source/edition inventory and retained stream reconciliation | `edition_coverage`, `text_structure` |
| Source-reviewed textual candidates and complete style/roman boundaries | `textual_sanity`, `typography` |
| Object ownership/crops and note occurrence/entry associations | `objects_layout`, `notes_links` |
| Complete reading blocks, punctuation, headings and list values in the fresh reader text | `reader_export` |
| Recipe repairs, regressions and current QA evidence | `reproducibility` |

The runner supplies the mechanical `container_metadata` gate. Book checks may
also cover it to enforce expected title/author, image formats/pixels and other
source-specific policies. The generic check does **not** decode image interiors,
resolve CSS-dependent styles, verify typography/source coverage, or prove a
working link has the right semantic destination. These remain book obligations.

For covers, add a `container_metadata` check using `cover_audit.py` under a
Pillow-enabled runtime: `python cover_audit.py book.epub --report cover.json`.
It fully decodes the JPEG/PNG, checks its extension/media type and portable color
mode, reconciles EPUB 3 and legacy thumbnail declarations, and checks the first
spine image. Optional `--max-bytes N` enforces a book-specific mobile image budget;
there is no universal size limit. The report follows the release check contract.
It cannot establish CSS layout, image content, thumbnail legibility or behavior
in a particular Android reader; inspect extracted thumbnails and reader output.
Focused regressions: `python -m unittest conversion.common.test_cover_audit`.

A check's report must contain:

```json
{
  "epub_sha256": "the actual final EPUB SHA-256",
  "status": "pass",
  "unresolved_findings": 0,
  "summary": "What was actually checked, including reviewed exceptions"
}
```

Keep detailed book reports separately. An adapter should run the existing
validator, propagate failure, then produce this envelope only after its checks
pass. Do not stamp an old report with a new EPUB hash or claim source/style gates
from a container-only validator. A zero exit code without the new, correctly
bound report fails. `inputs` must include authoritative source files and all
recipe/correction/validation inputs needed to reproduce the checks; omission
from that list means the runner cannot track that dependency.

`second_pass` and `visual_review` require separate review-record paths under
`reviews`, using [release-review.example.json](release-review.example.json).
After performing each review, record `status: "pass"`, zero unresolved findings,
the actual reviewer, scope and decisions, the EPUB's SHA-256, and `evidence`
entries containing `path` and `sha256`. Bind **all** declared inputs; the second
pass must also bind `reader_text`. Bind relevant visual exports/contact sheets
and detailed review records for visual approval. Placeholders and pending
statuses deliberately fail. These records document agent/human review, not a
cryptographic identity or proof that a review was thorough.

Only `objects_layout` may be absent: add a nonempty reason under
`not_applicable.objects_layout`, omit that gate from commands, and supply a
review record under `reviews.objects_layout` with `status: "not_applicable"`.
The cover remains mandatory. Notes/link checks cannot be omitted even when no
footnotes exist because navigation still needs checking. Other gates always
apply, including review of a short article's complete reading stream.

The runner exports text again during release, so first produce the export and
complete review before recording its hash. If the new export differs, inspect
the difference and refresh the actual review; do not approve it by changing a
hash alone. `calibre` selects the command prefix (default `["ebook-convert"]`);
the EPUB and reader paths are appended automatically. No alternative converter
is implied by that setting. `timeout_seconds` defaults to 600 per command.

The final `work_dir/release-report.json` binds the EPUB, config, declared inputs,
the runner and its loaded shared detectors,
review records and evidence, Calibre text, shared audit, check reports and logs.
Failure replaces the previous pass; changed/missing files invalidate `verify`.
This enforces execution and freshness, not the truth of a custom check or review
claim. Run only trusted configurations. Tests: `test_release.py` covers successful
runs, missing gates, stale reviews/exports, command failures, artifact/evidence
mutation, unresolved findings, allowed absence and receipt verification.
Shared tests establish helper behavior, not the quality of a generated EPUB.

## Extraction, geometry and reading order

| Module / API | Input and output | Scope and limits | Focused tests |
| --- | --- | --- | --- |
| [section_boundaries.py](section_boundaries.py): `split_at_heading`, `section_fragments` | Page text + verified heading patterns/section map → section fragments. | Treat ranges as search bounds; split shared pages at headings. Missing expected headings fail instead of dropping unknown prefixes. | `test_conversion_quality.py` covers display stripping; shared-page splitting also needs each recipe's complete boundary assertions. |
| Same module: `strip_opening_display_blocks` | Opening text + generated title → text without represented display blocks. | Removes consecutive title/subtitle blocks only while words are accounted for by the generated title; preserve actual opening prose. | `test_conversion_quality.py` |
| [page_reconstruction.py](page_reconstruction.py): `starts_indented_paragraph` | Current line edge + continuation content edge → indent decision. | Measure from the block's text edge, not its number/bullet or preceding box. Caller classifies headings, lists and quotations first. | `test_page_reconstruction.py` |
| [page_reconstruction.py](page_reconstruction.py): `caption_panel_owners` | Positioned caption starts and proposed image boxes → possible owner indices for each start. | Shared, missing, or multiple owners expose rows that need visual checking. Calibrate the gap and horizontal tolerances to the source. | `test_page_reconstruction.py` |
| Same module: `drop_detached_boundary_debris` | Two page texts → cleaned preceding text + removed fragments. | Only tiny isolated uppercase tails before recognizable headings; not a general prose deletion rule. | `test_conversion_quality.py` |
| [digital_pdf.py](digital_pdf.py): `GlyphSemantics`, `recover_ligature`, `position_key` | Positioned font/glyph evidence → glyph semantics and text alignment keys. | Inspect supported CFF glyph names for small capitals/superscripts. Not all fonts expose them; absence is not proof of roman text. Does not OCR/rewrite prose. | Source-specific font and complete-stream checks; no dedicated shared test file. |
| Same module: `continues_wrapped_caption` | Adjacent positioned lines → caption continuation candidate. | Detect font-changing wrapped captions. Crop starts below the complete caption and stops before the next real subsection; review visually. | Source-specific crop and caption checks; no dedicated shared test file. |
| [sidebars.py](sidebars.py): `find_marginal_blocks` | Positioned lines + known main-prose IDs → marginal-block candidates. | Geometry and weighted font evidence support review; exclude captions, object labels and headings first. Does not choose semantic role or placement automatically. | `test_sidebars.py` |

## OCR text and spacing

### `tesseract_tsv.py`

`read_tesseract_tsv(path)` returns the positioned OCR rows, preserving literal
quotation marks. Tesseract's text field is not CSV-quoted: a CSV reader with
ordinary quote handling can consume subsequent rows into one recognized word.
The helper splits physical rows and checks their field counts. Validate retained
word-row counts before deriving layout or pixel-style evidence. Tests:
`test_tesseract_tsv.py`.

With a private tessdata directory lacking Tesseract's output configuration files,
request positioned outputs explicitly (`-c tessedit_create_hocr=1` and
`-c tessedit_create_tsv=1`, plus `-c tessedit_create_txt=1` when needed). Verify
every expected file and its rows before continuing; successful plain-text output
does not establish that hOCR or TSV evidence was produced.

### `ocr_corrections.py`

`apply_common_ocr_corrections(text)` applies constrained cross-book repairs to
**OCR-derived prose**. Call after extraction and again after line/page joining,
which may create a new fused token. Do not apply it to clean digital/HTML text
just to standardize the pipeline. Do not feed code or mathematics through it.

Rules include bounded forms such as `Ihave`, `ina`, `asystem`, `Itis`, `It"s`, `Mosi`,
`Yoii` and `selfknowledge`; valid substrings such as `Karenina`, `Otitis`,
`arthritis`, `Mosiac` and longer names must survive. These are OCR defaults,
not dictionary-based spelling correction; retain source-verified exceptions.
Whole-token `iato`/`Iato` becomes `into`/`Into`. A detached `a`/`A` is rejoined
only with the complete fragments `bolitionist`, `bolitionists` or `bolitionism`;
capitalization is preserved. Other detached initials remain review candidates,
and articles, logical symbols, longer tokens and all-capital identifiers survive.
Standalone prose `a//` is repaired to `all`; `a//b`, `a//2`, paths and spaced
division operators are preserved. Recalculate token-length style decisions
after a spelling/glyph repair, using the original positioned pixel evidence:
otherwise restored `all` can still fail a short-token emphasis filter.
The standalone `8c` ampersand repair needs source context because that token
can be meaningful in technical text.

The ordinal repair matches closed English compounds such as `twentyfirst` and
`nineteenthcentury`, including early/mid/late prefixes and numeric ordinals
in century forms. It also repairs `twentiehtcentury`. It preserves case and
leaves separately written ordinal–century phrases alone.

The false-wrap allowlist joins `battle-field` and `camou-flaged` and their
ordinary inflections. It handles both raw OCR line wraps and already-joined text.

Quotation-cluster rules cover demonstrated impossible OCR forms: duplicated
curly singles, malformed opening clusters, and a primary double-quote closer
when its span has no nested single opener. Valid nested quotations are protected.
This normalizer is **not** a complete straight-to-typographic quote converter.
Names, source-dependent glyphs, damaged note markers and ambiguous punctuation
remain positioned or contextual decisions in the book recipe.

Tests: `test_ocr_corrections.py`.

### `prose_spacing.py`

- `spacing_edits(text)` returns constrained edits.
- `normalize_prose_spacing(text)` applies them to plain prose.
- `normalize_xhtml_prose_spacing(root)` applies them across inline markup while
  preserving the DOM and respecting block, `br`, code and formula boundaries.

Repairs include a word fused to an opening curly double quote, a stray space
between English nested curly openers (`“ ‘` → `“‘`), a stray space
before a sentence stop, and missing comma spaces in a constrained enumeration
of at least three short integers with `and` or `or`. Preserve ellipses,
decimals, thousands groups and mathematical notation. The common OCR normalizer
calls the plain-text helper; clean structured sources can call the XHTML form
when an extraction defect is demonstrated. These are not general French or
multilingual punctuation-spacing rules.

Tests: `test_prose_spacing.py`.

## Formatting evidence and semantic spans

`scan_styles.yellow_highlight_witness(image, min_fraction=0.0005)` returns a
grayscale red-channel array when a PIL image contains enough saturated yellow,
or `None` for ordinary paper. Use the returned image as a second OCR witness
and compare it to the original pixels. Calibrate on the actual scan, especially
for tinted paper and color illustrations. This helper leaves the source image
intact.

`navigation.py:heading_label(heading)` accepts an ElementTree or lxml heading
and returns a whitespace-normalized plain label without explicit EPUB
`noteref` or ARIA `doc-noteref` elements. It preserves their tails, surrounding
emphasis text, ordinary digits and unclassified superscripts, and leaves the
heading unchanged. Identify note calls before using it; it cannot recognize
an unmarked citation digit. Tests: `test_navigation.py`.

`navigation.py:validate_toc(root)` accepts an ElementTree/lxml navigation root
and returns its linked-entry count. It requires a semantic TOC, one direct list,
direct nonempty link/branch labels and at most one nested list per entry.
Accessible image alternatives count as labels. It rejects paragraph wrappers
that readers may silently ignore. `release.container_check` calls it; reader
parser comparison and NCX/tree equivalence remain book-specific checks.
Regressions, including valid span branches and image labels:
`python3 -m unittest conversion.common.test_navigation conversion.common.test_release`.

| Module / API | Contract | Required review | Tests |
| --- | --- | --- | --- |
| [detect_italics.py](detect_italics.py) CLI | Rendered image + hOCR from that same image → positioned slant/gain and likely-italic evidence. | Pixel evidence is not an unattended rewrite. Calibrate for the source; check short words, roman controls and complete spans. See CLI `--help`. | Source-specific visual calibration. |
| [batch_detect_italics.py](batch_detect_italics.py) CLI | PDF + physical range/executable paths → resumable per-page JSON. | Processes the full selected range; temporary renderings/hOCR are deleted. Completed JSON is reused, so invalidate stale caches when inputs change. | Source-specific page coverage and calibration. |
| [scan_styles.py](scan_styles.py): `measure_word` | Grayscale image + pixel box → stroke survival, slant, gain and ink count. | Needs NumPy; calibrate weight/slant separately at the same scale/type size. Thresholds and accepted styles belong to the book. | `test_scan_styles.py` |
| [italic_markup.py](italic_markup.py): `mark_page_italics` | Page text, physical page number and evidence directory → marked text + coverage/alignment/application statistics. | Aligns occurrences, not a global vocabulary; repairs constrained OCR-observed fused separators. Reads four-digit page JSON filenames. Missing evidence returns unchanged text with `evidence: false`; caller must enforce expected page coverage. | Book-specific alignment/style/coverage checks. |
| Same module: `escape_emphasis_markers`, `plain_marked_text` | Escaped/marked text → controlled markup or plain text. | Escape source text before turning internal markers into semantic tags. Reject leaked private-use markers in final XHTML. | Packaged-output marker and emphasis checks. |
| Same module: `remove_verified_word_hyphens` | Marked text + source-verified whole-word repairs → text retaining emphasis markers. | Rejects repairs changing anything except hyphens; check final whole-word emphasis, not just spelling. | `test_italic_repairs.py` |

The [workflow README](../README.md#recover-scan-formatting-with-the-shared-tools)
has runnable single-page and batch examples. The [typography guide](../guides/typography.md)
requires a second audit after joining and structural rewrites: complete titles,
short styled outliers, partly styled words, missing styles and negative roman
boundaries cannot be proven correct by classifier counts.

### `inline_audit.py`

`find_emphasis_issues(root, known_phrases=())` inspects semantic `em`/`i` and
`strong`/`b` across text/tail nodes. It reports partly styled words, isolated
emphasized words, isolated emphasized numeric labels after a roman word
(such as `week` followed by bold `1:`), roman outliers in mostly emphasized blocks, dash boundaries
and one-to-three short roman words between
emphasized spans. Supply source-verified complete italic phrases to detect
incomplete occurrences. `br`, images, code and math are barriers. It does not
resolve external CSS or infer whether a title/foreign phrase deserves emphasis.
Genuine emphasis, mixed-style puns and roman conjunctions remain review
candidates; never apply the findings as blanket corrections.

`find_unlinked_note_candidates(root)` reports bare symbol calls and note-shaped
body paragraphs such as `*See …`, excluding linked markers and semantic note
containers. It cannot locate missing source regions or prove note completeness.
Inventory numeric and symbolic notes independently in the positioned source.

Run these on the packaged XHTML after every rebuild. Gate release on resolving
findings or individually source-reviewing them. A book may persist a fingerprint
of each reviewed finding including its block text and style stream; new or
changed findings must fail until reviewed. A generated report alone is not a
pass, and a global exemption for a word or reason hides genuine regressions.
Tests: `test_inline_audit.py`.

`package_audit.audit_epub(epub, known_phrases=(), reviewed_keys=())` also checks
periods touching letters across inline styles (abbreviations and domains require
individual review). It runs these
style/note checks together with punctuation, slash and degree-glyph inventories
on the actual ZIP's XHTML. It also reports exclamation marks embedded between
letters, across inline markup;
those are source-review candidates, not automatic letter replacements.
It always runs the typographic quote checker
on semantic blocks, including unclosed openers and across inline styles.
Continued quotations need individual source-reviewed fingerprints; a closing
single mark after a word can otherwise conceal a missing double closer.
Capitalized plural possessives followed by a capitalized title word inside a
single quotation are treated as apostrophes, so `‘Haddocks’ Eyes` cannot falsely
balance a missing final single mark. Ambiguous capitalized speech attributions
remain source-review candidates, rather than automatic punctuation repairs.
It returns per-block fingerprints, all findings and
an `unreviewed_count`. Fingerprints include the block's complete text and style
stream, so a changed occurrence invalidates its earlier review. The standalone
`inline_stream` excludes a semantic `a[role=doc-backlink].note-backlink` return
glyph, but audits ordinary links and other decorative text as prose. The
`package_audit.py` CLI requires `--report`, accepts `--phrases` and `--reviewed`
JSON files, and exits nonzero for unresolved findings. `--inventory` only
collects candidates; it is not a release pass. This does not replace container,
source-coverage or reader validation. The fragment audit flags a vertical
stroke in a likely first-person pronoun position and a detached abbreviation
or abbreviated number in its own paragraph. Read the nearby prose, captions
and credits before classifying a finding. Tests: `test_package_audit.py`.

Some punctuation candidates use English lexical assumptions. In French, for
example, a sequence before `s’en` can trigger the missing-possessive detector
despite an intact, valid apostrophe. The audit does not infer the passage's
language or suppress these matches automatically. Review each fingerprint in
its language and retain its source context; do not alter correct foreign prose
to satisfy an English heuristic. Supplement the audit with the appropriate
language's spelling, punctuation and quotation-continuation checks.

## Reviewed note recovery

[endnote_recovery.py](endnote_recovery.py) provides `load_reviewed_records`,
`index_records_by_page`, `replace_visible_token` and `restore_page_records`.
It applies **already reviewed** glyph decisions, supports multiple markers on
one page and preserves inline emphasis markers while replacing a visible token.

The caller supplies source positions, selected digits, punctuation decisions,
section association and semantic links. The helper does not determine what an
ambiguous glyph means or prove the ordered note sequence. Check entries,
reference occurrences, repeated references, forward/backlinks and reader output
separately. Tests: `test_conversion_quality.py`.

## Quality detectors and package-policy checks

[epub_quality.py](epub_quality.py) exposes:

| API | Detects / checks | Does not establish |
| --- | --- | --- |
| `find_typographic_quote_issues(text, report_unclosed=True)` | Curly quotation nesting and mismatched closers, with contextual apostrophe handling. | Does not flag straight ASCII prose quotes or convert them. Continued quotation reopeners, linked reference digits, literal notation and measurements need semantic handling/review. |
| `find_period_word_spacing_issues(text)` | Touching sentence-stop/word candidates. | Abbreviations, initials, domains and code can be valid; findings are not automatic replacements. |
| `find_orphan_symbol_issues(text)` | Suspicious isolated symbols. | Cannot distinguish a real degree sign or note marker from scan noise without source evidence. |
| `find_ocr_punctuation_issues(text)` | Comma followed by an English capitalized word or standalone A/I (possible misread sentence stop), punctuation obstructing a hyphenated word (such as `price-, less`), exclamations before lowercase continuations (review legitimate emphatic dialogue and titles too), punctuation-cluster candidates (including a full stop followed by a spaced comma, colon or semicolon), mixed ellipsis spacing, two or more than four dots, redundant stops beside ellipses, unpaired guillemets, whole-token `nota` and review candidates `toa`/`froma`/`isa`/`Isaw`/`Awax`, detached `s`/possible missing possessive apostrophes, closing quotes touching following words, split apostrophe–`s` forms, standalone `ol` (possible `of`), and lowercase outliers in mostly uppercase words. | Review only; comma/capital matches deliberately include valid names, direct address and introductory clauses and require contextual review, never automatic comma replacement. Four dots can mean a sentence stop plus omission. `nota`/`mens` can be Latin, `mans` can be a verb, `s` can be a variable, mixed case can be intentional, and guillemets can continue across blocks. Does not rewrite text. Case threshold: at least three uppercase letters, one or two lowercase letters, at least 75% uppercase, ASCII-letter token of length four or more. |
| `find_ocr_slash_issues(text)` | Slash-shaped initial/final letters and asymmetric lexical slash spacing. | Paths, code, ratios and verse require semantic classification; only URLs are excluded automatically. |
| `find_degree_glyphs(text)` | Every `°`/`º`, including numeric occurrences. | Does not distinguish real angles/temperatures from an ordinal or note OCR error; source-review each use. |
| `find_endnote_like_punctuation(text)` | Punctuation-shaped possible note markers. | Does not recover digits, association or sequence. |
| `visible_text(markup)` | Lightweight tag stripping and entity decoding. | Not a semantic reader export. It does not reconstruct block/`br` spacing or separate note references; use a DOM-aware visible stream for those audits. |
| `validate_epub_policies(epub, ...)` | Selected marker/placeholder rules, optional note-reference count, optional quote report and local fragment targets in the actual package. | Not full ZIP/XML/manifest/spine/cover, completeness, typography or reader validation. Use the book validator for the remaining release gates. |

Important defaults and integration limits:

- `omit_front_matter=True` is a legacy filename/label check, **not the project's
  front-matter policy**. Pass `False` when preserving substantive opening material;
  enforce the actual retention/omission inventory separately. Never remove an
  authored preface to satisfy a helper default.
- `unresolved_marker_characters="°®©"` rejects those glyphs literally. Source-
  verified legitimate uses need a book-specific contextual audit and appropriate
  configuration; do not exempt an entire glyph class to hide unreviewed markers.
- Private-use placeholders are rejected. Convert internal emphasis/formula markers
  before calling package validation.
- `expected_note_references` counts serialized `epub:type="noteref"` occurrences.
  It does not prove ordering, unique entries, repeated-reference coverage or correct
  association. Add explicit DOM and source-inventory checks.
- `audit_typographic_quotes=False` by default. A `quote_issue_report` saves findings;
  strict auditing must be explicitly enabled. The package helper uses
  `report_unclosed=False`; call the standalone detector with reviewed semantic
  text if unclosed openers must also be checked. Resolve or individually account
  for findings rather than treating creation of the report as a pass.
- Audit across inline markup without inserting spaces within contractions. Preserve
  block and `br` boundaries; account for note-reference digits separately. Source-
  verified quotation reopeners across paragraphs are not missing closing marks.
- Add an explicit inventory of remaining ASCII `'`/`"` in prose, captions, headings,
  notes and relevant alternative text. Classify primes, code, symbolic strings,
  URLs and damaged numerical tokens separately. A successful curly-quote audit
  alone cannot enforce the typographic-quote rule.

Tests: `test_conversion_quality.py`, `test_period_spacing.py`,
`test_orphan_symbols.py`, and `test_ocr_punctuation.py`.

## Extending a helper

Follow the [maintenance policy](../../AGENTS.md#correction-and-documentation-maintenance).
Document changed signatures, defaults, limits and test commands here. Put
source-review decisions and reusable procedures in the corresponding guide.
