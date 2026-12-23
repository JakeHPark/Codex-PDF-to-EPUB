# Conversion workflow and reusable tooling

Start with [AGENTS.md](../AGENTS.md): it defines source selection, mandatory
release gates and where to find detailed operating rules. This directory holds
book-independent methods; each book's reproducible recipe and evidence live
under `tmp/pdfs/<book>/`. The release runner orchestrates common checks and
book-specific validators; it does not replace extraction, source reconciliation
or actual proofreading.

## Documentation map

| Document | Purpose |
| --- | --- |
| [AGENTS.md](../AGENTS.md) | Operating contract, source/feature routing, release gates, output naming and maintenance policy. |
| This README | Pipeline ordering, source-specific execution and evidence handoffs. |
| [common/README.md](common/README.md) | Actual shared APIs, defaults, limitations, dependencies and test commands. |
| [recipes/README.md](recipes/README.md) | Runnable example with original source material and book-specific checks. |
| [guides/sources.md](guides/sources.md) | Authority, comparative editions, HTML/EPUB recovery, outlined text and academic papers. |
| [guides/ocr.md](guides/ocr.md) | Scan recovery, damaged text layers, conservative corrections and scholarly diacritics. |
| [guides/structure.md](guides/structure.md) | Boundaries, paragraphs, headings, dialogue, notes, indexes and references. |
| [guides/lists.md](guides/lists.md) | List identification, markers, nesting, continuations and image/column interruptions. |
| [guides/typography.md](guides/typography.md) | Font/pixel evidence, complete emphasis spans, quotations and punctuation. |
| [guides/illustrations.md](guides/illustrations.md) | Figures, tables, columns, sidebars, panels, masks, captions, spreads and crop QA. |
| [guides/mathematics.md](guides/mathematics.md) | Native mathematics, source outlines, failure inventory and visual release checks. |
| [guides/validation.md](guides/validation.md) | Cover, metadata, container, content, reader and visual verification. |

## Tool access on NixOS

Check `/etc/os-release` for `ID=nixos`. Test the command or Python import needed
for the next step in the current shell, for example `command -v pdftotext` or
`python3 -c 'import PIL, lxml'`. A GUI or packaged agent may start with a
different environment from an interactive terminal.

