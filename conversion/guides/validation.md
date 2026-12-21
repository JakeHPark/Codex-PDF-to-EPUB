# Packaging and release validation

## Mandatory whole-book second pass

After the initial complete conversion and correction cycle, perform a fresh
proofreading pass over the entire packaged reading stream before delivery.
Include front matter, every chapter, lists, captions, quotations and notes.
This is separate from the first extraction audit and must not depend on a user
finding an error. Record its scope, actual checks, reviewed findings, repairs,
exceptions and final artifact checksum in a distinct QA entry.

For OCR, review suspicious words and glyphs in context as well as punctuation;
a valid-looking word or high OCR confidence does not prove the reading. Use
lexical comparisons as candidate generators, preserving names, dialect, archaic
spellings and foreign-language passages unless source evidence supports repair.
Compare the packaged prose with positioned source and independent OCR around
matching words on both sides of a disagreement. Include replacements where
both readings are dictionary words, as well as missing short tokens, numbers,
and signs. Ignore disagreements between different columns after checking their
ownership. Resolve the remaining candidates from the rendered source, since
two OCR passes can make the same mistake.
Recheck cross-page sentences and prose/inset/list boundaries. Examine complete
emphasis expressions and their roman neighbors: correct italic variables can
still coexist with falsely italicized prose. Refresh the packaged shared audit,
resolve every finding, and source-check new candidates beyond the original
repairs. An unchanged list of first-pass findings is not a second pass.

Review the packaged spine in reading order and keep a section-by-section log.
Read across adjoining blocks and across captions, lists, and note boundaries.
This is where a missing note name, an intact caption inside a fluent sentence,
or a numbered display fused across columns can survive vocabulary and link
checks. Check the corresponding source region and the complete surrounding
instruction.

For reading-stream inventories, account for the directly owned text of a list item
before its nested figure, list, or continuation paragraph. Omitting the whole
parent makes an intact instruction look missing and leaves its text outside
the audit. Count nested blocks separately to avoid duplicated prose.

In illustrated books, also compare short prose fragments and
apparent headings near artwork with the source. A staff glyph can be prose,
and a styled heading can be mistaken for an illustration.

After second-pass corrections, rebuild and run the final package/reader gates;
inspect all special repairs in that output. Recheck affected classes throughout
the book when later changes invalidate them. Do not claim a literal word-by-word
manual proofread if the performed pass combined automated detection with focused
source review; state the actual scope and remaining source limitations.

Detailed operating rules supporting [AGENTS.md](../../AGENTS.md). Read the
sections selected by its source and feature routing tables before implementing
that part of a conversion. These are instructions, not a list of checks that
can be satisfied by merely generating a report.

## Contents

- [Release orchestration and evidence freshness](#release-orchestration-and-evidence-freshness)
- [Cover, metadata and EPUB container](#cover-metadata-and-epub-container)
- [Container, structural and reader checks](#container-structural-and-reader-checks)
- [Visual review coverage](#visual-review-coverage)
- [Keep source filenames out of EPUB metadata](#keep-source-filenames-out-of-epub-metadata)

## Release orchestration and evidence freshness

Use [the release workflow](../README.md#release-orchestration) to enforce common
checks and the book's own validators. The runner requires separate second-pass
and visual-review records; it does not perform those reviews or make a generic
container check stand in for source fidelity. Record scope, source decisions,
remaining limitations and hashes of the actual evidence examined. Pending
checks and unresolved findings must fail.

The final receipt binds the EPUB and evidence, including the reader export.
Verify it immediately before delivery. After repairs, regenerate affected
evidence, inspect the rebuilt result and rerun release; changing a checksum in
an old review is not a new review. See the [API and schema](../common/README.md#release-runner)
for adapter requirements and the deliberately limited meaning of a runner pass.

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

An EPUB is a ZIP container with strict requirements:

- `mimetype` must be the first member;
- `mimetype` must be stored without compression;
- `META-INF/container.xml` must point to the package document;
- every manifest and spine reference must resolve;
- XHTML and XML must be well formed;
- navigation entries must match real sections;
- metadata, language, cover, and reading order must be present.

## Container, structural and reader checks

### Container validation

Verify ZIP integrity, member order, compression rules, manifest references, spine references, XML parsing, and navigation targets.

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

Add regression assertions for every confirmed error.

Require each configured reviewed correction to match its intended occurrence
and apply the expected number of times. Fail a build for an unused or overbroad
correction, including one excluded by an incorrect page or region guard. If
structural joining or a shared normalizer already resolves it, document that
stage and test the resulting text instead of keeping a dormant replacement.
Check both the corrected context and the absence of the defective context in
the packaged EPUB and reader export; a correction recorded in a recipe is not
proof that it ran. Examples:

```python
assert "predictable or mechanical" in text
assert "predictable or</p>\n<p>mechanical" not in text
assert "<p>7. Progress Without Subtraction</p>" not in text
assert "Apparently everywhere" in text
```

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
