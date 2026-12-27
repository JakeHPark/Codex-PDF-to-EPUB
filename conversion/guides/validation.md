# Packaging and release validation

## Contents

- [Mandatory whole-book second pass](#mandatory-whole-book-second-pass)
- [Release orchestration and evidence freshness](#release-orchestration-and-evidence-freshness)
- [Cover, metadata and EPUB container](#cover-metadata-and-epub-container)
- [Container, structural and reader checks](#container-structural-and-reader-checks)
- [Visual review coverage](#visual-review-coverage)
- [Keep source filenames out of EPUB metadata](#keep-source-filenames-out-of-epub-metadata)

## Mandatory whole-book second pass

Review the complete packaged spine in reading order after the initial build and
repair cycle. Include front matter, chapters, captions, quotations, notes and lists.
Log the sections examined and the checks, source decisions, repairs, exceptions
and final artifact checksum in a separate QA entry.

Review **boundaries and content together**. Read across neighboring blocks and
check section openings, cross-page sentences, note starts, list continuations,
captions and artwork-adjacent fragments. A missing note name or a caption embedded
in fluent prose can survive vocabulary and link checks. In a reading-stream
inventory, count the directly owned text of a parent list item independently
of its nested figure, list and continuation blocks.

Apply the relevant [OCR disagreement review](ocr.md#audit-disagreements-that-resemble-valid-words-or-symbols)
and [emphasis review](typography.md#second-pass-for-fragmented-emphasis).
Review styled spans and their roman neighbors. Regenerate the packaged audit and
resolve every finding. Include new source checks beyond the first repair list.

After repairs, rebuild, inspect the changed contexts and run the final gates.
Recheck affected failure classes if later changes invalidate them. Describe the
actual review method and any source limitations in QA.

## Release orchestration and evidence freshness

Follow the [release workflow](../README.md#release-orchestration) for command
order, review records and evidence freshness. The [runner API](../common/README.md#release-runner)
defines what its receipt proves. Use this guide to decide what to review.

## Cover, metadata and EPUB container

Every EPUB must include at least a minimal cover image, including academic
papers and other short works. Use a supplied cover or a usable original cover
from the source. If neither exists and the work has a clear lead image, use
that image in the cover. Preserve its aspect ratio and keep the title and author
legible at thumbnail size. Carry over any source image credit in the caption
or publication note. If the work has no clear lead image, create a simple
typographic cover with the correct title and author, plus the subtitle when
useful. Do not invent publisher branding or imply that a generated cover is
the original. An ordinary XHTML title page alone does not satisfy this
requirement. Embed the image locally, declare it in the manifest
with EPUB 3 `properties="cover-image"`, and put a responsive cover document
first in the spine. Include legacy cover metadata when needed for reader
thumbnails. Verify the packaged image, cover metadata, reading order, thumbnail
legibility and full-size rendering.

Run `conversion/common/cover_audit.py` with a Pillow-enabled Python and include
its report in the release checks. It must decode the packaged cover, reconcile
its actual encoding with the extension/media type, and confirm that EPUB 3,
legacy thumbnail metadata and the first spine page identify the same image.
Legacy `meta name="cover"` must contain the image's manifest **ID**, not its
filename or the cover document's ID. Check library-thumbnail extraction as well
as the opened cover page; either can work while the other fails. For mobile
compatibility, avoid unnecessarily large scan PNGs: a proportionately resized
RGB baseline JPEG is often suitable for the cover. Preserve the original source,
inspect the replacement at full size and thumbnail size, and give the cover
image explicit responsive sizing with an aspect-ratio-preserving fallback that
does not depend solely on viewport units. Image weight is a compatibility
candidate, not proof of the cause of an unobserved reader failure.

Identify the cover document semantically as well as declaring its image. Use an
EPUB navigation landmark and compatible legacy guide information when required
by the target reader/converter. Check that a reader does not add a second cover
because it cannot associate the declared image with the first spine document.
Preserve one real cover document; do not hide a duplicate-cover defect by
removing the required cover image or its metadata.

For a cover-only revision, start from the most recent verified EPUB. If the
delivered file is absent, reproduce it from the checkpoint and compare it with
the prior release checksum before editing. Prefer replacing the declared image
in place when its format and layout are compatible. Verify the image recovered
by the reader's library-cover extractor, inspect its thumbnail, and check the
first spine page. Compare all unrelated archive payloads and the complete fresh
reader-text export against the verified baseline. Report any other changes
needed for cover compatibility.

Verify the ZIP and package structure using the container checks below.

## Fixed-layout facsimiles with selectable text

Use this route when preserving the designed relationship between text and
graphics governs the requested edition. Keep the visual page and the native
text layer associated by physical source page. Where a continuous diagram
crosses a spread, validate the combined view and keep links into each half
resolvable. Declare the fixed-layout rendition and include a matching viewport
in every reading document. Preserve page art proportions, check label
legibility at reading size, and verify the real cover and page navigation in
the packaged archive.

Reconcile every visual page and selectable text layer against the source.
Check rendering independently of text export, since a converter can index
text and still render fixed pages incorrectly. A paragraph-based audit will
miss positioned text spans, so also verify the complete positioned reading
stream and all printed-page, landmark and internal link targets. If a whole
reader export stalls on a large illustrated package, export bounded batches
of unchanged packaged reading documents and their assets, then verify the
concatenated text in spine order. Record the method and disclose the fixed
layout and any source gaps at delivery.

## Container, structural and reader checks

### Container validation

Check ZIP integrity and require `mimetype` to be the first member, stored
uncompressed. Verify that `META-INF/container.xml` locates the OPF, manifest and
spine references resolve, XHTML and XML parse, and the metadata declares the
language and cover. Reconcile navigation destinations with actual sections.

Check navigation semantics as well as descendant link targets. In an EPUB 3 TOC,
each `li` needs a direct `a` (or a direct `span` for an unlinked branch), followed
by its optional nested `ol`. Wrapping the link in a `p` can display correctly in
the visible contents while readers parse blank labels and destinations. Verify
all labels, destinations, hierarchy and order through an independent reader TOC
parser. For readers needing legacy navigation, generate an NCX from the same
verified tree, declare its media type and spine association, and compare both
trees entry for entry. A resolving XHTML link alone cannot pass this check.

When adding EPUB 3 navigation to an older EPUB, derive it from verified
reading order and labels, using the existing NCX and visible contents as
evidence. If document paths change, update the manifest, both navigation
trees, landmarks or legacy guide, and every affected internal link. Compare
the ordered labels, hierarchy, and target fragments before and after the
migration. Check all retained documents, including legacy XHTML stored
under a `.html` extension.

When repairing a corrupt EPUB, preserve a copy before changing the archive.
A truncated compressed entry may still yield its complete original contents:
accept such recovery only when the uncompressed length and original CRC both
match and the recovered document parses correctly. Repackage with valid ZIP
records, verify every member, and compare all recovered payloads byte for byte.
Do not ignore overlap/truncation warnings or silently discard an unreadable
entry. If exact recovery fails, rebuild a damaged navigation document from
verified surviving navigation/spine data and document that reconstruction.

### Structural and textual assertions

For reviewed corrections, assert the **complete expected context**, the absence
of its defective form, and the expected number of applications. An unused
correction can indicate a wrong page guard or a fix already applied at another
stage. Test the responsible stage and the packaged XHTML and reader export.
For structural repairs, assert the containing item, paragraph or note and its
neighbors. A word search cannot detect a misplaced but intact fragment.

Also flag narrative paragraphs ending without terminal punctuation, whether the
following paragraph begins in lowercase or with a capital. A plausible complete
sentence can already lack its full stop in the source. Review the rendered
source and the complete paragraph before making a narrow editorial repair;
headings, verse, signatures and display labels can legitimately be unpunctuated.
Separately check whether a lowercase next opening indicates a broken continuation.

### Reader-level round trip

Use Calibre’s `ebook-convert` to export the finished EPUB to plain text. Search that export for:

- corrected phrases;
- duplicated headings;
- missing chapter openings;
- stray note markers;
- gibberish signatures;
- unexpected hyphenation;
- text that exists in XHTML but disappears in a reader conversion.

The packaged EPUB—not the build directory—is the artifact that must pass.

## Visual review coverage

At minimum, inspect:

- cover and title-page typography, including tracked or letter-spaced text;
- table of contents, including visible entry labels, destinations and removal of print folios;
- first paragraph of every chapter and part;
- pages surrounding every source boundary;
- all footnote sections;
- block quotation paragraph structure and section breaks;
- repaired cross-line joins and their surrounding sentences;
- figure-list captions and every image-crop edge;
- bibliography and index samples;
- any page whose extraction required a special repair.

When locating reader pages by text, distinguish the actual section from its
contents entry and repeated heading in the notes. Check that mapped ranges
are nonempty and ordered. Image-only equations and illustrations may leave no
searchable text in a reader PDF; include their pages through verified neighboring
blocks or a complete bounded section, rather than relying on formula-text
searches. Reconcile the selected visual pages with the object inventory before
recording the review as complete.

## Keep source filenames out of EPUB metadata

Do not embed source-PDF filenames, local paths, download-site labels or temporary
working filenames in the package metadata, including `dc:source`, descriptions
and identifiers. Keep file provenance and conversion evidence in the external
book-specific build records. When bibliographic source metadata is useful, use
a proper edition citation or authoritative publication URL. Inspect all packaged
metadata fields before release; removing visible source credits alone is not
sufficient.

Verify cover and illustration formats from their decoded content, not merely
filenames. A downloaded `.jpg` can contain WebP bytes. Convert unsupported
formats to a genuinely supported encoding, preferably losslessly, and keep the
manifest media type and extension consistent. Compare decoded pixels when an
encoding change is necessary; byte equality alone can certify a mislabeled file.
