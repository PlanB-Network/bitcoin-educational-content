#!/usr/bin/env python3
"""
image_language_stats.py - measure how course images are stored per language.

Read-only. It never writes inside the repository and never changes git state.
Everything is computed from the git object database of a revision (default
HEAD), so the result does not depend on the state of your working tree.

Question it answers (see docs/images_per_language.md):
    Should every language keep a FULL copy of every image
    (courses/<id>/assets/<lang>/<name>), or should language-independent images
    live once, with a fallback to English?

What it prints (Markdown tables, ready to paste into the doc):
    1. inventory   files, bytes, unique blobs, per kind (image / pptx source / other)
    2. per course  image files, bytes, unique blobs, copies identical to en/
    3. perceptual  every non-en webp compared with the en/ webp of the same
                   name: identical bytes / visually same / different
    4. history     bytes written by asset commits in a date window, and the
                   all-time unique asset bytes versus what HEAD still holds
    5. cadence     courses and languages added per year (from git history)
    6. projection  3-year size for schemes A, B, C, D (see the doc)

Usage:
    python3 scripts/image_language_stats.py                 # steps 1-2
    python3 scripts/image_language_stats.py --perceptual    # + step 3 (slow, cached)
    python3 scripts/image_language_stats.py --history --cadence --project
    python3 scripts/image_language_stats.py --all           # everything

Options:
    --rev REV          git revision to inspect (default HEAD)
    --sample FRAC      step 3 only: compare a deterministic FRAC of the image
                       names (hash of course+name), e.g. 0.3
    --cache FILE       JSON cache of step 3 results (default
                       $TMPDIR/image_language_cache.json); delete it to recompute
    --since DATE       step 4 window start (default 2026-11-01)
    --new-courses N    step 6: new courses per year (default: measured, 2024-2025 average)
    --new-langs M      step 6: new languages per year (default 3)
    --redo-passes P..  step 6: full redo passes per year to tabulate (default 1 2)
    --source-ratio R   step 6: size of one editable source (SVG + strings) as a
                       fraction of the en webp it produces (default 0.25: an
                       ASSUMPTION, nothing in the repo measures it)

Requirements: Python 3, git on PATH, Pillow (only for --perceptual and
--bench-encode). No network, no pip. Sequential and single-threaded on purpose:
it is meant to run on a small machine (Raspberry Pi) without hurting it.

Perceptual method, per (non-en webp, en webp of the same name):
    - same bytes (same git blob)                          -> "identical"
    - otherwise decode both (alpha flattened on white), grayscale, and compute
        aspect_ok   aspect ratio equal within 2 % (pixel size may differ: the
                    thumbnails are normalised to 64x64 first)
        dhash       Hamming distance of a 16x16 dHash (256 bits)
        mad         mean absolute difference of 64x64 thumbnails (0..255)
        maxblk      the largest mean absolute difference over the 64 blocks
                    (8x8 px each) of that thumbnail: a translated caption in one
                    corner moves maxblk even when the whole image barely moves
    - "visually same" = aspect_ok and dhash<=DH_MAX and mad<=MAD_MAX and
      maxblk<=BLK_MAX (constants below); everything else is "different"
      (translated, redrawn, other size, or other content).
"""
import argparse
import collections
import io
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time

IMG_EXT = {".webp", ".png", ".jpg", ".jpeg", ".gif", ".svg"}
SRC_EXT = {".pptx", ".key", ".odp", ".psd", ".ai", ".fig"}
DH_MAX, MAD_MAX, BLK_MAX, AMB_MAX = 6, 1.5, 3.0, 10.0
GB = 1e9
ASSETS = ":(glob)courses/*/assets/**"


def git(*args, text=True):
    r = subprocess.run(("git",) + args, capture_output=True, check=True)
    return r.stdout.decode("utf-8", "replace") if text else r.stdout


def human(n):
    for u in ("B", "KB", "MB", "GB", "TB"):
        if abs(n) < 1000 or u == "TB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.2f} {u}"
        n /= 1000.0


def table(headers, rows):
    out = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


class Batch:
    """One long-lived `git cat-file --batch` process."""

    def __init__(self):
        self.p = subprocess.Popen(["git", "cat-file", "--batch"], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE)

    def get(self, sha):
        self.p.stdin.write(sha.encode() + b"\n")
        self.p.stdin.flush()
        size = int(self.p.stdout.readline().split()[2])
        data = self.p.stdout.read(size)
        self.p.stdout.read(1)
        return data

    def close(self):
        self.p.stdin.close()
        self.p.wait()


