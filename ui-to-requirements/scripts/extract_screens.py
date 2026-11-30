#!/usr/bin/env python3
"""Turn a screen recording, PDF or slide deck into a numbered set of screen images.

Usage:
  python extract_screens.py <input> <out_dir> [--fps 1] [--change 0.004] [--max 150]

  <input>  .mp4/.mov/.webm/.mkv/.avi (video), .pdf, or .pptx/.ppt/.key/.odp (deck)
  --fps    video only: frames sampled per second (default 1; use 2 for fast clicking)
  --change video only: share of the screen that must differ from the last kept frame for a
           frame to count as a new screen (default 0.004 = 0.4%; raise to drop cursor/clock
           flicker, lower to catch tiny changes such as a single error message)
  --max    cap on frames kept (evenly thinned if exceeded)
PDF pages and slides are never deduplicated, because each one was put there deliberately.

Writes <out_dir>/SCR-001.png ... plus <out_dir>/contact-sheet-<n>.png (labelled thumbnails)
and <out_dir>/manifest.json (file, source position, size). Requires ffmpeg (video),
pdftoppm (PDF) and LibreOffice (decks).
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw

VIDEO = {".mp4", ".mov", ".webm", ".mkv", ".avi", ".m4v"}
DECK = {".pptx", ".ppt", ".key", ".odp"}


def arg(name, default, cast):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


def signature(path, width=320):
    """Greyscale downscale used to compare frames; keeps enough detail to see an error line."""
    im = Image.open(path).convert("L")
    return im.resize((width, max(1, im.height * width // im.width)), Image.BILINEAR)


def changed_share(a, b, level=24):
    """Share of pixels whose grey value differs by more than `level` between two frames."""
    if a.size != b.size:
        return 1.0
    pa, pb = a.tobytes(), b.tobytes()
    return sum(1 for x, y in zip(pa, pb) if abs(x - y) > level) / len(pa)


def from_video(src, tmp, fps):
    pattern = os.path.join(tmp, "f%05d.png")
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", src, "-vf", f"fps={fps}", pattern],
                   check=True)
    files = sorted(f for f in os.listdir(tmp) if f.startswith("f"))
    return [(os.path.join(tmp, f), f"t={i / fps:.1f}s") for i, f in enumerate(files)]


def from_pdf(src, tmp):
    subprocess.run(["pdftoppm", "-r", "110", "-png", src, os.path.join(tmp, "p")], check=True)
    files = sorted(f for f in os.listdir(tmp) if f.startswith("p"))
    return [(os.path.join(tmp, f), f"page {i + 1}") for i, f in enumerate(files)]


def from_deck(src, tmp):
    office = shutil.which("soffice") or shutil.which("libreoffice")
    subprocess.run([office, "--headless", "--convert-to", "pdf", "--outdir", tmp, src],
                   check=True, capture_output=True)
    pdf = next(os.path.join(tmp, f) for f in os.listdir(tmp) if f.endswith(".pdf"))
    pages = from_pdf(pdf, tmp)
    return [(p, label.replace("page", "slide")) for p, label in pages]


def contact_sheets(items, out_dir, per_sheet=24, cols=4, thumb_w=360):
    sheets = []
    for s in range(0, len(items), per_sheet):
        chunk = items[s:s + per_sheet]
        thumbs = []
        for path, label in chunk:
            im = Image.open(path).convert("RGB")
            im.thumbnail((thumb_w, thumb_w))
            thumbs.append((im, label))
        cell_h = max(t.height for t, _ in thumbs) + 24
        rows = (len(thumbs) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * (thumb_w + 10) + 10, rows * (cell_h + 10) + 10), "white")
        d = ImageDraw.Draw(sheet)
        for i, (t, label) in enumerate(thumbs):
            x = 10 + (i % cols) * (thumb_w + 10)
            y = 10 + (i // cols) * (cell_h + 10)
            sheet.paste(t, (x, y + 22))
            d.text((x, y + 4), label, fill="black")
        name = os.path.join(out_dir, f"contact-sheet-{s // per_sheet + 1}.png")
        sheet.save(name)
        sheets.append(name)
    return sheets


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    src, out_dir = sys.argv[1], sys.argv[2]
    fps, change, cap = arg("--fps", 1.0, float), arg("--change", 0.004, float), arg("--max", 150, int)
    ext = os.path.splitext(src)[1].lower()
    os.makedirs(out_dir, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        if ext in VIDEO:
            frames = from_video(src, tmp, fps)
        elif ext == ".pdf":
            frames = from_pdf(src, tmp)
        elif ext in DECK:
            frames = from_deck(src, tmp)
        else:
            sys.exit(f"Unsupported input type: {ext}")

        kept, last = [], None
        for path, pos in frames:
            sig = signature(path)
            if ext in VIDEO and last is not None and changed_share(sig, last) < change:
                continue
            last = sig
            kept.append((path, pos))
        if len(kept) > cap:
            step = len(kept) / cap
            kept = [kept[int(i * step)] for i in range(cap)]

        manifest, labelled = [], []
        for i, (path, pos) in enumerate(kept, 1):
            name = f"SCR-{i:03d}.png"
            dest = os.path.join(out_dir, name)
            shutil.copy(path, dest)
            w, h = Image.open(dest).size
            manifest.append({"file": name, "source": pos, "width": w, "height": h})
            labelled.append((dest, f"SCR-{i:03d}  {pos}"))
        sheets = contact_sheets(labelled, out_dir) if labelled else []

    json.dump({"input": os.path.abspath(src), "extracted": len(frames), "kept": len(manifest),
               "screens": manifest, "contact_sheets": [os.path.basename(s) for s in sheets]},
              open(os.path.join(out_dir, "manifest.json"), "w"), indent=2)
    print(f"{len(frames)} candidate frames -> {len(manifest)} screens kept; "
          f"{len(sheets)} contact sheet(s) in {out_dir}")


if __name__ == "__main__":
    main()
