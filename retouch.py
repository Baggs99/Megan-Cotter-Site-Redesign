"""Light AI retouching of Megan's campaign photos using Gemini's image model.

Reads GEMINI_API_KEY from .env, sends each original to gemini-2.5-flash-image
with a conservative "light touch-up" prompt, and writes the result to
Megans_Photos/touched_up/.
"""
import base64
import io
import json
import mimetypes
import os
import sys
import urllib.request

from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
ORIG_DIR = os.path.join(ROOT, "Megans_Photos", "originals")
OUT_DIR = os.path.join(ROOT, "Megans_Photos", "touched_up")
MODEL = "gemini-2.5-flash-image"
ENDPOINT = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"

PROMPT = (
    "Very lightly retouch this portrait photograph of a woman for a "
    "professional political campaign website. Make ONE minimal change: remove "
    "only the stray flyaway hairs that stick out from her hair's outline. "
    "Keep the hairstyle, volume, texture, and shape otherwise completely "
    "unchanged - do NOT smooth, restyle, slim, or over-groom the hair. "
    "CRITICAL: Do NOT touch, whiten, straighten, reshape, or 'perfect' her "
    "teeth. Leave her teeth, including the two front teeth, EXACTLY as they are "
    "in the original. "
    "Do NOT alter her facial features, identity, age, expression, smile, skin, "
    "body shape, clothing, lighting, or the background. Keep the exact same "
    "framing and aspect ratio, and keep the photo realistic and true to the "
    "original. Return only the edited photograph."
)


def load_key():
    with open(os.path.join(ROOT, ".env"), "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip()
    raise SystemExit("GEMINI_API_KEY not found in .env")


def retouch(api_key, src_path, dst_path, keep_res=False):
    mime = mimetypes.guess_type(src_path)[0] or "image/png"
    with open(src_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")

    body = {
        "contents": [
            {
                "parts": [
                    {"text": PROMPT},
                    {"inline_data": {"mime_type": mime, "data": b64}},
                ]
            }
        ],
    }

    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json", "x-goog-api-key": api_key},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    orig_size = Image.open(src_path).size

    parts = data["candidates"][0]["content"]["parts"]
    for part in parts:
        inline = part.get("inline_data") or part.get("inlineData")
        if inline and inline.get("data"):
            edited = Image.open(io.BytesIO(base64.b64decode(inline["data"]))).convert("RGB")
            # Resize back to the original resolution so we don't blow up file size,
            # unless keep_res is set (caller wants the model's native resolution).
            if not keep_res and edited.size != orig_size:
                edited = edited.resize(orig_size, Image.LANCZOS)
            edited.save(dst_path, "PNG")
            return True
    # No image returned -> surface any text the model sent back
    texts = [p.get("text", "") for p in parts if p.get("text")]
    print("  ! No image returned. Model said:", " ".join(texts)[:500])
    return False


def main():
    # CLI: optional "--keep-res" flag and optional substring filters to target
    # specific files (e.g. `python retouch.py --keep-res vertical`).
    args = sys.argv[1:]
    keep_res = "--keep-res" in args
    filters = [a.lower() for a in args if not a.startswith("--")]

    api_key = load_key()
    os.makedirs(OUT_DIR, exist_ok=True)
    originals = [f for f in os.listdir(ORIG_DIR) if f.lower().endswith((".png", ".jpg", ".jpeg"))]
    if filters:
        originals = [f for f in originals if any(flt in f.lower() for flt in filters)]
    if not originals:
        raise SystemExit("No matching originals found in " + ORIG_DIR)

    ok = 0
    for name in originals:
        src = os.path.join(ORIG_DIR, name)
        base, _ = os.path.splitext(name)
        dst = os.path.join(OUT_DIR, base + " (Retouched).png")
        print(f"Retouching: {name}" + (" [keep-res]" if keep_res else ""))
        try:
            if retouch(api_key, src, dst, keep_res=keep_res):
                print(f"  -> saved {os.path.relpath(dst, ROOT)}")
                ok += 1
        except urllib.error.HTTPError as e:
            print("  ! HTTP error", e.code, e.read().decode("utf-8", "ignore")[:500])
        except Exception as e:  # noqa: BLE001
            print("  ! Error:", repr(e))

    print(f"\nDone. {ok}/{len(originals)} photos retouched.")
    sys.exit(0 if ok == len(originals) else 1)


if __name__ == "__main__":
    main()