def blob_sizes(shas):
    shas = list(shas)
    if not shas:
        return {}
    out = subprocess.run(["git", "cat-file", "--batch-check"], input="\n".join(shas) + "\n",
                         capture_output=True, text=True).stdout.splitlines()
    return {s: int(l.split()[2]) for s, l in zip(shas, out) if not l.endswith("missing")}


# ---------------------------------------------------------------- inventory
def load_tree(rev):
    """-> (list of dicts for every file under courses/<id>/assets/, language codes)."""
    langs = {"en"}
    for line in git("ls-tree", "-r", "--name-only", rev, "courses").splitlines():
        parts = line.split("/")
        if len(parts) == 3 and parts[2].endswith(".md"):
            langs.add(parts[2][:-3])
    files = []
    raw = git("ls-tree", "-r", "-l", "-z", rev, "courses", text=False).decode("utf-8", "replace")
    for rec in raw.split("\0"):
        if not rec:
            continue
        meta, path = rec.split("\t", 1)
        mode, typ, sha, size = meta.split(None, 3)
        parts = path.split("/")
        if typ != "blob" or len(parts) < 4 or parts[2] != "assets":
            continue
        ext = os.path.splitext(path)[1].lower()
        kind = "image" if ext in IMG_EXT else "source" if ext in SRC_EXT else "other"
        lang = parts[3] if len(parts) >= 5 and parts[3] in langs else None
        files.append(dict(course=parts[1], path=path, sha=sha, size=int(size), kind=kind, lang=lang,
                          name="/".join(parts[4:]) if lang else "/".join(parts[3:]), ext=ext))
    return files, sorted(langs)


def inventory(files):
    print("## 1. Inventory of courses/*/assets\n")
    uniq = {f["sha"]: f["size"] for f in files}
    tot = sum(f["size"] for f in files)
    print(f"Total: {len(files)} files, {human(tot)}; {len(uniq)} unique blobs, {human(sum(uniq.values()))} "
          f"(exact duplicates are {human(tot - sum(uniq.values()))} of working-tree bytes; git stores them once).\n")
    rows = []
    for kind in ("image", "source", "other"):
        sel = [f for f in files if f["kind"] == kind]
        u = {f["sha"]: f["size"] for f in sel}
        rows.append((kind, ",".join(sorted({f["ext"] for f in sel})), len(sel),
                     human(sum(f["size"] for f in sel)), len(u), human(sum(u.values()))))
    print(table(["kind", "extensions", "files", "bytes", "unique blobs", "unique bytes"], rows))
    print()
    rows = []
    for place, sel in (("assets/<lang>/ (language folders)", [f for f in files if f["lang"]]),
                       ("assets/ root and other folders", [f for f in files if not f["lang"]])):
        for kind in ("image", "source", "other"):
            s = [f for f in sel if f["kind"] == kind]
            if s:
                rows.append((place, kind, len(s), human(sum(f["size"] for f in s))))
    print(table(["place", "kind", "files", "bytes"], rows))
    print()


def per_course(files):
    print("## 2. Per course (images inside language folders)\n")
    by = collections.defaultdict(list)
    for f in files:
        if f["lang"] and f["kind"] == "image":
            by[f["course"]].append(f)
    src = collections.defaultdict(lambda: [0, 0])
    for f in files:
        if f["kind"] == "source":
            src[f["course"]][0] += 1
            src[f["course"]][1] += f["size"]
    rows, tot = [], collections.Counter()
    for c in sorted(by):
        fl = by[c]
        en = {f["name"]: f["sha"] for f in fl if f["lang"] == "en"}
        non = [f for f in fl if f["lang"] != "en"]
        ident = sum(1 for f in non if en.get(f["name"]) == f["sha"])
        u = {f["sha"]: f["size"] for f in fl}
        nl = len({f["lang"] for f in fl})
        rows.append((c, nl, len(en), len(fl), human(sum(f["size"] for f in fl)), len(u),
                     human(sum(u.values())), f"{ident} / {len(non)}",
                     f"{src[c][0]} / {human(src[c][1])}" if src[c][0] else "-"))
        tot.update(dict(en=len(en), n=len(fl), b=sum(f["size"] for f in fl), id=ident, non=len(non)))
    allu = {f["sha"]: f["size"] for f in files if f["lang"] and f["kind"] == "image"}
    rows.append(("**total**", "", tot["en"], tot["n"], human(tot["b"]), len(allu), human(sum(allu.values())),
                 f"{tot['id']} / {tot['non']}",
                 f"{sum(v[0] for v in src.values())} / {human(sum(v[1] for v in src.values()))}"))
    print(table(["course", "langs", "en images", "files", "bytes", "unique blobs", "unique bytes",
                 "non-en copies byte-identical to en / non-en copies", "pptx sources (files / bytes)"], rows))
    print(f"\nByte-identical to en/: {tot['id']} of {tot['non']} non-en copies "
          f"({100.0 * tot['id'] / max(1, tot['non']):.1f} %).\n")


