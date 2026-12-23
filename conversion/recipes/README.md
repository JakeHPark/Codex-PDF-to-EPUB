# Runnable conversion recipes

These recipes generate their own sources and keep each conversion decision
with the code that applies it. Use the [conversion workflow](../README.md)
when adapting one to a book.

## Studio Notes

[Studio Notes](studio_notes.py) is an original one-page fixture. Its authoritative
revised edition is a two-column raster PDF with highlighted text and a music
example. Its earlier EPUB supplies an inline emphasis span confirmed in the scan. The revised
wording comes from the scan. The crop preserves the full staff, and its
caption remains selectable.

From the repository root, with Python, lxml, NumPy, Pillow 10.1 or later,
Tesseract, and Poppler available:

```sh
python3 -m conversion.recipes.studio_notes tmp/studio-notes-demo
```

Use a fresh destination. Inspect the generated sources, EPUB and `inventory.json`
to see the edition decisions, crop coordinates and file checksums. The recipe
checks packaging, cover, reading order, wording, emphasis and the crop. It uses
the bundled English OCR model. Add `--reader ebook-convert` to check Calibre's
reading stream. For a real book, map its own source regions and follow the
[release workflow](../README.md#release-orchestration).
