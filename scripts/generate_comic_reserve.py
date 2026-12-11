"""Generate candidate comic art and lossless-image PDF; never publish or send."""
import base64
import hashlib
import io
import json
import os
import re
import sys
import tempfile
from pathlib import Path

import img2pdf
import pikepdf
import requests
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
MODEL = "gpt-image-2.5-sunburst"
COUNTS = {"007": 2, "008": 3, "009": 4}
LIMIT = 5_000_000

def data_url(path):
    return {"image_url": "data:image/jpeg;base64," +
            base64.b64encode(path.read_bytes()).decode("ascii")}

def render(prompt, refs):
    body = {"model": MODEL, "images": [data_url(p) for p in refs],
            "prompt": prompt, "size": "1024x1536", "quality": "high",
            "output_format": "png", "n": 1}
    response = requests.post(
        "https://api.openai.com/v1/images/edits",
        headers={"Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
        json=body, timeout=(15, 600))
    if not response.ok:
        raise RuntimeError(f"Image API HTTP {response.status_code}; request ID "
                           f"{response.headers.get('x-request-id', 'unknown')}. "
                           "Check API access, credits and model availability.")
    raw = base64.b64decode(response.json()["data"][0]["b64_json"], validate=True)
    with Image.open(io.BytesIO(raw)) as im:
        im.load()
        if im.width >= im.height:
            raise ValueError("Expected portrait comic page")
        return ImageOps.exif_transpose(im).convert("L").convert("RGB")

def write_checked_pdf(pages, dest):
    dest.write_bytes(img2pdf.convert([str(p) for p in pages]))
    with pikepdf.Pdf.open(dest) as pdf:
        if len(pdf.pages) != len(pages):
            raise ValueError("Incorrect PDF page count")
        for p, page in zip(pages, pdf.pages):
            images = list(page.images.values())
            if len(images) != 1 or images[0].read_raw_bytes() != p.read_bytes():
                raise ValueError("PDF image is not byte-identical to source JPG")

def pack(images, dest):
    pages = [dest / f"{n}.jpg" for n in range(1, len(images)+1)]
    pdf = dest / "comic.pdf"
    for quality in (95, 92, 88, 85, 82, 78):
        for image, page in zip(images, pages):
            image.save(page, "JPEG", quality=quality, optimize=True, subsampling=0)
            with Image.open(page) as check:
                check.verify()
        write_checked_pdf(pages, pdf)
        total = sum(p.stat().st_size for p in [*pages, pdf])
        if total <= LIMIT:
            return pages, pdf, total
    raise ValueError("Cannot fit within 5 MB without further quality loss")

def main():
    if len(sys.argv) != 2 or sys.argv[1] not in {*COUNTS, "all"}:
        raise SystemExit("Specify 007, 008, 009 or all")
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("Missing repository Actions secret OPENAI_API_KEY")
    ids = list(COUNTS) if sys.argv[1] == "all" else [sys.argv[1]]
    refs = [ROOT / f"{n}.jpg" for n in (1, 2, 3)]
    for p in refs:
        with Image.open(p) as check:
            check.verify()
    for eid in ids:
        out = ROOT / "production-render" / eid
        if out.exists():
            raise SystemExit(f"{eid} already has candidate assets; refusing paid regeneration or overwrite")
    for eid in ids:
        storyboard = (ROOT / "production-queue" / f"{eid}.md").read_text(encoding="utf-8")
        sections = re.split(r"(?m)^## Strana (\d+)\b", storyboard)
        page_sections = {int(sections[n]): sections[n+1] for n in range(1, len(sections), 2)}
        if sorted(page_sections) != list(range(1, COUNTS[eid]+1)):
            raise ValueError(f"{eid}: page count mismatch")
        with tempfile.TemporaryDirectory() as work:
            temp = Path(work)
            images = []
            for n in range(1, COUNTS[eid]+1):
                prompt = (
                    "Create ONE entirely new complete portrait comic page for the Slovak "
                    "office satire Kancelárske príbehy. The first three attached pages "
                    "are approved character and art references only: preserve the identities, "
                    "faces, costumes, monochrome retro manga ink, linework and screentones, "
                    "but NEVER reuse their panels, story, wording or compositions. "
                    "If a fourth image is attached it is the immediately previous new page "
                    "for continuity. Use left-to-right reading order. Give speech balloons "
                    "enough space for correct Slovak diacritics. Reproduce the exact dialogue "
                    "and signs in the target section; do not print staging instructions. "
                    "Do not repeat exposition or artwork from previous pages. "
                    "Include only characters required for the scene. Maintain clean gutters. "
                    f"Draw only page {n} of {COUNTS[eid]}, numbered {n}. "
                    "Full episode context:\n" + storyboard +
                    "\nTARGET PAGE TO DRAW:\n" + page_sections[n]
                )
                attached = refs + ([temp / "previous.jpg"] if n > 1 else [])
                print(f"Generating episode {eid}, page {n}/{COUNTS[eid]}", flush=True)
                im = render(prompt, attached)
                images.append(im)
                im.save(temp / "previous.jpg", quality=95)
            candidate = temp / "candidate"
            candidate.mkdir()
            pages, pdf, total = pack(images, candidate)
            report = {"episode": eid, "page_count": len(pages),
                      "status": "art_generated_visual_review_pending",
                      "total_bytes": total,
                      "sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                 for p in [*pages, pdf]},
                      "visual_language_review": "PENDING; do not publish or email"}
            (candidate / "qa.json").write_text(json.dumps(report, indent=2)+"\n")
            out = ROOT / "production-render" / eid
            out.parent.mkdir(exist_ok=True)
            out.mkdir()
            for p in candidate.iterdir():
                (out / p.name).write_bytes(p.read_bytes())
            print(f"Candidate {eid} packed: {total} bytes. Visual review still required.")

if __name__ == "__main__":
    main()