# --------------------------------------------------------------- perceptual
def features(data, Image):
    im = Image.open(io.BytesIO(data))
    im.load()
    size = im.size
    if im.mode in ("RGBA", "LA", "P", "PA"):
        im = im.convert("RGBA")
        bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
        bg.alpha_composite(im)
        im = bg
    g = im.convert("L")
    t = g.resize((64, 64), Image.BOX)
    px = list(g.resize((17, 16), Image.BOX).getdata())
    h = 0
    for y in range(16):
        for x in range(16):
            h = (h << 1) | (px[y * 17 + x] > px[y * 17 + x + 1])
    return size, h, list(t.getdata())


def compare(fa, fb):
    (sa, ha, ta), (sb, hb, tb) = fa, fb
    diffs = [abs(x - y) for x, y in zip(ta, tb)]
    mb = 0.0
    for by in range(8):
        for bx in range(8):
            s = sum(sum(diffs[y * 64 + bx * 8: y * 64 + bx * 8 + 8]) for y in range(by * 8, by * 8 + 8))
            mb = max(mb, s / 64.0)
    asp = abs(sa[0] / sa[1] - sb[0] / sb[1]) / (sa[0] / sa[1]) <= 0.02
    return [asp, sa == sb, bin(ha ^ hb).count("1"), round(sum(diffs) / len(diffs), 3), round(mb, 3)]


def classify(r):
    if r[4] in ("identical", "noen"):
        return r[4]
    asp, same_px, dh, mad, mb = r[5]
    if asp and dh <= DH_MAX and mad <= MAD_MAX and mb < BLK_MAX:
        return "visual"
    return "ambiguous" if (asp and mb < AMB_MAX) else "different"


