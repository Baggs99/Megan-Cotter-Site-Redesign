"""Stitch each original + retouched photo side by side for easy comparison."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
ORIG_DIR = os.path.join(ROOT, "Megans_Photos", "originals")
RETOUCH_DIR = os.path.join(ROOT, "Megans_Photos", "touched_up")
OUT_DIR = os.path.join(ROOT, "Megans_Photos", "stitched_comparison")

PANEL_H = 1100          # normalize both images to this height
GAP = 40               # gap between the two images
LABEL_H = 70           # label bar height
PAD = 40              # outer padding
BG = (245, 240, 232)   # cream to match the site
LABEL_BG = (26, 74, 46)  # forest green
LABEL_FG = (245, 240, 232)


def load_font(size):
    for name in ("seguisb.ttf", "segoeui.ttf", "arialbd.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def fit_height(img, h):
    if img.height == h:
        return img
    w = round(img.width * h / img.height)
    return img.resize((w, h), Image.LANCZOS)


def label_panel(width, text, font):
    bar = Image.new("RGB", (width, LABEL_H), LABEL_BG)
    d = ImageDraw.Draw(bar)
    tb = d.textbbox((0, 0), text, font=font)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    d.text(((width - tw) / 2, (LABEL_H - th) / 2 - tb[1]), text, fill=LABEL_FG, font=font)
    return bar


def stitch(orig_path, retouch_path, out_path):
    a = fit_height(Image.open(orig_path).convert("RGB"), PANEL_H)
    b = fit_height(Image.open(retouch_path).convert("RGB"), PANEL_H)

    font = load_font(34)
    inner_w = a.width + GAP + b.width
    canvas_w = inner_w + PAD * 2
    canvas_h = LABEL_H + 16 + PANEL_H + PAD * 2

    canvas = Image.new("RGB", (canvas_w, canvas_h), BG)

    # labels
    canvas.paste(label_panel(a.width, "BEFORE", font), (PAD, PAD))
    canvas.paste(label_panel(b.width, "AFTER", font), (PAD + a.width + GAP, PAD))

    # images
    y_img = PAD + LABEL_H + 16
    canvas.paste(a, (PAD, y_img))
    canvas.paste(b, (PAD + a.width + GAP, y_img))

    canvas.save(out_path, "PNG")
    return canvas.size


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    originals = sorted(f for f in os.listdir(ORIG_DIR) if f.lower().endswith((".png", ".jpg", ".jpeg")))
    count = 0
    for name in originals:
        base, _ = os.path.splitext(name)
        retouch = os.path.join(RETOUCH_DIR, base + " (Retouched).png")
        if not os.path.exists(retouch):
            print(f"  ! No retouched match for {name}, skipping")
            continue
        out = os.path.join(OUT_DIR, base + " (Comparison).png")
        size = stitch(os.path.join(ORIG_DIR, name), retouch, out)
        print(f"Stitched {name} -> {os.path.relpath(out, ROOT)}  {size[0]}x{size[1]}")
        count += 1
    print(f"\nDone. {count} comparison image(s) created.")


if __name__ == "__main__":
    main()
