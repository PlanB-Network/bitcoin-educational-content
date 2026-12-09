# Course images: source SVG + strings

> A diagram is stored once as a drawing (SVG) and its words are stored apart, one small file per language.
> The WebP files that courses cite are rendered from these two. Fixing a word is a one-line change, then a render.

## 1. When an image migrates

- **Lazily.** An image moves to this system only on the day it must be fixed or translated. Never in bulk.
  The old PowerPoint / exported WebP stay as history.
- **Photos, screenshots, maps, logos are never translated.** Their meaning goes into the image's alt and title in each
  language file (see `image-metadata.md`). Marks added on a screenshot (arrows, bubbles) become an SVG layer drawn over the
  screenshot, which is linked with `<image href="raster/...">`.
- What migrates: diagrams, charts, tables, timelines — drawings whose words must be read.

## 2. Files

```
courses/<id>/assets/src/<NNN>.svg            the drawing (NNN = the image number the course cites)
courses/<id>/assets/src/strings/<lang>.yml   the words, one file per language (en is the reference)
courses/<id>/assets/src/review.yml           optional: render warnings a human looked at and accepted
courses/<id>/assets/src/glossary.yml         optional: course terms (same shape as image-glossary.yml)
courses/<id>/assets/src/raster/              optional: bitmaps the drawing embeds (logos, screenshots)
courses/<id>/assets/<lang>/<NNN>.webp        the rendered file, what the course text cites
docs/content/courses/image-glossary.yml      the repository glossary
```

A language gets its own rendered file only where its `<lang>.md` cites `assets/<lang>/<NNN>.webp`. A language whose
text cites `assets/en/<NNN>.webp` shares the English render (and gets every fix with it).
If the same drawing is cited under two numbers, there is one source: the root `<svg>` lists the other number in
`data-also="050"`, and both files are rendered from it.

## 3. Drawing the SVG

- **Size**: `width`/`height` on the root `<svg>` equal the original image (in pixels). The gate refuses another size.
- **Every word a reader must read is a `<text>` element.** Never convert text to paths (outlines); never bake it into a bitmap.
- **A translatable text is identified** by `data-t="key"`, or by `id="t-key"` (a layer named `t-key` in a design tool).
  Text without a key is drawn as is in every language: protocol constants, math symbols, code.
- **Every translatable text has a box**: `data-w` (width in px) is required; `data-h` (height) allows wrapping.
  `x` is the box's left edge, centre or right edge, following `text-anchor`.
  Optional: `data-lines`, `data-min` (smallest readable size), `data-valign="top"`, `data-mode="para"`, `data-lh`.
- **40 % spare room**: each box is at least 1.4 times what the English text needs at full size. Other languages are longer
  (German, Spanish +20–35 %). The gate measures it.
- **One font setting**: name only the PBA font, `font-family: Rubik, sans-serif` (and `DejaVu Sans Mono` for code, with
  `data-font="keep"`). The renderer uses a stand-in (Lato) while Rubik is not installed; nothing changes in the SVG
  when it is.
- **Colours**: PBA orange `#FF5C00`, black `#000000`, white `#FFFFFF`, greys `#111111`, `#222222`, `#3A3A3A`, `#888888`,
  `#DDDDDD`, `#F2F2F2`. A migrated image keeps the colours of its original; a new image uses only these.
- Inline styles for emphasis: classes `hl` and `hl2` in the SVG's `<style>`, used by the strings' marks (below).

## 4. Strings

```yaml
# courses/cyp201/assets/src/strings/es.yml
004.output: "salida (512 bits)"
```

- Keys: `NNN.key`, lower case (`a-z 0-9 _ -`). One key per translatable text. Same keys in every language.
- **Plain text.** No HTML, no `<` or `>`. The only marks: `**bold**`, `==accent==`, `~~accent 2~~`, `\n` (forced line
  break), U+00AD (soft hyphen: where a long word may be cut). A translation keeps the same marks as English.
- The alt and the caption are not strings: they live in the course text (`image-metadata.md`).
- Strings are translated and reviewed like the course text.

## 5. Glossary

`docs/content/courses/image-glossary.yml` (plus an optional course file):

- `keep`: never translated, never broken across two lines. If English holds the term, every language holds it exactly
  (`Bitcoin seed`, `HMAC-SHA512`, `secp256k1`, `BIP32`...). Case matters: BIP32's key is `Bitcoin seed`, not `Bitcoin Seed`.
- `nobreak`: may be translated, never broken across two lines (`Bitcoin`, `Lightning Network`; per language, e.g. Thai `บิตคอยน์`).

## 6. Render

```
rendu.py courses/<id> [--lang es,pt,it] [--image NNN] [--check] [--out DIR]
```

The renderer reads the SVG and one strings file, fits each text in its box (same size, else shrinks down to a readable
floor, else wraps when the box allows it, else fails naming the key, the language and the missing pixels), renders with a
headless Chromium and system fonts, and writes a WebP of at most 200 KB at the SVG's size. XMP: `dc:title`, `dc:creator`,
`dc:rights`, `dc:source` are carried over from the file being replaced; `dc:description` is the `en.md` title of that image
when it has one, and absent otherwise. `--out DIR` writes previews outside the course.
It needs Python 3 with Pillow and PyYAML, and a headless Chromium. (Today it lives in the maintainers' tooling, not in
this repository.)

## 7. The gate (`--check`)

Writes nothing; exit 1 on any failure:

1. every key of the SVG has a string in every language, and no string is unused;
2. no text fails to fit, leaves the canvas, or lacks a box; English leaves 40 % spare room;
3. `keep` terms are present as written; marks match English; no markup;
4. no **unreviewed** warning. Warnings: two texts overlap, a text leaves the shape it sits in. Look at the image; if it
   is fine, list the warning in `review.yml` (`"004.es": ["output / shape"]`, or `"004.*"` for every language);
5. every published file exists, is ≤ 200 KB, has the SVG's size, and its XMP `dc:description` equals the `en.md` title
   (absent when untitled);
6. it is not stale: a fresh render gives the same pixels. A source changed without a render fails here.

## 8. Designers

- **Inkscape**: edit the SVG directly; it keeps `data-*` attributes and ids. Save as *Inkscape SVG* or *Plain SVG*.
- **Figma / Illustrator**: they may drop `data-*` attributes and may convert text to outlines on export. Name each
  translatable text layer `t-<key>` (it becomes `id="t-key"`), export with text kept as text
  (Figma: untick *Outline text*), then put back `data-w` (and `data-h`) on each `t-` text. The gate refuses a text
  without a box.
- Keep the ids and the size. Run `--check`; fix what it names.

## 9. How a fix propagates

- A wrong word in a drawing: fix the English string (or the SVG, for a constant), check every language that copied it,
  render, commit the source and the WebP files together. Languages that share the English file get the fix at once.
- A wrong layout: fix the SVG once, render every language.
- The gate's stale check stops a source change that was not rendered.

## 10. Scaling

- **A new language = one strings file** (`strings/<lang>.yml`), rendered and checked; the drawing is not touched.
  Its text then cites `assets/<lang>/<NNN>.webp`.
- One source per drawing, whatever the number of languages: a fix costs one edit, not one export per language.
- Non-Latin scripts need their fonts on the rendering machine (CJK, Thai, Devanagari, Arabic script); right-to-left
  languages keep the drawing unmirrored.