def perceptual(files, args):
    try:
        from PIL import Image
    except ImportError:
        print("## 3. Perceptual identity\n\nPillow is not installed: step skipped.\n")
        return None
    Image.MAX_IMAGE_PIXELS = None
    try:
        cache = json.load(open(args.cache))
    except Exception:
        cache = {}
    by = collections.defaultdict(lambda: collections.defaultdict(dict))
    for f in files:
        if f["lang"] and f["kind"] == "image" and f["ext"] == ".webp":
            by[f["course"]][f["lang"]][f["name"]] = f
    b = Batch()
    t0, newc, res = time.time(), 0, []
    for c in sorted(by):
        en, enfeat = by[c].get("en", {}), {}
        for lang, d in sorted(by[c].items()):
            if lang == "en":
                continue
            for name, f in sorted(d.items()):
                if args.sample < 1.0 and random.Random(f"{c}/{name}").random() >= args.sample:
                    continue
                e = en.get(name)
                if e is None:
                    res.append((c, lang, name, f["size"], "noen", None))
                    continue
                if e["sha"] == f["sha"]:
                    res.append((c, lang, name, f["size"], "identical", None))
                    continue
                key = e["sha"][:16] + ":" + f["sha"][:16]
                m = cache.get(key)
                if m is None:
                    try:
                        if name not in enfeat:
                            enfeat[name] = features(b.get(e["sha"]), Image)
                        m = compare(enfeat[name], features(b.get(f["sha"]), Image))
                    except Exception:  # corrupt or unsupported file: counted as different
                        m = [False, False, 256, 255.0, 255.0]
                    cache[key] = m
                    newc += 1
                    if newc % 250 == 0:
                        json.dump(cache, open(args.cache, "w"))
                        print(f"  .. {newc} pairs decoded, {time.time() - t0:.0f}s", file=sys.stderr)
                res.append((c, lang, name, f["size"], "pair", m))
    json.dump(cache, open(args.cache, "w"))
    b.close()
    print("## 3. Perceptual identity of non-en images versus en/ (webp only)\n")
    print(f"Sample fraction: {args.sample}; pairs decoded this run: {newc} (others from cache); "
          f"'visual' = same aspect ratio (+-2 %), dHash<={DH_MAX} of 256 bits, mean diff<={MAD_MAX}, worst 8x8 block<{BLK_MAX:g}; "
          f"'ambiguous' = same aspect ratio, worst block {BLK_MAX:g} to {AMB_MAX:g}.\n")
    cnt = collections.defaultdict(lambda: [0, 0])
    pc = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    pl = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    for r in res:
        k = classify(r)
        for d in (cnt, pc[r[0]], pl[r[1]]):
            d = d[k] if d is not cnt else cnt[k]
            d[0] += 1
            d[1] += r[3]
    total, tb = sum(v[0] for v in cnt.values()), sum(v[1] for v in cnt.values())
    names = (("identical", "byte-identical to en"), ("visual", "visually same (re-encoded)"),
             ("ambiguous", "ambiguous (small differences: often a translated caption)"),
             ("different", "different (translated / redrawn / other aspect)"), ("noen", "no en image of that name"))
    print(table(["class", "copies", "% of copies", "bytes", "% of bytes"],
                [(n, cnt[k][0], f"{100.0 * cnt[k][0] / max(1, total):.1f}", human(cnt[k][1]),
                  f"{100.0 * cnt[k][1] / max(1, tb):.1f}") for k, n in names] +
                [("**all non-en copies**", total, "100", human(tb), "100")]))
    print()
    for title, grp in (("course", pc), ("language", pl)):
        rows = []
        for key in sorted(grp):
            g = grp[key]
            n = sum(v[0] for v in g.values())
            rows.append((key, n, g["identical"][0], g["visual"][0], g["ambiguous"][0], g["different"][0], g["noen"][0],
                         f"{100.0 * (g['identical'][0] + g['visual'][0]) / max(1, n):.0f}"))
        print(table([title, "non-en copies", "identical", "visual", "ambiguous", "different", "no en", "% same as en"], rows))
        print()
    bins = [0, 1, 2, 3, 6, 10, 20, 50, 1e9]
    h = collections.Counter()
    for r in res:
        if r[4] == "pair" and r[5][0]:
            for i in range(len(bins) - 1):
                if bins[i] <= r[5][4] < bins[i + 1]:
                    h[i] += 1
    print("Worst-block difference for same-aspect, non-identical pairs (how clean is the cut between "
          "'re-encoded' and 'translated'):\n")
    print(table(["worst 8x8 block diff", "pairs"],
                [(f"{bins[i]} to {bins[i + 1] if bins[i + 1] < 1e8 else 'max'}", h[i]) for i in range(len(bins) - 1)]))
    pairs = [r for r in res if r[4] == "pair"]
    print(f"\nNon-identical pairs: {len(pairs)}; same pixel size: {sum(1 for r in pairs if r[5][1])}; "
          f"same aspect ratio (+-2 %) but other pixel size: {sum(1 for r in pairs if r[5][0] and not r[5][1])}; "
          f"other aspect ratio (always 'different'): {sum(1 for r in pairs if not r[5][0])}. "
          f"Among 'visually same' copies, {sum(1 for r in pairs if classify(r) == 'visual' and not r[5][1])} "
          f"have another pixel size than the en image.\n")
    return res


