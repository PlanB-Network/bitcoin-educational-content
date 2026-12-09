# Images per language: full copy or fallback to English?

Measured on commit `53ad46cdb9` (branch `workshop`, 5 December 2026). Every number below comes from
`scripts/image_language_stats.py`; see [How to reproduce](#how-to-reproduce).

## The question

Today every language folder holds its own copy of every image:
`courses/<id>/assets/<lang>/<n>.webp`, for about 30 languages. Many images contain no text, so the copies
look redundant. Two ways to cut them:

- keep **one complete list of images per language** (the current rule: easy to export, deploy, fork and verify);
- keep text-free images **once** (in `en/`) and let other languages **fall back to English**, with exceptions per language.

The principle so far is simplicity over optimisation. This document checks that principle against numbers.

## Short answer

**Keep one complete list of images per language (scheme A). Do not adopt the fallback to English (B) now.**

The numbers that decide it:

1. **The language images are small.** All 36,151 images in language folders weigh 1.67 GB, 14 % of
   `courses/*/assets` (12.16 GB). The other 86 % is 432 `.pptx` source files (10.48 GB), one per language
   per course, which no image scheme touches.
2. **The safe saving for B is 0.85 GB, 7 % of the working tree.** Only 18.9 % of non-en copies are
   byte-identical to `en/` (12.1 % of the bytes). Another 39.9 % are visually the same (41.5 % of the bytes).
   Together that is 53.6 % of the non-en bytes, or 0.85 GB. The next 20.4 % (23.3 % of the bytes) cannot be
   told from translations by a hash: of 12 such pairs I looked at, 8 had translated captions or labels.
   A fallback rule built on such a hash would silently drop translations.
3. **The cost that actually hurts is rewriting, not storage.** The history holds 7.95 GB of image blobs
   against 1.21 GB still in HEAD. Images take 7.70 GB of the 11.2 GB `.git`, 0.97 of their raw size
   (webp does not compress). Since 1 November, 143 commits wrote 2.16 GB of image blobs, about 1.3 times
   the whole language image set. Scheme B halves the files touched per rewrite but does not stop rewrites.
4. **Where simplicity loses:** the working tree and the history, not the images. One full redo pass of the
   images adds about 1.6 GB to `.git` for ever (more under B only if you keep rewriting copies), and the
   432 per-language `.pptx` make a fresh clone 23.3 GB on disk (12.1 GB tree plus 11.2 GB `.git`).
   Those are the two things to attack first, and neither needs a fallback rule.

If a change is wanted, the cheap ones keep the contract of A: fewer, batched rewrite passes (one commit
per course), a deterministic encoder so an unchanged image keeps its blob, and a separate decision on
where the `.pptx` files live.

## Method

- **Inventory.** `git ls-tree -r -l HEAD courses`, files under `courses/<id>/assets/`. A *language folder*
  is a first-level folder named like a `<lang>.md` file of any course. Files are classed as image
  (`.webp`, `.svg`), source (`.pptx`) or other. Unique blobs are counted by git object id.
- **Perceptual comparison.** Each non-en `.webp` is compared with the `en/` image of the same file name
  (26,981 non-identical pairs decoded; 6,438 copies are the same blob; 577 copies have no `en/` image of that name). Same git blob means
  *identical*. Otherwise both are decoded (alpha flattened on white) and reduced to grayscale:
  dHash 16x16 (256 bits), the mean absolute difference of a 64x64 thumbnail, and the largest mean
  difference of any 8x8-pixel block of that thumbnail (a caption changing in one corner moves this one).
  *Visually same* needs the same aspect ratio (within 2 %), dHash distance at most 6, mean difference at most 1.5
  and worst block below 3. *Ambiguous* is the same aspect ratio with worst block from 3 to 10. Everything else is *different*.
- **Why the thresholds are not finer.** I checked them by eye on 16 random pairs (side by side).
  Worst block 1 to 3: 4 of 4 identical in content. Worst block 3 to 6: 2 of 6 identical, the other 4
  had translated labels or speech bubbles. Worst block 6 to 10: 2 of 6 identical (the others had
  translated labels, or only a translated credit line). In all, 8 of 16 were the same image. I also tried counting strongly changed pixels at
  native resolution; it did not separate the cases, because lossy re-encoding alone moves thousands of edge
  pixels. So **the perceptual numbers are a bracket, not a count**: *identical* is certain, *visually
  same* is a safe estimate, *ambiguous* is where a hash is not enough.
- **History.** `git log --since=2026-11-01 -- courses/*/assets`, `git diff-tree` per commit, and blob sizes
  from `git cat-file --batch-check` (uncompressed, an upper bound of new storage). All-time sizes come
  from every blob reachable from any ref under `courses/*/assets`; on-disk sizes from
  `%(objectsize:disk)`.
- **Cadence.** Courses added: first appearance of `courses/<id>/course.yml`. Languages: first appearance
  of `<lang>.md`.
- Run time: about 9 minutes of decoding on the Raspberry Pi, sequential, `nice`d, cached afterwards.

## Measurements

### Inventory of `courses/*/assets` (all courses)

| kind | files | bytes | unique blobs | unique bytes |
|---|---|---|---|---|
| image (`.webp`, 2 `.svg`) | 36,346 | 1.68 GB | 23,470 | 1.21 GB |
| source (`.pptx`, inside language folders) | 432 | 10.48 GB | 432 | 10.48 GB |
| other (`.pdf`, `.sh`, `.yml`) | 8 | 0.37 MB | 8 | 0.37 MB |
| **all** | **36,786** | **12.16 GB** | **23,910** | **11.68 GB** |

Of the images, 36,151 sit in language folders (1.67 GB) and 195 at the root or in other folders such as
`thumbnail.webp` (17 MB). Exact duplicates are 0.48 GB of working-tree bytes that git stores once.
The `.pptx` files come from 18 courses (for example `btc102`: 29 files, 1.19 GB; `eco203`: 28 files, 1.81 GB).

### Per course (images in language folders)

| course | langs | en images | files | bytes | unique blobs | unique bytes | non-en byte-identical to en | pptx (files / bytes) |
|---|---|---|---|---|---|---|---|---|
| biz101 | 26 | 31 | 806 | 23.59 MB | 382 | 10.42 MB | 280 / 775 | - |
| btc101 | 29 | 89 | 2,581 | 99.27 MB | 1,317 | 55.98 MB | 738 / 2,492 | 29 / 150.78 MB |
| btc102 | 29 | 102 | 2,958 | 118.33 MB | 2,295 | 98.20 MB | 479 / 2,856 | 29 / 1.19 GB |
| btc202 | 1 | 0 | 107 | 3.73 MB | 107 | 3.73 MB | 0 / 107 | - |
| btc204 | 29 | 249 | 7,221 | 211.43 MB | 2,637 | 84.46 MB | 2,831 / 6,972 | 29 / 591.79 MB |
| btc303 | 28 | 21 | 588 | 42.65 MB | 340 | 14.83 MB | 225 / 567 | 27 / 794.05 MB |
| btc304 | 29 | 63 | 1,827 | 97.36 MB | 1,204 | 75.26 MB | 403 / 1,764 | 29 / 788.64 MB |
| eco201 | 28 | 23 | 643 | 31.89 MB | 570 | 29.71 MB | 0 / 620 | 28 / 640.34 MB |
| eco203 | 29 | 125 | 3,625 | 199.46 MB | 2,922 | 166.25 MB | 57 / 3,500 | 28 / 1.81 GB |
| eco204 | 29 | 74 | 2,146 | 130.93 MB | 1,899 | 115.58 MB | 50 / 2,072 | 29 / 808.76 MB |
| his201 | 29 | 70 | 2,030 | 72.25 MB | 610 | 23.63 MB | 643 / 1,960 | 29 / 73.55 MB |
| his204 | 29 | 95 | 2,797 | 196.30 MB | 2,483 | 174.42 MB | 0 / 2,702 | 28 / 324.97 MB |
| his205 | 28 | 47 | 1,316 | 89.56 MB | 1,150 | 77.51 MB | 0 / 1,269 | 28 / 1.04 GB |
| lnp202 | 1 | 0 | 102 | 2.81 MB | 102 | 2.81 MB | 0 / 102 | - |
| min101 | 1 | 0 | 51 | 1.68 MB | 50 | 1.67 MB | 0 / 51 | - |
| net302 | 29 | 35 | 1,015 | 26.18 MB | 726 | 19.19 MB | 262 / 980 | 30 / 19.97 MB |
| phi101 | 28 | 102 | 2,856 | 153.70 MB | 1,865 | 107.32 MB | 48 / 2,754 | 28 / 1.52 GB |
| phi305 | 29 | 56 | 1,624 | 116.97 MB | 1,189 | 90.28 MB | 75 / 1,568 | 29 / 517.69 MB |
| scu101 | 29 | 21 | 607 | 12.82 MB | 218 | 5.08 MB | 347 / 586 | 29 / 67.90 MB |
| scu202 | 1 | 0 | 274 | 9.48 MB | 273 | 9.45 MB | 0 / 274 | - |
| soc104 | 2 | 129 | 154 | 4.98 MB | 152 | 4.96 MB | 0 / 25 | - |
| 13 other courses (an `en/` folder only) | 1 | 3-115 | 3-115 | 0.01-3.4 MB | = files | = bytes | 0 / 0 | 3 of them: 1 file each |
| **total (34 courses)** | | 2,155 | **36,151** | **1.67 GB** | **23,285** | **1.19 GB** | **6,438 / 33,996 (18.9 %)** | **432 / 10.48 GB** |

Reading it: only 16 courses carry real translated image sets (26 to 29 languages); 13 are English only. Translation coverage is
not complete: a non-en language holds on average 0.56 of the `en/` image set. Four courses
(`btc202`, `lnp202`, `min101`, `scu202`) have 100 to 274 images in a language folder (`fr`) and none in `en/`.
Scheme A's promise ("one language = one complete list") is therefore already only partly kept today.

### Non-en copies compared with `en/` (all 33,996 copies)

| class | copies | % of copies | bytes | % of bytes |
|---|---|---|---|---|
| byte-identical to `en/` | 6,438 | 18.9 | 193.38 MB | 12.1 |
| visually same (re-encoded) | 13,548 | 39.9 | 660.94 MB | 41.5 |
| ambiguous (small differences, often a translated caption) | 6,947 | 20.4 | 370.74 MB | 23.3 |
| different (translated, redrawn, other aspect ratio) | 6,486 | 19.1 | 347.21 MB | 21.8 |
| no `en/` image of that name | 577 | 1.7 | 20.59 MB | 1.3 |
| **all non-en copies** | **33,996** | 100 | **1.59 GB** | 100 |

Safe estimate of what a fallback could remove: identical + visually same = 19,986 copies, 0.85 GB
(53.6 % of the non-en bytes). Upper bound including the ambiguous class: 26,933 copies, 1.23 GB (77 %).
Of the 13,548 "visually same" copies, 4,459 have a different pixel size than the `en/` image (recent resizing
commits such as the one of 3 December probably explain part of it), so even those are not byte-compatible with a shared file.

The work-in-progress `docs/how-to-translate-image.md` already proposes an `assets/notext/` folder for
images that need no translation. No file in the repository uses it today (0 files), so B would be new, not a
formalisation of current practice.

Per course, the share of non-en copies that are identical or visually same ranges from 0 % to 83 %:
`phi101` 83 %, `his201` 79 %, `btc304` 77 %, `his205` 74 %, `scu101` 74 %, `btc204` 73 %, `eco203` 69 %,
`biz101` 64 %, `btc101` 63 %, `phi305` 62 %, `eco204` 57 %, `btc303` 48 %, `eco201` 43 %, `net302` 37 %,
`btc102` 28 %, `soc104` 4 %, `his204` 0 %. By language it ranges from 40 % (`fr`, which also holds the 577
images without an `en/` twin) and 45 % (`si`) to 66 % (`nb-NO`), with most languages between 50 and 65 %.
The newest languages (`ro`, `si`, `th`) have almost no byte-identical copies (1, 27, 27) but as many
visually-same ones as the others: they were probably produced by a different pipeline, so byte equality alone
would have missed them.

Cut quality (same aspect ratio, non-identical pairs), by worst-block difference: 0-1: 6,359; 1-2: 4,098;
2-3: 3,400; 3-6: 4,273; 6-10: 2,365; 10-20: 2,419; 20-50: 652; over 50: 221. The distribution is
continuous, with no gap between "re-encoded" and "translated". That is why the ambiguous class exists.

### Git history cost

| | image blobs | pptx blobs | total |
|---|---|---|---|
| all-time unique (uncompressed) | 7.95 GB | 14.30 GB | 22.25 GB |
| still in HEAD | 1.21 GB | 10.48 GB | 11.68 GB |
| history overhead | 6.75 GB | 3.82 GB | 10.57 GB |
| on disk in the pack | 7.70 GB (0.97 of raw) | 1.02 GB (0.07 of raw) | 8.72 GB |

`.git` is 11.2 GB (pack plus loose), so images are 69 % of it, `.pptx` 9 %, the rest (text, quizzes,
other trees) about 2.5 GB. The `.pptx` files are the same course slides in 29 languages and delta-compress
to 7 % of their size. The webp images do not (97 %), so every rewrite of an image is paid in full for ever.

Commits since 1 November 2026 touching `courses/*/assets`: 143, writing 29,285 distinct blobs,
2.16 GB of image blobs and 41 MB of `.pptx`. The largest:

| date | commit | what | files | image bytes |
|---|---|---|---|---|
| 2026-11-30 | `03f8984907` | eco203: drawn captions to title + XMP | 2,350 | 270.52 MB |
| 2026-11-30 | `e4fd743271` | eco204: same | 1,779 | 233.75 MB |
| 2026-11-30 | `11e1d50492` | his205: same | 1,184 | 220.81 MB |
| 2026-11-30 | `2bc3fc0f25` | phi101: same | 1,754 | 215.02 MB |
| 2026-11-30 | `2c7b2aa541` | phi305: same | 1,002 | 161.78 MB |
| 2026-11-30 | `8eae719471` | btc304: same | 1,138 | 156.16 MB |
| 2026-12-03 | `ce9ddc40f8` | eco203: fit copies in 1280x720 | 2,432 | 114.14 MB |

So the six caption commits of 30 November alone wrote 1.26 GB, and the window as a whole wrote about 1.3
times the 1.67 GB language image set. **One "redo all images" pass costs about 1.6 GB of permanent `.git`
growth under A** (1.67 GB x 0.97), about 0.8 GB under B if the safe 54 % could really be shared,
about 1.6 GB under C (the generated webp are committed too) and about 0.02 GB under D (sources only).
A full pass touches 36,151 files under A, about 18,000 under B (file counts use the byte share as an
approximation) and about 10,000 under B with the upper bound.

### Cadence from git history

- Courses added (`course.yml`): 2023: 6, 2024: 9, 2025: 30, 2026 so far: 7. 2025 was a bulk import.
- Language codes by year of first appearance: 2023: 7, 2024: 10, 2025: 14, 2026: 2 (33 in total).
- Re-encoding one webp (decode plus save at quality 80) takes 193 ms on this Pi, so regenerating all
  36,151 language images takes about 116 minutes, before any SVG rendering.

## Projection over three years

Assumptions (all can be changed on the command line of the script):

- N = 19.5 new courses a year (mean of 2024 and 2025), M = 3 new languages a year (2025 added 14 codes, 2026
  so far 2: 3 is a deliberate slowdown). A new course or language gets today's average size and coverage (0.56).
  This is a pessimistic input: many new courses start English-only.
- 1 or 2 full redo passes a year, each rewriting every committed blob of the scheme (restyle, template, size).
  The 143 commits since 1 November show this is not hypothetical.
- A, B: the per-language `.pptx` stay as the editable source. C, D replace them with SVG sources.
- B uses g = 0.54 of the non-en bytes shared (the safe estimate). B-hi uses g = 0.78 (upper bound, which would
  silently merge some translated captions).
- C and D: one source (SVG plus a strings file) costs **0.25 x** the `en/` webp it produces. This is an
  **assumption**: nothing in the repository measures it. C commits the generated webp too, D generates them at build time.
- `.git` grows by bytes written x pack ratio (0.97 for images, 0.07 for `.pptx`, 1.0 assumed for new SVG sources).
  Today's 11.2 GB is kept: history is never rewritten.
- "Full clone, on disk" = working tree plus `.git`. "Files touched" = files in a PR that redoes everything.

| redo passes / year | year | scheme | tree GB | `.git` GB | full clone on disk GB | files touched by one full redo |
|---|---|---|---|---|---|---|
| 0 (today) | 0 | A | 12.1 | 11.2 | 23.3 | 36,583 |
| | | B | 11.3 | 11.2 | 22.5 | 18,111 |
| | | B-hi | 10.9 | 11.2 | 22.1 | 10,095 |
| | | C | 1.7 | 11.2 | 12.9 | 38,306 |
| | | D | 0.0 | 11.2 | 11.2 | 3,141 |
| 1 | 1 | A | 21.0 | 16.1 | 37.2 | 63,023 |
| 1 | 1 | B | 19.5 | 14.4 | 33.9 | 31,027 |
| 1 | 1 | B-hi | 18.9 | 13.6 | 32.5 | 17,143 |
| 1 | 1 | C | 2.9 | 14.6 | 17.5 | 65,665 |
| 1 | 1 | D | 0.0 | 11.2 | 11.3 | 5,103 |
| 1 | 3 | A | 43.0 | 32.6 | 75.5 | 127,839 |
| 1 | 3 | B | 39.9 | 24.9 | 64.8 | 62,393 |
| 1 | 3 | B-hi | 38.6 | 21.6 | 60.2 | 33,992 |
| 1 | 3 | C | 5.9 | 25.9 | 31.8 | 132,171 |
| 1 | 3 | D | 0.0 | 11.3 | 11.4 | 9,378 |
| 2 | 3 | A | 43.0 | 48.0 | 91.0 | 127,839 |
| 2 | 3 | B | 39.9 | 34.9 | 74.8 | 62,393 |
| 2 | 3 | B-hi | 38.6 | 29.2 | 67.7 | 33,992 |
| 2 | 3 | C | 5.9 | 36.6 | 42.5 | 132,171 |
| 2 | 3 | D | 0.0 | 11.4 | 11.5 | 9,378 |

(The script prints years 1, 2 and 3 for every scheme and both pass counts. D's tree is 0.02 to 0.05 GB.
D's `.git` does not shrink: the 11.2 GB already written stays in history.)

What the projection says:

- **A against B.** At year 3 with one pass a year, B saves 3.1 GB of tree (7 %), 7.7 GB of `.git` (24 %) and
  half of the files in a full-redo PR. That is real, but the whole A column is dominated by two things B
  does not touch: the `.pptx` growth in the tree (they are 10.5 of A's 12.1 GB today) and the redo passes.
  With 2 passes a year A reaches 48 GB of `.git` at year 3.
- **The big lever is C or D**, not B: replacing per-language `.pptx` and per-language webp by one
  editable source per image collapses the tree (43 GB to 6 GB or less). But C keeps A's contract at the price
  of a generator, and its `.git` still grows as fast as A's with every full redo (25.9 against 32.6 GB), because
  it commits all webp. D stops the growth (11.3 GB at year 3) and gives up "the repository is the finished product".
- The projection is only as good as the 0.25 source ratio and the 0.56 coverage. If new courses stay English
  only, the whole table shrinks and the case for any change gets weaker.

## Simplicity cost

| | A: full copy per language (today) | B: text-free once in `en/` + fallback | C: SVG + strings, generated webp committed | D: like C, webp built at deploy time |
|---|---|---|---|---|
| What a consumer must know | `assets/<lang>/<n>.webp` exists for every `<n>` used by the text. Nothing else. | Look in `assets/<lang>/`, then in `assets/en/`; or a `notext/` folder; plus the list of exceptions. Export, deploy and fork scripts must all implement this lookup. | Same as A. The generator is an authoring concern only. | A build step must run before anything can be served, exported or checked. The repo alone is not a finished product. |
| Failure modes | Missing file (a checker lists it); stale translation (copy of an old en image). | Wrong fallback: a translated image is missing and English shows silently; an image becomes text-bearing later and nobody adds the exception; a language folder no longer lists what it shows. 20 % of non-en bytes are ambiguous today. | Generator output differs between machines (fonts, library versions) and rewrites every webp; strings out of date relative to the SVG. | Build failure blocks a deploy; fonts for 30 scripts must exist on the builder; a fork cannot see the images without building. |
| To translate one image | Copy `en/<n>.webp`, edit it in the pptx or an image editor, export as `<lang>/<n>.webp`. | If the image has text: do as A, and register the exception. If not: nothing. Deciding which case it is falls on the translator. | Edit the strings for the language, run the generator, commit the webp. No image editor. | Edit the strings, commit. The image appears at build. |
| Check "is this language complete?" | Compare the file lists of two folders. | Needs the exception list and the fallback semantics. | As A, plus strings coverage. | Strings coverage only, plus a build. |
| Fork or export one language | Copy one folder. | Copy that folder and `en/` and the rule. | Copy one folder. | Run the build for that language. |

A is the only scheme where each of the five questions has a one-line answer. The weak point is the
translator workflow (an image editor and a pptx per language), which is what C and D fix, at a cost in tooling.

## When to revisit this decision

Re-run the script (below) and revisit if any of these holds:

- `.git` passes **20 GB** (today 11.2 GB), or the image share of `.git` passes **12 GB** (today 7.7 GB).
  At two passes a year A reaches about 30 GB around year 2, so this threshold would be hit within two years.
- More than **two full image redo passes a year** are really committed, measured as image blobs written in a
  year above 3 times the language image set (today the language set is 1.67 GB; the last 5 weeks wrote 2.16 GB).
- The language image set passes **5 GB** (today 1.67 GB) while the *audited* identical or visually-same share
  of non-en bytes stays above **50 %** (today 53.6 %, unaudited). Below 5 GB the saving of B does not
  justify its rule; above it, B or C starts to pay.
- Someone writes and keeps a tool that produces the translated image from strings (scheme C). Then C is a
  workflow improvement even with no size problem, because it removes the pptx per language.
- A fork, deploy or mirror complains about clone size: the per-language `.pptx` (10.5 GB in the tree) is the
  first suspect, before any image scheme.
- The translated-image completeness gap grows: today a non-en language holds 0.56 of the `en/` set.

Never adopt B from a hash alone: any "same as English" marker should be set by a person looking at the image.

## How to reproduce

```
python3 scripts/image_language_stats.py                  # inventory and per-course tables, a few seconds
python3 scripts/image_language_stats.py --perceptual     # step 3, about 9 minutes on a Raspberry Pi 5, cached
python3 scripts/image_language_stats.py --history --cadence --project
python3 scripts/image_language_stats.py --all > report.md   # everything (history needs about 2 minutes)
```

Requirements: Python 3, `git`, Pillow (only for `--perceptual` and `--bench-encode`; without it the step is
skipped). The script is read-only, sequential, and needs no network. Options: `--sample 0.3` to decode only a
deterministic 30 % of the image names, `--cache FILE`, `--since DATE`, `--new-courses N`, `--new-langs M`,
`--redo-passes P ...`, `--source-ratio R`. Numbers move as the repository does: the figures here are for
commit `53ad46cdb9`; use `--rev` to measure another commit.
