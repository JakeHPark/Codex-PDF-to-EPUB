# Illustrations, tables, columns, sidebars and panels

Detailed operating rules supporting [AGENTS.md](../../AGENTS.md). Read the
sections selected by its source and feature routing tables before implementing
that part of a conversion. These are instructions, not a list of checks that
can be satisfied by merely generating a report.

## Contents

- [Decorative ornaments and drop caps](#decorative-ornaments-and-drop-caps)
- [Mixed text, tables, graphs, and diagrams](#mixed-text-tables-graphs-and-diagrams)
- [Floating instructional panels and nested exercise lists](#floating-instructional-panels-and-nested-exercise-lists)
- [Sidebar notes are independent text streams](#sidebar-notes-are-independent-text-streams)
- [Illustrated exercise lists and numbered subsection titles](#illustrated-exercise-lists-and-numbered-subsection-titles)
- [Image-led books and designed quotation pages](#image-led-books-and-designed-quotation-pages)
- [Continuous artwork across facing pages](#continuous-artwork-across-facing-pages)
- [Figure labels, captions, and obsolete print directions](#figure-labels-captions-and-obsolete-print-directions)
- [Excess margins around extracted illustrations](#excess-margins-around-extracted-illustrations)
- [Typography and line recovery across layout changes](#typography-and-line-recovery-across-layout-changes)
- [Recover complete emphasis blocks, lists, and diagram labels](#recover-complete-emphasis-blocks-lists-and-diagram-labels)
- [Shaded panels, intrusive rules, and interrupted lists](#shaded-panels-intrusive-rules-and-interrupted-lists)
- [Caption ownership beside prose](#caption-ownership-beside-prose)
- [Panel and caption ownership](#panel-and-caption-ownership)

## Decorative ornaments and drop caps

By default, remove purely decorative book ornaments: ornamental borders,
headpieces, tailpieces, flourishes, repeated divider pictures and similar
images that carry no textual or illustrative meaning. Omit their empty wrappers,
forced page breaks, captions describing only the ornament and unused assets.
Preserve meaningful illustrations, diagrams, authored visual arrangements and
the required minimal cover; do not classify artwork as decorative merely because
it is elaborate. Record the ornament inventory and omissions in the recipe.

Convert drop caps and other ornamental chapter initials into ordinary inline
text. Recover each initial from reliable image alt text, adjacent source text
or reviewed pixels **before** removing its image; join it to the remaining word
without inserting a space, while retaining a real word boundary when the
initial is a standalone word. Remove the decorative float/size styling as well.
Audit every section opening against the source: some initials are supplied only
by the image, some are duplicated by accessible text, and some precede an opening
quotation mark. Preserve the complete word, its surrounding punctuation and any
genuine emphasis, without duplicating the first letter. Test the first sentence
of every affected section and verify that no ornamental image or empty frame
remains in the package or reader output.

## Mixed text, tables, graphs, and diagrams

Inventory every numbered figure and table, every embedded image, and every
continued panel before assembly. Image extraction alone misses tables drawn
with text and ruling lines, vector diagrams, and labels placed over images.
Record each object's source page, bounding rectangle, caption, and reading-order
position. Account for rotated landscape pages and multipage continuations.

For music instruction, inventory score excerpts and exercise patterns separately
from ordinary diagrams. Preserve complete notation at source resolution,
including tempo words above the staff, fingering, dynamics, accidentals, ledger
lines and explanatory keys. Recover surrounding instructions, captions and work
credits as selectable text. A short tempo word is part of the score, not an
extra caption line; a composer credit can be split into several OCR containers
on the same baseline. Check numbering against the visible pages: OCR can miss
an entire score and its caption while recognizing neighboring examples cleanly.
Review inline time signatures, metronome note values and pitch accidentals
separately from prose and mathematical equations.
Keep accidentals in the comparison tokens. A word-only comparison can make
different pitches look identical or report a missing accidental where the
EPUB has the correct glyph. If a bare pitch name appears as a heading, check
whether it came from a redundant margin tab beside a complete instruction.
Search prose for metronome values with a missing or OCR-substituted note glyph
before the equals sign, especially after tempo directions. Verify the actual
note value and any dot in the source. Keep the mark as inline notation when
the reader can display the verified glyph.
Check short tempo tables in paginated output. If the full table fits on one
reader page, keep its rows together so a single tempo does not get stranded
on the next page.

Use a padded view of the full source render to audit score crops. A detector
working from the staff or from a render with text removed can omit the very
highest note, an instrument name at the left, or a direction below the last
staff. Flag ink crossing each of the four proposed crop edges and compare the
surrounding space with the source, including labels entirely outside the crop.
Also flag adjacent prose visible inside a score crop. If a work credit shares
a baseline with notation, remove only the credit's verified region from the
image and keep the credit as selectable text. When proposed crops overlap,
verify the complete system count and reading order before separating or
combining them. Check the packaged images after rebuilding.

Check the displayed polarity of extracted stencil/image-mask artwork against
the rendered PDF. A correctly decoded one-bit payload can still show white
notation on black because its standalone export has lost the PDF's paint-mask
semantics. Recover the verified polarity on a white background, retain the
native pixel dimensions, and compare the complete staff, lyrics and dynamics.
Also inventory native text beside a bitmap: external anatomical labels and
their leader lines can belong to the same illustration even when they lie
outside the bitmap rectangle. Capture that complete compound object at the
bitmap's effective resolution, excluding its separately recovered caption.

For parallel photo or score panels, infer common rows with a small,
source-calibrated positional tolerance before ordering left to right. Tiny
differences in their top coordinates can otherwise reverse two panels in the
same row. Verify the complete order against printed panel letters and captions;
do not substitute PDF image-resource order for visible reading order.

Verify each score's owning exercise from its lyrics, pattern labels and actual
instructions. Like photographs, a score can float before its own heading or
after the following exercise has begun in another column. Move it to a complete
block boundary within the verified exercise; separate nearby patterns when
their labels associate them with different instruction parts. A correct crop
and page order do not establish correct exercise ownership.

Distinguish PDF page rotation, image-placement transforms and native bitmap
orientation. An extracted bitmap may already be upright even when its PDF page
is rotated; applying the page rotation again turns it sideways. Check the actual
pixels, captions and overlaid labels before rotating. Keep folios and running
heads outside the artwork's ownership as well as outside the prose: an otherwise
complete crop can accidentally include a detached page number on a rotated leaf.

Check the visible PDF crop box and clipping paths before treating extracted
coordinates or raw bitmap bounds as the printed object. A photograph can be
placed at full height but visibly clipped into a shorter panel; neighboring-page
running heads and hidden production slugs can also survive in the text stream.
Map coordinates between the media box, crop box and rendered image explicitly.
PDF object bounds and positioned text can use different origins even when both
tools report identical page dimensions. Translate the object coordinates
relative to the effective page box, accounting for the vertical origin, and
check the top and bottom labels of a mixed diagram before batch cropping.
Inventory repeated page frames as layout furniture. A frame can appear as
four separate rules or one rectangle path whose bounds enclose the entire
body. Confirm the frame signature on the source before excluding it.
Recover the visible panel with its overlaid labels, compare all crop edges, and
account separately for hidden/off-page text. Do not discard a whole font merely
because production slugs use it: the same face can carry real diagram labels.

Use semantic HTML tables where row/column associations and merged headers can
be reconstructed and checked against the source. For complex statistical tables
or diagrams, a verified high-resolution crop is preferable to guessing cells or
flattening columns into prose. Preserve the entire object, including units,
legends, significance keys, and table notes. Keep a readable caption adjacent
to each responsive inline image; do not hotlink assets. Retain enough resolution
to enlarge dense panels. Document when tables remain images rather than
searchable, accessible HTML tables.

If an image with essential small text is readable only when enlarged, preserve
the highest-resolution matching source rendition and offer a link to the local
full-size asset. For web images, verify that a larger candidate is the same
panel before using it. Check the inline image, its local enlargement link, and
the enlarged labels in the reader. Remove website zoom-control text while
retaining the authored caption and credits.

When a verified semantic table is too wide for comfortable reflow, labelled row
records can preserve its selectable content. Keep each row key and every
column/value association explicit; reconcile all cells, including blank or
no-data states. Retain original column footnotes once rather than duplicating
their calls in every repeated convenience label. Keep a multiline row heading
intact and each outcome label with its first value, using both modern and legacy
break controls. Do not keep an entire long record unbreakable merely to avoid
an orphaned label. Inspect the actual paginated result after applying these rules.

For a small illustration embedded in a sentence, verify the horizontal gap and
the surrounding words as well as vertical overlap. Its rectangle can touch the
preceding line while its actual insertion point lies between quotation marks on
the next line. Reject an association that would place the image over existing
letters. Reconcile every occurrence, including repeated identical signs, and
check the words on both sides in the reader. Keep immediately following
punctuation with the image without baking that punctuation into its pixels.
Preserve these inline objects through later link and typography rewrites:
serializing a paragraph through text alone can silently discard image glyphs.
Reconcile their occurrence count and positions after those rewrites, and check
the actual rendered symbols, not merely unused manifest assets or alt text.

Keep short figures and tables together with their captions when they fit a
reader page, and discourage a break immediately after a caption. Verify this in
a paginated reader; adjacent XHTML elements alone do not prevent an orphaned
caption. For a long figure that spans reader pages, allow its earlier panels to
paginate but keep the final panel with its caption using modern and legacy
break controls. Recheck after text or heading repairs: a small reflow change can
strand a previously attached caption. Preserve block separators in serialized
XHTML too: a caption followed by a list or table must not fuse with its first item in a reader's text export.
If a reader treats `figcaption` as inline text, put its selectable caption in a
block paragraph inside the semantic wrapper and recheck adjacent prose. Preserve
the required direct-link structure of navigation entries when fixing analogous
export spacing; see the navigation checks in the validation guide.
Some readers ignore fragmentation controls on a `figure` or ordinary block
wrapper. For a complete object verified to fit one page, a responsive
`inline-block` wrapper can provide an atomic fallback. Do not apply this to
oversized multipanel material. Reconcile each rendered image with its entire
caption and credit on the same page; a total image count cannot detect a credit
or the beginning of a caption stranded on an adjacent page.
Check the complete exported object, including nested list introductions and
cell boundaries, rather than relying solely on its visual appearance.

Exclude each captured object's text from the prose stream, but do not discard
ordinary text above or below it. A floating table or figure may interrupt a
sentence at a physical page break. Reconstruct the interrupted paragraph before
placing the float at the next safe paragraph boundary; do not force the reader
to resume mid-sentence in a new paragraph after a picture. Keep continued table
panels adjacent and label them as continuations, not as new tables.

Inventory every numbered table caption before grouping continued panels. A
chapter can contain several tables, so chapter membership alone cannot establish
continuation. Reconcile each panel with its own caption and column headers;
check that a later comparison table has not inherited the preceding table's
labels. When reconstructing wide tables as labelled records, keep every source
row, its diagrams, and the distinctions between its fields.

Find that boundary in the complete ordered block stream, including across blank
leaves and chapter dividers. A search limited to neighboring physical pages can
miss the next block and wrongly send an illustration to the end of the ebook.
Keep the figure's owning section separate from its insertion boundary: an image
anchored just before the next chapter still belongs at the end of its own chapter.
Require an explicit disposition when no anchor is found; a silent end-of-book
fallback is not source evidence. Check every figure's actual packaged section.

For table crops, detect and keep every wrapped caption line as caption text,
even when the PDF changes fonts after the bold table number. Start the image at
the first table header/data row (or its top rule), never at a caption
continuation. End the image before the next numbered subsection heading and
its prose; heading fonts may be the same size as table text, so use both font
and heading structure. Place the extracted heading and opening prose after the
table in reading order. Compare the caption, crop top/bottom, and neighboring
text against the rendered PDF page to catch caption fragments and section text
leaking across those boundaries.

Group caption baselines before testing continuation indents: a lowered subscript
or raised symbol within a line must not masquerade as a new caption line. A side
caption can widen below the adjacent artwork; check for its continued sentence
and credit beneath the panel rather than enforcing its initial column edge.
Audit leftover caption/diagram typefaces in the recovered prose for leaked tails
or labels, using context to distinguish them from legitimate body text.

Inventory vector-only panels as well as raster fragments. A caption spanning
several stacked panels may begin beside the first and continue alongside the
last; the caption's complete vertical extent can establish their association.
Check every panel/frame and its labels against the source, since accounting for
every embedded raster image can still omit an entire vector illustration.

Font-reported text rectangles may understate visible label ink, especially for
transformed or bold labels in vector diagrams. A crop that includes every text
box can still lose a final letter. Check rendered ink and allow independent
edge padding rather than treating coordinate coverage as proof of completeness.
For a rotated full-page diagram, recover its caption separately and rotate the
artwork into a readable orientation; verify all arrowheads and labels again
in the packaged result. If extra padding would capture the original caption,
remove only that recovered caption on a working copy before making the asset.

Validate object coverage against the inventory, inspect every crop edge for
clipped labels or leaked prose, and check representative narrow and wide objects
in a reader preview. Compare the retained prose separately from captured object
text, so a completeness check cannot quietly excuse missing text as graphics.

Check both ends of a panel against its actual frame and neighboring prose.
Detecting a colored heading does not establish the illustration's top edge:
artwork may begin beside that heading. An oversized bottom can swallow the next
paragraph, while a mixed panel's old prose bounds can become invalid after its
art bounds change. Reconcile text ownership after every boundary repair and
review the actual packaged crops, including mixed text-and-diagram panels.

Treat annotations tied to staff positions, arrows or leaders as part of the
score even when the text lies above or below the staff. Compare crop edges
with the full printed label lines on both sides. Exclude those same regions
from prose extraction so aligned labels cannot interleave as a paragraph.
For a score that carries essential instructions, include readable alternative
text describing those instructions and their association with the notation.

Write editorial additions for a stranger reading the finished ebook without the
conversion conversation. Captions and replacement notes must stand on their own;
avoid workflow-relative wording such as “reader-supplied” or references to
“your image.” Describe the relevant editorial change directly, for example,
“Image replaced with a colour photograph.” Keep provenance and conversion
logistics in the QA record unless they help the ebook reader.

When an image description is derived from its caption, regenerate that
description after final caption repairs and cross-reference rewrites. Validate
the packaged caption and derived alternative text together so a repaired
measurement or word cannot remain corrupted in the image's accessible text.

## Floating instructional panels and nested exercise lists

Count semantic figures separately from PDF image placements. One anatomical
illustration may consist of many bitmap tiles, vector paths, arrows, and text
labels. Inventory all these components before defining a crop; an extracted
bitmap alone is not proof that the complete illustration was recovered.

Captions can appear above, below, or beside their artwork. A short caption's
width does not define the panel width. Use verified separator rules, neighboring
panels, image placements, and labels to establish boundaries, with explicit
source-reviewed overrides for irregular layouts. Inspect every crop edge in
contact sheets made from the actual packaged assets. Check bitmap coverage
against placement rectangles, and inspect vector lines and labels separately;
complete bitmap coverage cannot detect a clipped vector label or leaked artwork
from a neighboring figure. Keep continued panels together in reading order.

An instructional panel may contain ordinary prose and nested numbered/lettered
steps around photographs. Recover those descriptions as semantic paragraphs and
lists. If the corresponding print text is removed from a rendered image, retain
the original step numbers and letters beside the pictures so readers can match
them to the reflowed descriptions. Perform removal on a copy of the source,
preserving photographs and diagram strokes, and verify the resulting assets.
Do not duplicate entire exercise descriptions inside images and as body text.

Measure list indentation relative to the current column's left edge. Alternating
page margins or a column change do not create a new nesting level. Preserve list
continuity and explicit numbering across pages; use full-width headings to split
column-reading bands, then read each column in order. Place floats at complete
paragraph or list-item boundaries, and check that combined multi-step panels do
not become children of only the final step. Validate legal list structure and
inspect representative numbered lists with nested alphabetic steps in a reader.

Small type outside a captured object can be substantive: qualifications,
footnotes, exercise cautions, and cross-references often use the same small fonts
as figure labels. Audit excluded lines by font and position before release.
Reconcile every exclusion with a captured object or an explicitly documented
omission; retained-text coverage alone cannot expose wrongly excluded notes.
Keep recovered notes visibly separate from the main paragraphs and preserve
their relationship to the relevant figure, table, or passage.

A source may already replace an illustration with an availability or rights
notice. Retain the notice and original caption, record the missing source
artwork, and report that limitation. Do not treat it as a failed extraction or
invent a substitute. Complex tables and blank assessment forms may remain
verified, enlargable images; document their lack of searchable cell text.
Do not derive their crop solely from recognized word bounds: OCR can miss a
heading, blank answer lines, a table border, or an entire flowchart column.
Compare the full source page and every crop edge, retaining those non-text
features and labels at the native scan grid. Invalidate cached crops whenever
their source or rectangle changes.

Compare the retained source character stream in verified reading order with
packaged prose, allowing only documented transformations. Check styling and
paragraph/list grouping separately, then verify that a reader export retains
every complete paragraph. Rebuild these checks after any crop or font-role
change, because changing object boundaries also changes which text is retained.

Apply complete-paragraph and list-entry formatting decisions after structural
repairs have joined all their fragments. A later transfer from another column
can append text with stale OCR styles, leaving a previously corrected entry
inconsistent again. Reapply the reviewed spans to the final joined text and
validate the packaged complete entry, including deliberately emphasized words
in its transferred tail.

## Sidebar notes are independent text streams

A marginal note can overlap the vertical span of ordinary prose or a list.
Never sort its lines together with neighboring body lines by height: that
interleaves two independent sentences and can split list items. Identify a
sidebar from its complete text block, sustained narrow width, smaller type,
and position relative to the main text column. Small type alone is insufficient;
figure labels, captions, table cells, and footnotes can share that font.

Shaded panels may use filled curves rather than PDF rectangle objects; exclude
whole-page backgrounds when identifying them. For a contextual panel spanning
two columns, its bottom-of-page position follows both prose columns. Sorting it
after the left column alone can put it before the right-hand section it explains.
Resolve its semantic anchor after reconstructing both columns.

Estimate prose-column edges from repeated ordinary line extents. Whole-page OCR
may fuse a body line with a margin note, making extreme endpoints misleading.
Use a robust estimate, calibrated to the page's layout, then split mixed rows by
word coordinates before joining either stream. Review every changed assignment,
including short words and punctuation near the boundary, and recover any sidebar
words the combined OCR row lost. A plausible body sentence can still contain an
album title, reference label or other marginal text in its middle.

Read and join all wrapped lines within the sidebar first, preserving genuine
paragraphs, bullets, and emphasis. Render it as a visible semantic `<aside>`,
with restrained styling and no fixed width that makes it unreadable on a small
screen. For textbook sidebars, default to introductory placement: put a marginal
quotation or aphorism near the beginning of its source page's material, before
the first complete body paragraph, and after the generated section title when
it opens a section. If the page begins with a sentence continued from the
preceding page, finish that sentence/paragraph before inserting the sidebar.
Do not routinely defer introductory material to the page end or past an
author's closing sign-off. Treat explicit qualifications, cross-references,
and table/list notes as contextual exceptions: place them after the complete
paragraph or list they qualify, with source evidence recorded in the builder. A note that
qualifies a nested list belongs after that list, not inside its final bullet.
Do not reproduce print-only line breaks or describe an editorial sidebar as a
quotation. Remove a leading print-marker asterisk only after its role and
association have been confirmed; keep substantive asterisks elsewhere.

A framed panel may continue on another physical page without repeating its
title. Inventory these continuations across the whole book: an untitled panel,
a lowercase opening, or a preceding panel ending mid-sentence is a review
candidate. Reassemble the complete panel before inserting surrounding body
prose. Join verified sentence continuations across its parts, preserve each
illustration and its labels in sequence, and retain stable targets for the
original parts. Separate word-ownership and image-count checks can both pass
while the reader still encounters a detached sentence ending or illustration.
Verify the complete grouped panel in a reader, including image fit at a usable
viewport size; a complete working crop alone cannot prove reader presentation.

Do not limit recognition to one small font size, a list of page numbers, or
blocks already classified as notes. A pull quote or marginal commentary may use
larger type and initially be mistaken for body text or an inset quotation.
Inventory narrow blocks that occupy a separate horizontal region and overlap
main-column prose vertically, then review typography and neighboring content.
Treat italic/bold variants of the same font family as the same family when
using font differences as evidence. Weight font-family evidence by text length;
a tiny bullet or alphabetic marker in a different font does not define the
surrounding prose. Ordinary narrow exercise instructions must
remain list content, so record rejected candidates as well as confirmed ones.
`conversion/common/sidebars.py` implements this reusable candidate search;
its tests cover both margins, multiple sizes, inset quotations, and narrow
instructions that must not be reclassified.

Audit every similar marginal block when one failure is found. Compare main-body
reading order and sidebar text separately, and add checks that the recovered
note is one complete paragraph, neighboring sentences remain complete, and
list numbering/nesting continues correctly after the note. Verify placement
in a reader, because character counts can pass even when two text streams have
been interleaved.

## Illustrated exercise lists and numbered subsection titles

Horizontal instructions above a musical staff can describe changes at
specific beats or measures. Dashes between the labels may show the span
between changes. Keep these instructions aligned over the score, using the
source crop or reconstructing the original positions from verified coordinates
if the score already exists as a separate image. Add a readable text
alternative and remove any duplicate run of labels from the surrounding prose.

Audit score ownership in both directions. Inspect short text blocks immediately
before and after every score, then inspect every crop edge for the continuation
of a clipped word, arrow, slur, fingering or dynamic. Use source coordinates to
assign each direction to its measure, including labels below the staff. A word
between two scores can belong to either one. Keep bibliographic credits and
ordinary exercise prose selectable. Check for scores misclassified as generic
illustrations by looking for parallel staff lines in the images as well as
using existing asset labels. Look for regularly spaced staff lines in local
horizontal bands as well as across the full image. A short staff or an image
with several panels may have no full-width lines. Reconcile candidate
directions outside the crop against the source even if no ink crosses the
boundary. Multi-line labels can sit entirely below the staff. Flag unusually
short images near prose for a separate check for headings captured as art.
When repairing from cached evidence, preserve the
existing notation pixels and draw a position-dependent label only when its
wording and alignment are verified. Record any crop boundary the evidence
cannot resolve.
When the authoritative PDF becomes available after a cache-based repair,
revisit every reconstructed artwork label and previously clipped marking.
Render the complete compound object directly from the source and keep the
reviewed XHTML placement. Preserve the original arrows, slurs, fingering,
spacing and type instead of carrying forward a reconstructed label.

Inventory difficulty symbols and their labels independently of exercise photos.
A single embedded bitmap may combine a photograph and a rating band while the
label remains live PDF text. Split at the verified photo/band boundary, retain
all whole and fractional symbols, and keep each band with its selectable label.
Review the actual crop interiors: the last dense pixel row may belong to the
symbols rather than the photo. Check other image objects for duplicated slivers
of the same band. A truncated label is a source-review candidate even if it no
longer matches the usual label text; exact-label counts alone miss such cases.

For textbooks, inventory every printed list marker and reconstruct each complete
item before sorting it into reading order. Two adjacent descriptions may share
all their baselines while belonging to independent columns or cells. Do not
interleave their lines by vertical position, and do not infer a new list level
from a page-margin change or from crossing a fixed column threshold mid-word.
Use the source text block, hanging continuation edge, marker sequence and panel
boundaries together. A marker may be extracted alone on the same baseline as
its description, or two levels may share a line (`2. a.`); recover both levels
explicitly. Preserve verified numbering across pages and validate marker values,
nesting and the complete continuation text for every item, not only a sample.

A numbered short title can introduce a subsection rather than a list item.
Check the following paragraphs and the source hierarchy before classifying it.
Render a verified numbered subsection as a heading, retaining its number. When
an item has a separately printed label followed by explanatory prose, keep the
label and explanation in separate blocks even if both share one extracted PDF
text block; do not append the explanation to the title line.

In the specific case of an introductory list label followed by examples printed
one per line, preserve the first example on its own line as well. OCR/extraction
may put that first example in the label's text block while the remaining examples
form separate blocks. Reconstruct the examples as a nested semantic list when
the source supports it; do not split ordinary prose merely because it contains
`e.g.` or a physical line ending.

If an illustrated exercise plate is separated into reflowable items, complete
the separation: associate each picture or vector cell with its numbered exercise
and, where the source distinguishes them, its lettered variation. Do not leave
a combined plate attached to the final item, or split only the prose while
letting unrelated pictures drift together. Record source rectangles and explicit
step-to-image mappings; geometric proximity alone is insufficient when captions
sit below or beside their pictures. Preserve complete vector drawings, labels
and arrows, not only embedded bitmap resources. If one source illustration
serves several variations or an entire motion cycle, keep that shared relationship
explicit rather than inventing a one-to-one mapping. Audit complete artwork
coverage after splitting, and visually inspect every new crop and its association
in the packaged EPUB, along with narrow-screen reader examples.

A placed bitmap's rectangle can overlap another picture, causing a page-rendered
crop to contain a corner of the neighbor even though bitmap coverage is complete.
Inspect crop edges and use source-verified cell boundaries or narrowly recorded
cleanup masks to remove only the foreign fragment. Vector poses can also extend
below or beside their descriptions; the first caption line is not a safe crop
edge. Audit vector-path coverage as well as bitmap coverage after splitting a
plate, then visually check the result. Retain movement arrows and panel labels.

Audit every font run inside an exercise-description block, including smaller
qualifications. A parenthesis or a short alternative such as “or opposite sides”
may be printed at caption size while remaining part of the instruction. When
splitting illustrations, recover that text into its item's prose before removing
it from the image. Search for small text classified as artwork inside blocks
that otherwise contain list descriptions; ordinary prose coverage checks cannot
catch text that was wrongly excluded from the prose inventory.

## Image-led books and designed quotation pages

For visual teaching books, consider a hybrid reading edition: reflow ordinary
explanations while retaining complete diagrams, speech-bubble conversations,
comparisons and worksheets as composed illustrations. Fonts alone cannot
establish ownership: ordinary body type can label an axis or complete a diagram,
while a small parenthetical qualification can belong to prose. Close ownership
over complete text rows and paragraphs before cropping, including shifted inline
font fragments. Reconcile every source fragment once, and separately check that
recovering a marginal note has not clipped a neighboring bubble or frame.
Keep parallel comparison labels with their respective columns. Extracting
“before” and “after” as consecutive prose paragraphs can reverse their order
because of small baseline differences, or strand both on the reader page before
the comparison. Check these associations in the paginated reader too.

Inspect how images are actually stored before promising direct photo extraction.
A PDF can consist entirely of one JPEG per page, even when the prose looks
cleanly typeset. In that case there are no separate original photograph objects
to extract. Preserve complete photographic plates and designed text pages by
copying the embedded image streams unchanged. Recover illustrations embedded
in prose pages by cropping the decoded page at native pixel coordinates and
saving losslessly; do not resize, repeatedly JPEG-compress, or render the PDF
at a lower resolution. Record source dimensions, crop rectangles and hashes,
and prove full-page assets are byte-identical and crop pixels match the source.
Do not claim to have recovered higher-resolution camera originals.

Treat large typographic quotations, calligraphic pages and graphic chapter
dividers as designed illustrations when their aesthetic arrangement is part of
the book or the user requests it. Keep them inline in the source reading order,
with sensible viewport sizing and semantic navigation. Do not turn OCR of those
pages into duplicate body paragraphs. Recover ordinary photographic captions as selectable text, including rotated
outer-margin descriptions and credits on designed quotation pages. Retaining a
page image does not justify retaining its explanatory caption inside the image.
Crop the artwork independently, preserving substantive internal lettering and
original multi-panel relationships. Split independent pictures when needed to
exclude a caption embedded between them; retain explicit links/labels so the
recovered description still identifies each object. Audit every facsimile and
stitched spread for this failure, not only prose-page illustration bands.
A shared dark background does not prove a continuous photograph: inspect for
repeated subjects and separate exposures as well as visible gutters. Split
independent photographic grids into individual native-pixel assets, retaining
shared captions and source order; keep internal panels of a historical document
or artwork intact. Check crop edges at native scale across **all** image classes,
including unnumbered plates and newly recovered panels. Thumbnail review and
numbered-figure-only checks miss one-pixel white or pale interpolation fringes.
Distinguish the photograph's actual background from an added mounting matte.
Review broad black borders around reproduced paintings, documents and portrait
panels as well as white gutters. Thin edge pixels can be grey or coloured blends
from the page/image boundary; a near-white threshold alone misses them. Inspect
all four edges against their immediate inner neighbours at native scale. Record
reviewed source coordinates and preserve genuine image content and frames.
For designed text images, check visible left/right balance around the lettering;
a rectangle centred on the source page can still contain unequal internal
margins. Trim excess blank margin without re-typesetting the design.
Audit separately photographed views even when they share one figure number
and caption. Preserve that number/description and update positional wording to
the new reading sequence; a numbered-figure inventory is not a panel inventory.
Where picture credits are retained, link captions to their source-supported
credit entry. Resolve page/position codes against source regions; do not assign
one of several photographers solely because their entries share a page number.
For a credit that names a particular position, verify that its return link
lands on that image after reflow. If one entry credits several separate images,
give each image its own destination.
Record ambiguous associations instead of inventing a specific attribution.
Reserve reader viewport space for the selectable caption; a near-full-height
image can push it onto an otherwise empty page even inside one figure. Review
the packaged reader output and size captioned plates accordingly.
If a caption is overlaid on otherwise blank photographic background and a
rectangular crop would discard meaningful artwork, remove only its reviewed
text region on a working copy with a source-matched background. Record this
exception, its bounds and fill; compare every unmasked pixel to the source and
inspect the result for a visible patch. Do not paint over subjects or describe
the masked region as byte-identical original artwork. Identify dense
back matter retained as facsimiles in the book's conversion record.

In image-led books, marginal text that resembles a sidebar may actually caption
an adjacent, preceding, or following photograph. Classify it by function before
applying the default introductory-sidebar placement. Associate numbered figure
captions with their figure; keep “previous” and “overleaf” descriptions near the
referenced plate sequence. Extract caption text independently from narrative
prose so it cannot be joined into an interrupted sentence. When publisher matter
shares a page with a photograph or substantive illustration captions, omit only
the publisher material and retain the photograph and captions.

Audit crop boundaries against pale artwork and circular or irregular pictures.
A dark-pixel or color threshold measures strong ink, not the complete image:
light edges and small figure labels may extend well beyond its detected bounds.
Use the neighboring prose and white gutters as additional evidence, review every
new crop, and retain full-bleed edges at the page boundary. OCR prose columns and
margins separately after this classification; a whole-page OCR pass may merge a
small caption and a large drop-cap paragraph onto the same text line. Recover
verified drop capitals explicitly and audit every chapter's first sentence.

Caption columns can vary in width even within a repetitive book. Some
right-aligned captions extend much farther left than their neighbors, and some
outer-margin lines reach the page edge. Use the full available margin up to the
verified prose gutter, then audit OCR words touching crop edges. A plausible
OCR sentence is not evidence that its first or last words were fully captured.

## Continuous artwork across facing pages

Inventory double-page illustrations as logical spreads. When an image is meant
to continue from the left page onto the right, stitch the native pixels in that
order and embed one lossless image in both the EPUB and any requested image
archive. Do not leave the two halves separated by reflowed prose or export them
as duplicates alongside the joined result. Distinguish whole photographic pages
from image bands on prose pages: stitch only the artwork bands in the latter
case, retaining both pages' narrative and captions as semantic text.

Use a shared vertical source interval for matching bands, and verify that the
left and right halves meet at the correct height. Preserve full-bleed page edges
at the seam; do not invent missing artwork or crop away printed content to hide
a genuine gutter. Do not resize either half to force an alignment. Save joined
JPEG-derived pixels as PNG to avoid another lossy encoding, and validate each
half against the corresponding source pixels. Keep provenance, source-page
pairs, dimensions and checksums in an archive inventory. Confirm that the image
ZIP contains the same joined assets as the packaged EPUB, with no orphan halves.

## Figure labels, captions, and obsolete print directions

Inventory numbered illustrations as individual semantic objects, rather than
assuming that one horizontal picture band is one figure. Neighboring pictures
with different figure numbers need separate crops and their own adjacent
captions. Captions may be printed above, below, in a margin, or on a neighboring
page; reconcile every printed number with the image inventory before placement.
When one source caption describes a series, retain that description once and
associate every member explicitly, with linked figure labels if needed. Keep
multi-panel artwork that has a single source figure number together.

A reflowable caption must not duplicate a figure number already baked into its
image. Recover the full numbered caption in selectable text, including captions
above tables, and remove it from the graphic crop. Verify that the caption's
last line, credit, note marker or centered formula has been recovered before
using the gutter after it as the crop edge. Preserve letters, scales, diagrams and
other labels that are actually inside the artwork. Compare all four crop edges
against the rendered page and the positioned label boxes. Even a sliver of an
exterior label can leave cropped letters, and OCR boxes can miss the outermost
ink. If captions fall between panels, recover the text in panel order and check
the packaged panels for clipped or duplicated captions. Facing pages can
contain both continuous artwork and separate neighboring figures. Join only the
continuous object, preserving the neighbors as their own figures.
Retain native pixels and update any image archive from the same final assets.

Normalize figure references to one space between abbreviation and number, such
as `fig. 1`; audit missing or repeated spaces across inline markup. Check that
an OCRed `Jig.` or `Sig.` is really a figure label before correcting it. Use the
book's verified abbreviation and capitalization consistently.

Remove print-only guide headings such as `PREVIOUS`, `OVERLEAF`, and `FOLLOWING`,
and leading or trailing printed-page labels, including folios in figure-list
entries, from converted captions. Preserve the actual illustration description
and place it with the relevant image. Keep the full label or description,
including a subcaption and note marker, rather than reducing it to its figure
number. Make the complete cleaned caption link to its verified figure, even
when print link runs split the caption, and do not leave a trailing folio.
Translate useful internal page references into live EPUB links to figures or
sections instead of leaving nonfunctional page numbers. If descriptions baked
into a scan contain those labels, recover the descriptions separately before
removing the scanned caption block. Update left/right-page directions to
meaningful plate or panel references when the original arrangement no longer
exists. Reconcile the caption text and alternative text with the same cleaned
wording, and confirm that no caption prose is duplicated inside the image.

## Excess margins around extracted illustrations

Before trimming margins, flag ink touching a crop edge. Native text rectangles
can underestimate transformed lettering, so a crop can lose letters despite
containing every reported text box. Review a padded source view, extend only the
affected edge, and recheck ownership of any newly included prose. Do not trim a
clipped letter into an apparently tidy edge. Reject empty crops created from
hidden/clipped PDF text or a proposed region containing only white paper.

After splitting neighboring illustrations, audit the outer margins of every
final crop, including the assembled result of a stitched image. Trim verified
blank page gutters to the artwork bounds, leaving only a minimal protective
edge where needed. Ignore isolated JPEG speckles when detecting bounds, but
visually check faint lines, pale backgrounds, captions internal to the artwork,
and small scale labels before trimming. Preserve intentional space inside a
multi-panel figure and alignment at a stitched seam. Use the same reviewed
native-resolution crop in the EPUB and any image archive, and retain the crop
coordinates in the reproducible build evidence.

Inspect crop edges at native resolution as well as in reduced contact sheets.
A one-pixel pale scan border can remain visible when enlarged even though a
thumbnail looks tightly cropped. Audit the complete outer rows and columns for
near-uniform pale strips followed by a sharp transition into rectangular art;
remove verified strips rather than retaining an arbitrary protective white
border. Do not mistake pale photographic content or deliberate print borders
for page whitespace. Check the packaged image bytes, since a correct working
crop does not establish that the final EPUB contains it.

A fixed near-white threshold is insufficient for scan borders: interpolation
and JPEG compression can turn an edge into a uniform grey or tinted strip.
Compare the first few outer rows/columns with the neighboring image content,
using both brightness and variation along the edge. A nearly uniform pale strip
followed by a sudden darker or more textured row is a review candidate even
when it is below the white threshold. Remove the verified interpolation fringe
as well as the blank strip. Review all edges of all figures when this occurs;
for stitched artwork, adjust the outside edge or both aligned vertical bounds
without deleting genuine artwork at the interior seam.

Establish crop ownership independently from source-page geometry. The crop must
own all artwork, including internal scales, labels and intentional panel
borders, while excluding exterior captions, titles, body prose, folios and
neighboring objects retained as text. Use the rendered source or matching
reference to resolve ambiguous boundaries, then verify every edge—top, bottom,
left and right—at usable size, including for vector artwork that must be
rendered before cropping. Record the final ownership decision and inspect the
crop in the packaged reader output, not only the working image.

## Typography and line recovery across layout changes

Calibrate scan-based bold detection against ordinary prose at the same printed
size. A larger roman body face can retain more ink than smaller bold captions;
a fixed stroke threshold across an entire book can make whole pages falsely
bold. Check both typography and paragraph leading when front matter uses a
larger, full-width layout than the main columns. Set paragraph boundaries from
that layout's indentation and line spacing, rather than reusing narrow-column
thresholds. Centered acknowledgments should preserve individual names while
joining wrapped introductory and closing prose into complete paragraphs.

Coalesce fragments of one physical line by baseline and horizontal position
before ordering lines vertically. Tiny baseline differences between words and
ellipsis dots must not reorder a sentence. Column boundaries should prevent
cross-column merging only on pages that actually use those columns; full-width
display text and introductory matter need their own reading-order regions.

Use each page's verified gutter when assigning font fragments to columns.
Facing pages can shift both text columns: a cutoff copied from the opposite
page may send the final bold or italic word of a left-column line into the
right column. Reunite fragments within the correct column before interpreting
indents or paragraphs. Review fragments near both gutter edges, and validate
complete sentences on both sides; complete character coverage alone cannot
detect this reading-order error.

## Recover complete emphasis blocks, lists, and diagram labels

Word-by-word scan measurements can drop short words inside a uniformly bold
quotation, caption, or emphasis paragraph, and can mistake isolated heavy
letters for italic type. Audit fragmented style runs across the whole book,
including short words and punctuation. Review each candidate against the scan
and recover the complete source span. Retain genuine italic words within bold
text; a majority vote must not erase real emphasis or extend bold over a roman
sentence at the end of the same paragraph. Repeated display quotations need
complete opening/closing marks and ellipses checked as whole units, rather than
normalizing their punctuation word by word.

A boxed or shaded passage can span two columns while ordinary prose above it
continues from the first column into the second. Recover the entire box as one
independent stream, including its heading, introduction, both list columns,
and closing comment. Finish the surrounding prose before inserting the box.
Inspect every edge: a boundary through one text row can leave only some words
of a sentence outside the panel. Reconstruct the row as a unit and audit mixed
body/panel ownership. Compare semantic list counts and item order with the scan;
consecutive styled paragraphs alone do not establish a complete list.

When a list's later elements each have their own source line, give its first
element the same treatment, even if it follows a colon or a column transition.
Do not let a fragmentary final item absorb the next column's prose. Preserve
wrapped lines within an item, combine wrapped heading lines, and keep category
headings outside the list they introduce. Oversized list numerals may have a
baseline far below the first text line; align them to that first line using
geometry before sorting, so they do not drift after the sentence or break it
into two paragraphs. A short heading above a long horizontal rule can govern
several columns even when the title itself is narrow; use the rule's span when
establishing reading-order bands.

Masking prose inside an illustration rectangle must not remove diagram labels.
Audit short masked strings separately: words such as “worry” or “WOOD” inside
a diagram or bottle label belong to the picture. Every confirmed label error
triggers a review of other small internal masks. For scans with tinted paper,
fill removed text areas with sampled local paper colour and opaque pixels.
Transparent cutouts can render black in ebook readers. Keep all unmasked
artwork at native resolution and inspect the packaged assets in a reader.

## Shaded panels, intrusive rules, and interrupted lists

Use a verified panel's background/frame geometry to establish its text ownership,
independently of the majority font style. A quotation panel can mix roman, bold
and italic paragraphs; changes in emphasis do not end the quotation or turn
each physical line into a separate block. Preserve its paragraph boundaries
and compare the complete panel with the surrounding prose after reflow.

Border strokes and shaded backgrounds can become convincing OCR tokens such as
`I`, `J`, `|`, `^`, or stray punctuation inside an otherwise readable paragraph.
Finding a cluster is a trigger to review the complete panel and its parallel
entries against the scan. Recover words, punctuation, emphasis, and numbered
membership together; do not merely delete every matching character. Ordinary
pronouns, mathematical notation, and genuine punctuation must remain intact.

A wrapped line just beyond an image mask can be mistakenly assigned to the
image and disappear from prose. Compare the interrupted sentence with the
source, extend the prose cutout to include the complete final line, regenerate
the image, and prove those word IDs now belong to the prose. Do not merely
insert a second transcription while leaving the same words inside the picture.

A page-wide heading cutoff derived from one column's first baseline can clip
short words in another column whose baseline or glyph centers sit slightly
higher. Derive the retained opening band from the actual glyph-box tops across
all body columns, and audit words excluded immediately above the cutoff. Restore
misclassified words to prose ownership rather than inserting replacement text
while leaving the original excluded. Retained-only text comparisons cannot
prove that excluded words were legitimate exclusions.

## Caption ownership beside prose

On pages with prose in one column and an illustration grid in others, review
unclaimed short labels beneath drawings before merging text by reading order.
A caption missing from the figure inventory can otherwise be appended to the
last prose paragraph in another column. Assign caption ownership from the
source geometry and validate that the label occurs only inside its figure.

Caption rectangles can overlap the final letters of neighboring prose when
text wraps around a photograph. Retain character IDs and check the complete
words on both sides of each boundary. Where verified PDF drawing order keeps
captions in a separate text run, use that run together with geometry and fonts
to establish ownership; drawing order alone is not a general reading-order rule.
An apparently intact caption is insufficient if its selection clipped body text.

## Panel and caption ownership

For side-by-side panels, attach each caption to its panel before joining line
wraps. A common baseline can cross several different captions. Check reading
order by panel and verify that each caption continues at its own horizontal
indent. For split images, check that each panel reference lands on the correct
crop and that the shared figure number appears once.

In engraved examples arranged in rows, assign each alternative to its printed
row before cropping columns. A broad right-hand crop can collect alternatives
from consecutive rows, while a narrower left-hand crop can lose half a pattern.
Preserve both alternatives and their comparison in one crop when they fit at
reader size. Check that a connector such as “or” appears once and never trails
an unrelated label. Keep notation, arrows, and fingering with the score.

Check the following source page for a repeated figure number or a continuation
of the panel letters. Keep those panels in the same figure sequence, link
individual references to their panels, and suppress print continuation labels
after recording their ownership. Search the final reading stream for detached
or repeated captions, including wrapped caption tails without a panel letter.

Compare the figure and panel named in each link with the caption at its
destination. A destination that exists can still open the wrong demonstration.
If the printed figure number sits beside panel (b), use the panel order and
their labels to assign the whole group. A link to panel (a) should open that
panel. Keep the shared number once, on the first panel in the reading order.
Include unlinked figure mentions in this comparison. A misread panel letter
can turn a valid reference into an apparently nonexistent figure number.
Reconcile gaps in the caption sequence with the scan, checking for labels
absorbed into headings, captions joined to nearby prose, and figures
misclassified as other kinds of artwork. When a verified direct link identifies
the example, omit any redundant link left over from its printed folio.
Test tall, narrow diagrams at a small reader page size. Cap their display width
when enlarging them to the full text width would separate the complete graphic
from its caption. Keep the image itself at the recovered resolution.

Inventory panel rows from the scan independently of the proposed assets. For
individually captioned photos, compare the number, positions, and letters of
the printed panels with the final crops. If adjacent captions share a crop,
or none covers a printed panel, inspect the whole row and its neighbors.
Check the complete rectangular photo against the scan, including the inner
gutters. One crop may span neighboring photos, a separate score or a caption,
even when the crop is sharp and the visible figure number is correct.

When two objects share a continuous background, trace their outlines at
different heights before choosing a split. A hand, plinth or case corner can
cross an otherwise clear gutter, so a single vertical cut can clip one object
and leave a fragment in its neighbor. Review the source outside all four crop
edges before trimming. If the smallest rectangles that contain both complete
objects overlap, keep each complete outline and confine any cleanup to the
intruding fragment. Use verified empty background from the same source where
it matches. Record the source and destination rectangles and verify that every
pixel outside the recorded patch still matches the native crop.

The full rectangle of an instructional panel includes its heading, introductory
text, every list column, diagram, and caption. A rectangle starting at the
picture or lower half of the box silently leaves its upper text in the main
stream. This can insert a heading into a continuing sentence or split a list
around unrelated prose. Check the complete block against the scan and place it
at a safe boundary after the related prose; a user-requested chapter-end position
takes precedence over the introductory-quotation default. Keep a preceding list
of examples before a subsequent checklist, even when the checklist lies below
the first column and the examples occupy the next column. Validate the final
sequence and test the repaired surrounding prose as well as the box itself.

A prose sentence mentioning `Figure N.N` is not automatically a caption.
Confirm a caption opening from its position, local type size and complete
paragraph group; do not let a reference in ordinary prose remove that line
from the text stream or expand the adjacent image crop into it.

Caption selection must compare all neighboring text, not merely choose the
nearest bold paragraph. A bold body paragraph can resemble a caption while the
real caption is roman in the hidden OCR. Audit unexpectedly distant captions,
verify the source, and reconstruct page-end prose across the separately owned
caption. Image alternative text should use the same cleaned wording as the
visible caption, without raw OCR or print-line hyphenation.

Text completeness does not prove illustration completeness. Compare residual
ink regions against the figure inventory after excluding retained prose,
verified headings, rules, and semantic panels. Small product drawings and signs
can be missed even when every OCR word is accounted for. Review residuals
against the scan and retain lettering belonging to a drawing inside its image.

### Cropped pages backed by shared spread images

A PDF page can display only part of a larger embedded scan, and facing PDF pages
can reuse the same image with different placement offsets. Inspect the image
placement transform and the page rectangle before extracting it: saving the
entire bitmap can introduce the facing page, while treating its pixels as a
single page can crop the wrong text. Map each verified page/region through the
placement transform to native image pixels. Cache decoded spreads for adjacent
crops, preserve the original resolution, and check the resulting page identity.
For scholarly facsimiles, inspect the outer margins too; line numbers belonging
to the critical apparatus must not be mistaken for disposable whitespace.