# ------------------------------------------------------------------ history
def history(args):
    print("## 4. Git history cost\n")
    log = git("log", "--since=" + args.since, "--format=%H\t%h\t%ad\t%s", "--date=short", "--", ASSETS).splitlines()
    rows, allnew = [], {}
    for line in log:
        h, sh, date, subj = line.split("\t", 3)
        raw = git("diff-tree", "-r", "--no-commit-id", "--no-renames", "-z", "--root", h, "--", ASSETS,
                  text=False).decode("utf-8", "replace").split("\0")
        added, i = {}, 0
        while i + 1 < len(raw) and raw[i].startswith(":"):
            meta, path = raw[i].split(), raw[i + 1]
            i += 2
            if meta[4][0] in "AM":
                added[meta[3]] = os.path.splitext(path)[1].lower()
        sz = blob_sizes(added)
        img = [s for s, e in added.items() if e not in SRC_EXT]
        srcs = [s for s, e in added.items() if e in SRC_EXT]
        allnew.update({s: sz.get(s, 0) for s in added})
        rows.append((date, sh, subj[:58], len(added), len(img), sum(sz.get(s, 0) for s in img),
                     len(srcs), sum(sz.get(s, 0) for s in srcs)))
    ti, ts = sum(r[5] for r in rows), sum(r[7] for r in rows)
    print(f"Window: commits since {args.since} touching courses/*/assets: {len(rows)}; "
          f"{len(allnew)} distinct blobs written, {human(sum(allnew.values()))} uncompressed "
          f"(an upper bound of new storage: a blob equal to an older one costs nothing). "
          f"Image blobs {human(ti)}, pptx blobs {human(ts)}.\n")
    big = sorted(rows, key=lambda r: -(r[5] + r[7]))[:12]
    print(table(["date", "commit", "subject", "files written", "image blobs", "image bytes", "pptx blobs", "pptx bytes"],
                [(r[0], r[1], r[2], r[3], r[4], human(r[5]), r[6], human(r[7])) for r in big]))
    print()
    pairs = {}
    for l in git("rev-list", "--objects", "--all").splitlines():
        sp = l.split(" ", 1)
        if len(sp) == 2 and re.match(r"courses/[^/]+/assets/", sp[1]):
            pairs[sp[0]] = sp[1]
    sz = blob_sizes(pairs)
    is_src = lambda s: os.path.splitext(pairs[s])[1].lower() in SRC_EXT
    allimg = sum(v for s, v in sz.items() if not is_src(s))
    allsrc = sum(v for s, v in sz.items() if is_src(s))
    files, _ = load_tree(args.rev)
    hu = {f["sha"]: f for f in files}
    himg = sum(f["size"] for f in hu.values() if f["kind"] != "source")
    hsrc = sum(f["size"] for f in hu.values() if f["kind"] == "source")
    shas = list(pairs)
    out = subprocess.run(["git", "cat-file", "--batch-check=%(objectsize:disk)"], input="\n".join(shas) + "\n",
                         capture_output=True, text=True).stdout.splitlines()
    disk = {s_: int(d) for s_, d in zip(shas, out) if d.isdigit()}
    dimg = sum(v for s, v in disk.items() if not is_src(s))
    dsrc = sum(v for s, v in disk.items() if is_src(s))
    kv = {l.split(":")[0]: int(l.split(":")[1]) for l in git("count-objects", "-v").splitlines()}
    packb = (kv["size-pack"] + kv["size"]) * 1024
    print("All-time asset blobs (every blob reachable from any ref under courses/*/assets/):\n")
    print(table(["", "image blobs", "pptx blobs", "total"],
                [("all-time unique, uncompressed", human(allimg), human(allsrc), human(allimg + allsrc)),
                 ("still in HEAD", human(himg), human(hsrc), human(himg + hsrc)),
                 ("history overhead (all-time minus HEAD)", human(allimg - himg), human(allsrc - hsrc),
                  human(allimg + allsrc - himg - hsrc))]))
    print(f"\nLocal object store (`git count-objects -v`, pack + loose): {human(packb)}; "
          f"pack / all-time asset bytes = {packb / max(1, allimg + allsrc):.2f}; "
          f"pack / HEAD asset bytes = {packb / max(1, himg + hsrc):.2f}.\n"
          f"Disk bytes of those blobs inside the pack (delta + zlib, `%(objectsize:disk)`): images {human(dimg)} "
          f"({dimg / max(1, allimg):.2f} of their size), pptx {human(dsrc)} ({dsrc / max(1, allsrc):.2f}).\n")
    return dict(r_img=dimg / max(1, allimg), r_src=dsrc / max(1, allsrc), all_img=allimg, all_src=allsrc, head_img=himg, head_src=hsrc, pack=packb, win_img=ti, win_src=ts)


