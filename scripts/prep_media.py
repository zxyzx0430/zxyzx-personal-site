#!/usr/bin/env python3
"""Media Sanitizer for Beginner Portfolios (scripts/prep_media.py).

Optimizes raw screenshots/photos into crisp WebP assets (< 200KB, max 1600px width)
and optionally wraps product screenshots in a clean minimalist browser frame.

Usage:
  python3 scripts/prep_media.py ./raw-shots --out ./assets/media --frame browser
  python3 scripts/prep_media.py ./raw-shots --out ./assets/media --frame clean
"""
import argparse
import json
import sys
from pathlib import Path

try:
    from PIL import Image, ImageDraw
except ImportError:
    print("Pillow is required. Install with: pip install pillow", file=sys.stderr)
    sys.exit(1)


def wrap_browser_frame(img: Image.Image) -> Image.Image:
    pad = 24
    bar_h = 34
    w, h = img.size
    canvas = Image.new("RGB", (w + pad * 2, h + pad * 2 + bar_h), (242, 242, 239))
    draw = ImageDraw.Draw(canvas)
    draw.rounded_rectangle(
        [pad - 1, pad - 1, pad + w + 1, pad + bar_h + h + 1],
        radius=12,
        fill=(255, 255, 255),
        outline=(212, 212, 208),
        width=1,
    )
    draw.rectangle([pad, pad, pad + w, pad + bar_h], fill=(248, 248, 246))
    draw.line([(pad, pad + bar_h), (pad + w, pad + bar_h)], fill=(224, 224, 220), width=1)
    for idx, color in enumerate([(239, 98, 86), (245, 190, 79), (97, 197, 84)]):
        cx = pad + 18 + idx * 18
        cy = pad + bar_h // 2
        draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=color)
    canvas.paste(img, (pad, pad + bar_h))
    return canvas


def wrap_clean_frame(img: Image.Image) -> Image.Image:
    pad = 24
    w, h = img.size
    canvas = Image.new("RGB", (w + pad * 2, h + pad * 2), (246, 246, 244))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([pad - 1, pad - 1, pad + w + 1, pad + h + 1], outline=(216, 216, 212), width=1)
    canvas.paste(img, (pad, pad))
    return canvas


def process_image(src: Path, dst: Path, max_w: int, frame: str, max_kb: int) -> dict:
    img = Image.open(src).convert("RGB")
    if img.width > max_w:
        ratio = max_w / float(img.width)
        img = img.resize((max_w, int(img.height * ratio)), Image.Resampling.LANCZOS)

    if frame == "browser":
        img = wrap_browser_frame(img)
    elif frame == "clean":
        img = wrap_clean_frame(img)

    quality = 86
    while quality >= 55:
        img.save(dst, format="WEBP", quality=quality, method=6)
        if dst.stat().st_size <= max_kb * 1024:
            break
        quality -= 8

    return {
        "source": src.name,
        "output": dst.name,
        "dimensions": f"{img.width}x{img.height}",
        "sizeKB": round(dst.stat().st_size / 1024, 1),
        "quality": quality,
    }


def main():
    parser = argparse.ArgumentParser(description="Optimize raw portfolio screenshots into crisp WebP assets.")
    parser.add_argument("input", help="Input file or directory")
    parser.add_argument("--out", default="./media-out", help="Output directory")
    parser.add_argument("--max-width", type=int, default=1440, help="Max width in px")
    parser.add_argument("--max-kb", type=int, default=200, help="Target max file size in KB")
    parser.add_argument("--frame", choices=["none", "clean", "browser"], default="none", help="Optional frame style")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.out)
    is_single_file_out = in_path.is_file() and out_path.suffix.lower() == ".webp"
    if is_single_file_out:
        out_path.parent.mkdir(parents=True, exist_ok=True)
    else:
        out_path.mkdir(parents=True, exist_ok=True)

    exts = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}
    files = [in_path] if in_path.is_file() else [f for f in sorted(in_path.iterdir()) if f.suffix.lower() in exts]
    results = []
    for f in files:
        dst = out_path if is_single_file_out else out_path / (f.stem + ".webp")
        results.append(process_image(f, dst, args.max_width, args.frame, args.max_kb))

    print(json.dumps({"count": len(results), "files": results}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
