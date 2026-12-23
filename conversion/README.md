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

Once you can name a likely source, a representative region and a reversible step,
write and run it. Record a provisional edition choice in `STATUS.md`. Save raw
extraction, partial text or executable scaffolding immediately. Draft output can be
incomplete or fail. Use its output or error to choose the next small increment.
On revisions, start by running the existing recipe or its affected step.

If rereading produces another checklist, do the first executable item and save
its result. Return to a guide when the source or a run raises a specific question.
Build a full draft as soon as possible, then verify details in the packaged book
and its reader output. Follow the [delivery policy](../AGENTS.md#required-order-of-work).

### Why small runs help

**Computational irreducibility.** Some defects and constraints appear only when
the actual input runs through the toolchain. Planning for zero errors before the
first run can therefore stall indefinitely. Add one component to a working sample
at a time to narrow failures to the new component or its interface. Test early
assumptions before downstream steps depend on them, like pressure-testing pipes
before closing the wall. Save intermediate products for their own value.
Positioned extraction locates missing text, reconstructed blocks support
proofreading, and a draft EPUB can expose a reader dropping a caption boundary.
Each can reveal constraints or opportunities that the initial plan missed.

## Source-specific starting points

Use the [source classification table](../AGENTS.md#choose-the-source-workflow).
Choose the route for the **region** you are recovering. One PDF can contain
native characters, outlined headings, scanned plates and vector diagrams.
Identify each region before applying its extraction method. For useful shared
implementations, see the [helper catalog](common/README.md#extraction-geometry-and-reading-order).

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

Keep the inputs and outputs of each stage inspectable. Preserve the raw source
coordinates and the mapping from each recovered block or asset to its source.
Briefly record the edition, retained section/object inventories, correction
locations, review decisions, exceptions, commands and release checksum in the
book's QA record. Reuse any suitable existing schema.

Run the shared packaged audit against the assembled EPUB:

```sh
python3 conversion/common/package_audit.py "output/epub/Title - Author.epub" \
  --report tmp/pdfs/book/package-audit.json \
  --phrases tmp/pdfs/book/reviewed-italic-phrases.json \
  --reviewed tmp/pdfs/book/reviewed-release-audits.json
```

Use `--inventory` for candidate collection only. The [audit API](common/README.md#inline_auditpy)
defines phrase and review records and how they bind individual findings. Resolve
new or changed findings before release.

When a stage changes, follow its dependencies. A crop can change caption
ownership, a paragraph transfer can invalidate emphasis, and a citation repair
can change note links. Regenerate affected evidence and check the final package.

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

Use the [shared test command](common/README.md#dependencies-and-tests) when
changing a helper or verifying its documented usage. Run book-specific
validators to establish evidence for the book itself.

Each recipe must also run its own builder and validator, followed by a reader
export and complete-block/format checks. The generic reader step is:

```sh
ebook-convert "output/epub/Title - Author.epub" tmp/pdfs/source-book/reader.txt
```

Use that book's real paths and recipe order. Inspect reader-generated visual
output for repaired and representative layouts as required by AGENTS.md.
A text export cannot validate photographs, outlined equations or crop edges.

## Adding reusable methods

Follow the [maintenance policy](../AGENTS.md#correction-and-documentation-maintenance)
when a repair reveals a reusable method. The [helper catalog](common/README.md#extending-a-helper)
defines what to document when adding or changing a shared API.
