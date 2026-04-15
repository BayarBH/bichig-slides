#!/usr/bin/env python3
"""
extract-pptx.py — Bichig Slides
Extracts text, notes, and images from a .pptx file for conversion to a Bichig slide deck.

Usage:
    python extract-pptx.py input.pptx [--output-dir ./extracted]

Requirements:
    pip install python-pptx pillow
"""

import sys
import json
import base64
import argparse
from pathlib import Path

try:
    from pptx import Presentation
    from pptx.util import Pt
    from PIL import Image
    import io
except ImportError:
    print("Missing dependencies. Run: pip install python-pptx pillow")
    sys.exit(1)


def extract_slide(slide, slide_index, output_dir):
    """Extract all content from a single slide."""
    result = {
        "index": slide_index + 1,
        "title": None,
        "body": [],
        "notes": None,
        "images": [],
    }

    # Extract text shapes
    for shape in slide.shapes:
        if not shape.has_text_frame:
            continue
        text = shape.text_frame.text.strip()
        if not text:
            continue

        # Heuristic: largest font size = title
        sizes = []
        for para in shape.text_frame.paragraphs:
            for run in para.runs:
                if run.font.size:
                    sizes.append(run.font.size)
        avg_size = sum(sizes) / len(sizes) if sizes else 0

        if result["title"] is None and avg_size >= Pt(20):
            result["title"] = text
        else:
            result["body"].append(text)

    # Extract speaker notes
    if slide.has_notes_slide:
        notes_text = slide.notes_slide.notes_text_frame.text.strip()
        if notes_text:
            result["notes"] = notes_text

    # Extract images
    img_dir = output_dir / "images"
    img_dir.mkdir(exist_ok=True)

    for shape in slide.shapes:
        if shape.shape_type == 13:  # MSO_SHAPE_TYPE.PICTURE
            image = shape.image
            ext = image.ext
            img_bytes = image.blob
            img_path = img_dir / f"slide{slide_index+1}_{shape.shape_id}.{ext}"
            img_path.write_bytes(img_bytes)

            # Also provide base64 for inline embedding
            b64 = base64.b64encode(img_bytes).decode()
            result["images"].append({
                "path": str(img_path),
                "base64": f"data:image/{ext};base64,{b64}",
                "ext": ext,
            })

    return result


def main():
    parser = argparse.ArgumentParser(description="Extract content from a .pptx file for Bichig Slides")
    parser.add_argument("input", help="Path to the .pptx file")
    parser.add_argument("--output-dir", default="./extracted", help="Output directory for images and JSON")
    args = parser.parse_args()

    pptx_path = Path(args.input)
    if not pptx_path.exists():
        print(f"File not found: {pptx_path}")
        sys.exit(1)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    prs = Presentation(pptx_path)
    slides_data = []

    print(f"Found {len(prs.slides)} slides in {pptx_path.name}\n")

    for i, slide in enumerate(prs.slides):
        data = extract_slide(slide, i, output_dir)
        slides_data.append(data)

        print(f"Slide {data['index']:02d}")
        print(f"  Title : {data['title'] or '(no title)'}")
        print(f"  Body  : {len(data['body'])} text block(s)")
        print(f"  Notes : {'yes' if data['notes'] else 'none'}")
        print(f"  Images: {len(data['images'])}")
        print()

    # Write JSON summary
    out_json = output_dir / "content.json"
    out_json.write_text(json.dumps(slides_data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Content written to {out_json}")
    print(f"Images saved to {output_dir / 'images'}")
    print()
    print("Pass this output to Claude and ask it to generate a Bichig slide deck.")


if __name__ == "__main__":
    main()