If a tool is missing, use the project's Nix development shell when one is
available. Run the command through it with `nix develop --command …`. Otherwise,
use a temporary `nix shell … --command …` for the required packages. For Python
modules, use one interpreter built with the required packages via
`python3.withPackages`, and run the import check with that same interpreter.
Keep the working command with the recipe or its QA record so later stages can
reuse the environment. See the [recommended tools](../README.md#recommended-tools)
and the [shared helper dependencies](common/README.md#dependencies-and-tests).

## Prototype early

Stop the initial reading as soon as you can name the source you will sample,
the page or section, and the first reversible command or edit. Record that
next action in `STATUS.md` and execute it. If the edition is uncertain, record
the assumption and sample a likely source while the choice remains provisional.

Consult a guide when a current step raises a specific question that could
change what you do next. If a reread produces another checklist, take the
first executable item and save its result or error before expanding the plan.
Leave questions about later stages in `STATUS.md` until the workflow reaches
them. For example, a two-column page can be extracted and the raw output saved
before you decide how to order captions or link notes.

After identifying the source and starting `STATUS.md`, save the first useful
piece of work in `tmp/pdfs/<book>/`. A page of raw extraction, a rough text
dump, a partial script, or the first few XHTML blocks is enough. Use whatever
format gets that increment on disk quickly. Temporary syntax errors and rough
structure are expected in drafts.

Run the smallest useful conversion as soon as you have a representative page
or section. Package a draft EPUB in the working directory when possible and
try opening it or exporting it through the intended reader. A failing run is
useful evidence. Save the output or error, make the next small edit, and run
again. Extend the path in small saved batches until it covers the full source.
On a revision, start by running the existing recipe or the part you need to
change.

Do only the checks needed to choose and run the next step during prototyping.
Use the first full draft EPUB to verify detailed text, typography, layout,
navigation and links against the source. Fix findings in the recipe, rebuild,
and run the final checks on the actual deliverable before handing it over.
Keep the draft on disk as a resumable checkpoint. Continue working after the
draft first opens. Share an interim EPUB only when the user asks to see one.

### Why small runs help

**Computational irreducibility.** Some conversion behavior can only be
determined by running the toolchain on the actual input. Trying to avoid every
mistake before the first run can lead to endless analysis because rereading and
planning cannot supply that missing evidence. As soon as a small, reversible
run can answer the question, run it and save its output or error. Then use what
happened to decide what to change or investigate next.

- **Narrow the cause of a failure.** If the first build includes extraction,
  reading order, note links, figures and packaging all at once, a missing
  paragraph might come from any stage or from the way two stages pass data.
  Once a representative page exports correctly, add one feature and rerun the
  same sample. If adding captions makes text disappear, start with the caption
  changes and how they interact with the working reading order.
- **Discover constraints by running the conversion.** Some behavior only
  becomes visible in the actual toolchain. A caption and the following
  paragraph can look separate in XHTML but run together in the Calibre text
  export. A small build exposes that boundary problem while the example is
  easy to inspect.
- **Test assumptions before later work depends on them.** If the first
  reading-order pass mixes two columns, later paragraph joins, emphasis spans,
  and note links can all attach to the wrong text. Check a representative
  two-column page before applying those later stages to every chapter. This
  is the same reason to pressure-test pipework before closing the wall.
- **Keep intermediate products that can be inspected and reused.** Positioned
  extraction is useful for finding where a line came from. Reconstructed text
  can be proofread on its own. A draft EPUB shows what a reader actually gets.
  Seeing those artifacts can reveal that a proposed cleanup is unnecessary,
  that a small-looking defect affects the whole book, or that the source
  supports an option you hadn't considered.

## Source-specific starting points

**Reliable digital PDF.** Inspect positioned spans and actual visible fonts.
Use embedded character/glyph evidence before OCR; `digital_pdf.py` can expose
special glyph semantics missed by size/baseline heuristics. Recover reading
order, notes and objects from geometry. Compare text and emphasis independently,
then inspect visible controls. Do not apply OCR spelling replacements to clean
text just because a shared normalizer exists.

**Scanned PDF.** Treat the hidden text layer as an imperfect transcription.
Inventory all pages and compare sparse or suspicious regions with rendered
images and independent OCR. Preserve word/line coordinates; recover missing
regions without replacing reliable text wholesale. Recover weight and slant
independently using calibrated pixel evidence where font metadata is absent.
Deskew text regions when necessary, preserving original illustration pixels.

**HTML or existing EPUB.** Verify complete coverage and edition first. Recover
semantic blocks, authored content and local assets while removing site or
converter material as appropriate. Inspect malformed loose text, auxiliary
spine items, inherited physical-page CSS and meaningful versus print-only
`br` elements. Avoid OCR spelling cleanup on clean structured text.

**Authority plus secondary transcription.** Inventory both and align passages
rather than relying on page numbers. Use the transcription to help recover
structure or obscured text only where the governing source supports it. Record
source-backed differences and unresolved readings. Check authority coverage
separately so a shared omission cannot pass.

These paths can coexist within one book. Selectable prose may sit beside an
outlined heading, a scanned plate, mathematical glyphs and a vector table.

## Checkpoint and resume

Create `tmp/pdfs/<book>/STATUS.md` when work starts. Keep it short enough to
resume from directly. Record the governing source paths or URLs, edition, and
source revision or checksum when needed to identify the inputs. Update it with
the current stage, completed page ranges or sections, paths to the latest
usable artifacts and review decisions, unresolved findings, and the next
concrete action. Include the command and working directory when a command is
needed to resume.

Write intermediate artifacts to the work directory before recording completion.
Keep raw or positioned extraction, reconstructed or corrected text, and
reader-exported text identifiable as separate stages. Reuse the saved files
the recipe already produces. Store source-backed corrections and decisions
in the recipe or its data files as they are made, and link to them from the
status file. For long extraction, OCR, or review runs, use independently
resumable batches and save each batch’s usable results before moving on. Keep
partial writes separate from completed outputs so an interrupted write cannot
look like a finished batch.

On resume, read `STATUS.md`, confirm the inputs and referenced artifacts, and
continue from the first incomplete or stale batch, reusing verified results.
For an older recipe without a status file, reconstruct it from the existing
artifacts and logs. Keep this mutable handoff separate from the QA evidence
bound to the final release.

At the end of each source-verified repair batch, check whether its cause,
diagnostic, or validation method applies to other books. Update the existing
topical rule while the evidence is at hand and link to it from the local
checkpoint. Follow the [maintenance policy](../AGENTS.md#correction-and-documentation-maintenance)
to validate, commit, and push the reusable change promptly, even if another
release gate for the book is still pending.

## Pipeline and evidence handoffs

| Stage | Input → output | Required invariant |
| --- | --- | --- |
| Inspect | Original files → source/edition inventory and layout map | Physical page mapping verified; substantive content and deliberate omissions identified. |
| Recover | Source regions → positioned text, font/pixel evidence and original assets | Keep immutable source coordinates and provenance; do not infer completeness solely from selectable text. |
| Reconstruct | Independent streams → ordered complete blocks, lists, notes and object placements | One accounted role for each retained source fragment; headings and stream boundaries verified. |
| Correct and style | Complete blocks + reviewed decisions → corrected text and semantic spans | Narrow reproducible changes; OCR-only normalizer used only on OCR-derived prose; real compounds and mixed emphasis preserved. |
| Assemble | Blocks/assets → XHTML, navigation, note links, metadata and cover | No duplicate headings, remote assets, unresolved markers or stale derived captions/alternative text. |
| Package a draft | XHTML and assets → draft EPUB and reader preview | The draft gives you an end-to-end result to inspect. Record build errors or incomplete coverage as work in progress. |
| Verify details and repair | Draft EPUB and reader preview → reviewed text/style/ownership findings | Compare with the source, reapply verified spans after transfers, and resolve suspicious outliers. |
| Rebuild and validate | Final EPUB → container/content/link reports and reader export | Checks consume the actual output path, not just working XHTML; all applicable AGENTS release gates pass. |
| Second pass and delivery | Complete packaged reading stream + reader preview + source → separate second-pass QA and final checksum | Mandatory fresh whole-book review after initial conversion/repairs; resolve findings, inspect special repairs, rerun final gates and report material limitations/editorial corrections. |

Keep a machine-readable or human-readable book QA record under its work directory.
Include the source edition, retained section/object inventories, correction
locations, check commands/results, reviewed exceptions, visual evidence, output
path and checksum. Existing books use different filenames and schemas; reuse a
suitable one rather than imposing an incompatible new format.

Run the shared packaged-text/style audit after assembly. For example:

```sh
python3 conversion/common/package_audit.py "output/epub/Title - Author.epub" \
  --report tmp/pdfs/book/package-audit.json \
  --phrases tmp/pdfs/book/reviewed-italic-phrases.json \
  --reviewed tmp/pdfs/book/reviewed-release-audits.json
```

For an initial inventory, omit the optional phrase/review files or add
`--inventory`; resolve defects and record source-supported exceptions before
running the release gate without that flag. Review records are JSON objects
with a `key` from the finding and a source location/reason. Phrase files contain
source-verified strings or objects with a `text` field. New or changed findings
must stop release. This audit supplements the independent source, container,
link, reader and visual checks; it does not replace them.

On rebuild, follow dependencies. A crop change can change text ownership; a
paragraph transfer can invalidate formatting; caption repairs can invalidate
alternative text; punctuation changes can invalidate note matching and reader
regressions. Regenerate affected evidence before final package/reader checks.
Never carry forward a successful report tied to an earlier output checksum.

## Release orchestration

For new books and substantive rebuilds, copy
[the configuration template](common/release.example.json) into the book's work
directory as `release.json`. Paths resolve from that file's directory; adapt all
example filenames and commands. List the authoritative sources and the recipe,
corrections and validation inputs that must remain unchanged during release.
Keep existing book-specific validators and add a small adapter for the runner's
[check report contract](common/README.md#release-runner).

For a narrow correction to an already verified book, compare the rebuilt
package with the previous release. Recheck changed content, its dependent
links and navigation, and its reader rendering. Reuse source and visual
review evidence for byte-identical parts and assets. Run package validation
and a fresh reader export on the revised EPUB before delivery.

1. Build the EPUB and complete the initial repairs.
2. Export the packaged EPUB with Calibre and perform the mandatory complete
   second pass. Inspect a reader-generated visual result against the source.
3. Store separate second-pass and visual-review records with the final EPUB hash,
   actual review scope/decisions and hashes of the evidence examined. Pending or
   unresolved reviews cannot pass. A command cannot substitute for these reviews.
4. Run the release runner. It checks the container and shared audit, regenerates
   Calibre text, invokes every configured validator and verifies the review records.
   If the fresh text differs from the reviewed export, review it again; do not
   merely update its hash. Resolve every failure, rebuilding when needed.
5. Verify the resulting receipt immediately before delivering the identical EPUB:

```sh
python3 conversion/common/release.py run tmp/pdfs/book/release.json
python3 conversion/common/release.py verify tmp/pdfs/book/release/release-report.json
```

All applicable gates in AGENTS.md must be represented. Only genuinely absent
body objects/layout can be marked not applicable, with a reason and reviewed
evidence; the cover and navigation still require checks. Failed runs replace
the old pass report. Receipts bind the EPUB, configuration, declared inputs,
review records, evidence, reader text, audit, command reports and logs by hash.
Changing any bound file invalidates the receipt. Use trusted configurations:
their command arrays execute programs on the local machine.

The runner verifies that checks ran and their evidence is current. It cannot
judge whether an adapter really reconciles the source or whether a recorded
visual review was thorough. Review those contracts and report limitations
honestly; never wrap an inventory-only report in a success receipt.

## Recover scan formatting with the shared tools

Use trustworthy evidence in this order: embedded source fonts/glyphs, verified
style-bearing OCR XML/hOCR, positioned scan pixels, then contextual overrides.
OCR metadata may identify slant reliably while getting weight wrong.

For one page, render and OCR the **same** image so boxes and pixels align:

```sh
mkdir -p tmp/pdfs/source-book/evidence
pdftoppm -f 12 -l 12 -r 150 -png -singlefile \
  "Source Book.pdf" tmp/pdfs/source-book/evidence/page-12
TESSDATA_PREFIX=conversion/common/tessdata tesseract \
  tmp/pdfs/source-book/evidence/page-12.png stdout -l eng --psm 3 \
  -c tessedit_create_hocr=1 -c hocr_font_info=1 \
  > tmp/pdfs/source-book/evidence/page-12.hocr
python3 conversion/common/detect_italics.py \
  tmp/pdfs/source-book/evidence/page-12.png \
  tmp/pdfs/source-book/evidence/page-12.hocr \
  --output tmp/pdfs/source-book/evidence/page-12-italics.json
```

The page number is an example. Use the correct source-page mapping and an
available compatible Python/Poppler/Tesseract installation; executable paths
vary by host. See [the helper catalog](common/README.md) for dependencies.

For a whole content range, resumable evidence can be produced with:

```sh
python3 conversion/common/batch_detect_italics.py \
  "Source Book.pdf" tmp/pdfs/source-book/italics \
  --first-page 10 --last-page 200 --dpi 200 --workers 4 \
  --pdftoppm /path/to/pdftoppm --tesseract /path/to/tesseract \
  --tessdata conversion/common/tessdata
```

Replace example ranges and executable paths. The runner caches per-page JSON
and removes temporary images/hOCR. Keep separately rendered review evidence as
needed. Invalidate caches when the source, page mapping or classifier changes;
resumability alone does not prove fresh evidence.

Call `mark_page_italics()` after page-local cleanup and before page concatenation.
Review coverage, weighted alignment and unmatched candidates, including rare
short words and roman controls. Its return contains private-use style markers:
escape prose, convert controlled markers to semantic markup, and reject any
markers left in the package. Final block/title boundaries still need review.
No classifier threshold is a universal justification to italicize a word.

## Verification commands and scope

Run shared tests when changing a helper or verifying its documented usage:

```sh
python3 -m unittest discover -s conversion/common -p 'test_*.py'
```

Run from the repository root with the dependencies in the helper catalog. This
checks shared code; **it does not validate any book**.

Each recipe must also run its own builder and validator, followed by a reader
export and complete-block/format checks. The generic reader step is:

```sh
ebook-convert "output/epub/Title - Author.epub" tmp/pdfs/source-book/reader.txt
```

Use that book's real paths and recipe order. Inspect reader-generated visual
output for repaired and representative layouts as required by AGENTS.md.
A text export cannot validate photographs, outlined equations or crop edges.

## Adding reusable methods

Promote only source-independent algorithms with a clear input/output contract,
conservative behavior and focused positive/negative tests. Document the actual
API and its limits in `common/README.md`. Put the general decision method in the
appropriate guide. Keep source-specific thresholds, names, crops, exact repairs,
fixtures and build/QA products in `tmp/pdfs/<book>/`.