# ------------------------------------------------------------------ cadence
def cadence():
    print("## 5. Cadence from git history\n")
    ys = collections.Counter(git("log", "--diff-filter=A", "--format=%ad", "--date=format:%Y", "--",
                                 ":(glob)courses/*/course.yml").split())
    print("Courses added (first appearance of courses/<id>/course.yml), per year: " +
          ", ".join(f"{y}: {n}" for y, n in sorted(ys.items())) + "\n")
    first, d = {}, None
    for line in git("log", "--diff-filter=A", "--name-only", "--date=format:%Y-%m", "--format=@%ad", "--",
                    ":(glob)courses/*/*.md").splitlines():
        if line.startswith("@"):
            d = line[1:]
        elif line.strip():
            parts = line.split("/")
            code = parts[2][:-3] if len(parts) == 3 else ""
            if re.fullmatch(r"[a-z]{2,3}(-[A-Za-z]+)*", code) and code not in ("cz", "sp") and \
                    (code not in first or d < first[code]):
                first[code] = d
    yl = collections.Counter(v[:4] for v in first.values())
    print("Language codes by year of their first course file: " +
          ", ".join(f"{y}: {n}" for y, n in sorted(yl.items())) +
          f" (total {len(first)}; a code can exist as text before it has images)\n")
    return ys, yl


# --------------------------------------------------------------- projection
def project(files, args, hist, same_fracs, cad):
    print("## 6. Three-year projection\n")
    img = [f for f in files if f["lang"] and f["kind"] == "image"]
    src = [f for f in files if f["kind"] == "source"]
    C0 = len({f["course"] for f in img})
    en = [f for f in img if f["lang"] == "en"]
    non = [f for f in img if f["lang"] != "en"]
    L0 = len({f["lang"] for f in img})
    T0, en_b = sum(f["size"] for f in img), sum(f["size"] for f in en)
    non_b, S0 = T0 - en_b, sum(f["size"] for f in src)
    cov = (len(non) / max(1, len(en))) / max(1, L0 - 1)
    ys, _ = cad
    N = args.new_courses if args.new_courses is not None else (ys.get("2024", 0) + ys.get("2025", 0)) / 2.0
    M = args.new_langs if args.new_langs is not None else 3.0
    R = args.source_ratio
    pi, ps = hist["r_img"], hist["r_src"]
    g, g_hi = same_fracs
    fac = lambda L: (1 + (L - 1) * cov) / (1 + (L0 - 1) * cov)
    print("Assumptions (command-line overridable):\n")
    print(f"- today: {C0} courses with images, {L0} language folders, {len(img)} image files, {human(T0)} "
          f"(en {human(en_b)}, non-en {human(non_b)}); a non-en language holds {cov:.2f} of the en image set; "
          f"pptx sources {len(src)} files, {human(S0)}.")
    print(f"- new courses/year N = {N:g} (2024-2025 average from git); new languages/year M = {M:g}; "
          f"a new course or language gets today's average coverage and size.")
    print(f"- B stores once the non-en copies that are the same as en: g = {g:.2f} of non-en bytes (identical + "
          f"visually same, the safe estimate); B-hi uses g = {g_hi:.2f} (also counts the ambiguous class, "
          f"an upper bound that includes translated captions).")
    print(f"- editable source (SVG + strings) = {R:.2f} x the en webp it produces: an ASSUMPTION. "
          f"A and B keep today's per-language pptx as the source; C and D replace them with the SVG sources.")
    print(f"- a full redo pass rewrites every committed blob of the scheme (restyle, new template): worst case. "
          f"In A and B it also rewrites the pptx; in D only the sources. Sources are assumed to be as "
          f"incompressible as webp (pack ratio 1) in C and D.")
    print(f"- pack growth = bytes written x measured pack ratio (images {pi:.2f}, pptx {ps:.2f}); "
          f"today's pack ({human(hist['pack'])}) is kept as is, history is never rewritten.\n")

    def tree(sch, yr):
        """-> (image bytes, source bytes, image files, source files) of the scheme at year yr."""
        C, L = C0 + N * yr, L0 + M * yr
        k, kl = C / C0, (C / C0) * fac(L)
        en_y, non_y = en_b * k, non_b * kl
        n_en, n_non = len(en) * k, len(non) * kl
        if sch == "A":
            return en_y + non_y, S0 * kl, n_en + n_non, len(src) * kl
        if sch in "BH":
            gg = g if sch == "B" else g_hi
            return en_y + non_y * (1 - gg), S0 * kl, n_en + n_non * (1 - gg), len(src) * kl
        if sch == "C":
            return en_y + non_y, R * en_y, n_en + n_non, n_en
        return 0.0, R * en_y, 0.0, n_en + C * L   # D: sources + one strings file per course and language
    rows = []
    for P in args.redo_passes:
        for sch in "ABHCD":
            gitb = hist["pack"]
            prev = tree(sch, 0)
            for yr in (1, 2, 3):
                cur = tree(sch, yr)
                grown_i = max(0.0, cur[0] - prev[0]) + P * (cur[0] + prev[0]) / 2
                grown_s = max(0.0, cur[1] - prev[1]) + P * (cur[1] + prev[1]) / 2
                gitb += grown_i * pi + grown_s * (ps if sch in "ABH" else 1.0)
                prev = cur
                tb = cur[0] + cur[1]
                rows.append((P, yr, {"H": "B-hi"}.get(sch, sch), f"{tb / GB:.1f}", f"{gitb / GB:.1f}", f"{(gitb + tb) / GB:.1f}",
                             f"{cur[2] + cur[3]:.0f}"))
    print(table(["redo passes/yr", "year", "scheme", "tree GB", ".git GB", "full clone, on disk GB",
                 "files touched by one full redo"], rows))
    t0 = {s: tree(s, 0) for s in "ABHCD"}
    print("\nYear 0 trees (images + sources): " + "; ".join(
        f"{ {'H': 'B-hi'}.get(s, s)} {(t0[s][0] + t0[s][1]) / GB:.2f} GB ({t0[s][2] + t0[s][3]:.0f} files)" for s in "ABHCD") +
          f"; current .git {hist['pack'] / GB:.1f} GB.\n")


def bench_encode(files):
    try:
        from PIL import Image
    except ImportError:
        print("Pillow missing: --bench-encode skipped\n")
        return
    en = [f for f in files if f["lang"] == "en" and f["ext"] == ".webp"]
    random.Random(1).shuffle(en)
    b, t0, n = Batch(), time.time(), 0
    for f in en[:20]:
        im = Image.open(io.BytesIO(b.get(f["sha"])))
        im.load()
        im.save(io.BytesIO(), "WEBP", quality=80)
        n += 1
    b.close()
    dt = (time.time() - t0) / max(1, n)
    tot = len([f for f in files if f["kind"] == "image" and f["lang"]])
    print(f"Re-encode benchmark: {dt * 1000:.0f} ms per image (decode + webp q80) on this machine; {tot} language "
          f"images -> about {dt * tot / 60:.0f} min for one full regeneration (a lower bound: no SVG rendering).\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rev", default="HEAD")
    for o in ("perceptual", "history", "cadence", "project", "bench-encode", "all"):
        ap.add_argument("--" + o, action="store_true")
    ap.add_argument("--sample", type=float, default=1.0)
    ap.add_argument("--cache", default=os.path.join(tempfile.gettempdir(), "image_language_cache.json"))
    ap.add_argument("--since", default="2026-11-01")
    ap.add_argument("--new-courses", type=float, default=None)
    ap.add_argument("--new-langs", type=float, default=None)
    ap.add_argument("--redo-passes", type=float, nargs="+", default=[1, 2])
    ap.add_argument("--source-ratio", type=float, default=0.25)
    a = ap.parse_args()
    if a.all:
        a.perceptual = a.history = a.cadence = a.project = a.bench_encode = True
    files, _ = load_tree(a.rev)
    inventory(files)
    per_course(files)
    res = perceptual(files, a) if a.perceptual else None
    same = None
    if res:
        tot = sum(r[3] for r in res if r[4] != "noen")
        same = (sum(r[3] for r in res if classify(r) in ("identical", "visual")) / max(1, tot),
                sum(r[3] for r in res if classify(r) in ("identical", "visual", "ambiguous")) / max(1, tot))
    hist = history(a) if (a.history or a.project) else None
    cad = cadence() if (a.cadence or a.project) else None
    if a.bench_encode:
        bench_encode(files)
    if a.project:
        if same is None:
            print("Note: --project without --perceptual assumes g = 0 (no saving for scheme B).\n")
        project(files, a, hist, same or (0.0, 0.0), cad)


if __name__ == "__main__":
    main()
