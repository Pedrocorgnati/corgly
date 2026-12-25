#!/usr/bin/env python3
"""Valida il PDF finale con Poppler, Ghostscript e metadati."""

import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

from PIL import Image, ImageChops

ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
QA = ROOT / "layout" / "qa"


def normalize(value):
    return " ".join(value.split()).casefold()


def run(args):
    return subprocess.run(args, text=True, capture_output=True, check=True).stdout


def titles():
    chapters = sorted(MANUSCRIPT.glob("[0-9][0-9]-*.md"))

    def title(path):
        return next(line[2:].strip() for line in path.read_text(encoding="utf-8").splitlines()
                    if line.startswith("# "))

    result = [("Orientamento", title(MANUSCRIPT / "orientamento.md"))]
    result += [("Capitolo %s" % path.name[:2], title(path)) for path in chapters[:3]]
    result.append(("Modulo", title(MANUSCRIPT / "fondamenti.md")))
    result += [("Capitolo %s" % path.name[:2], title(path)) for path in chapters[3:]]
    result.append(("Consulta", title(MANUSCRIPT / "anexos.md")))
    return result


def image_rows(pdf):
    rows = []
    for line in run(["pdfimages", "-list", str(pdf)]).splitlines():
        parts = line.split()
        if not parts or not parts[0].isdigit():
            continue
        rows.append({
            "page": int(parts[0]), "type": parts[2],
            "width": int(parts[3]), "height": int(parts[4]),
        })
    return rows


def check_openers(pdf, pages, images, errors):
    openers = [row for row in images if row["type"] == "image"
               and row["width"] >= 1000 and abs(row["width"] / row["height"] - 2) < 0.015]
    openers.sort(key=lambda row: row["page"])
    expected = titles()
    if len(openers) != 19:
        errors.append("T4: aperture larghe 2:1: %d, attese 19" % len(openers))
    for index, (running, full_title) in enumerate(expected):
        if index >= len(openers):
            break
        page_number = openers[index]["page"]
        text = normalize(pages[page_number - 1])
        visible_title = re.sub(r"^\d+\.\s+", "", full_title)
        if normalize(visible_title) not in text:
            errors.append("T4: apertura %d a p. %d senza titolo '%s'" % (
                index + 1, page_number, visible_title))
        if normalize(running) not in text:
            errors.append("T4: apertura %d a p. %d senza header '%s'" % (
                index + 1, page_number, running))
    image_pages = {row["page"] for row in images}
    for number, page in enumerate(pages, 1):
        if number == 1 or number not in image_pages:
            continue
        lines = [line.strip() for line in page.splitlines() if line.strip()]
        meaningful = []
        for line in lines:
            if re.fullmatch(r"\d+", line):
                continue
            if re.match(r"Capitolo \d{2}\b", line, re.I):
                continue
            if normalize(line) in {"orientamento", "consulta"} or line.startswith("Modulo"):
                continue
            meaningful.append(line)
        if not meaningful:
            errors.append("T4: pagina solo immagine/header a p. %d" % number)


def check_outline(pdf, errors):
    output = run(["pdftohtml", "-xml", "-i", "-stdout", str(pdf)])
    root = ET.fromstring(output)
    labels = [item.text or "" for item in root.iter("item")]
    normalized = [normalize(label) for label in labels]
    for _running, full_title in titles():
        if normalize(full_title) not in normalized:
            errors.append("T9: bookmark mancante '%s'" % full_title)
    for label in labels:
        if re.match(r"(Capitolo \d{2}|Modulo ·|Consulta Consulta)", label):
            errors.append("T9: bookmark concatenato '%s'" % label)


def check_occupancy(pdf, page_count, errors, warnings):
    QA.mkdir(parents=True, exist_ok=True)
    allow_path = QA / "sparse-allowlist.json"
    allowed = {}
    if allow_path.is_file():
        data = json.loads(allow_path.read_text(encoding="utf-8"))
        allowed = {int(item["page"]): item["reason"] for item in data["pages"]}
    with tempfile.TemporaryDirectory(prefix="ebook-occupancy-") as temporary:
        prefix = str(Path(temporary) / "page")
        run(["pdftoppm", "-r", "60", "-png", str(pdf), prefix])
        rows = []
        for number in range(1, page_count + 1):
            path = Path("%s-%03d.png" % (prefix, number))
            if not path.is_file():
                path = Path("%s-%02d.png" % (prefix, number))
            with Image.open(path) as source:
                image = source.convert("RGB")
            scale = image.width / 140
            content = image.crop((round(18 * scale), round(18 * scale),
                                  round(122 * scale), round(192 * scale)))
            background = Image.new("RGB", content.size, (250, 249, 246))
            mask = ImageChops.difference(content, background).convert("L").point(
                lambda value: 255 if value > 14 else 0)
            occupied = []
            for y in range(mask.height):
                row = mask.crop((0, y, mask.width, y + 1))
                if row.histogram()[255] > mask.width * 0.005:
                    occupied.append(y)
            ratio = ((occupied[-1] - occupied[0] + 1) / mask.height) if occupied else 0
            reason = allowed.get(number, "")
            rows.append({"page": number, "occupancy": round(ratio, 4),
                         "allowed": "yes" if reason else "", "reason": reason})
            if ratio < 0.4 and not reason and number != 1:
                errors.append("T8: occupazione %.1f%% a p. %d senza eccezione registrata" % (
                    ratio * 100, number))
    with (QA / "occupancy.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["page", "occupancy", "allowed", "reason"])
        writer.writeheader()
        writer.writerows(rows)
    low = sum(row["occupancy"] < 0.4 for row in rows)
    warnings.append("pagine sotto 40%%: %d (eccezioni registrate: %d)" % (low, len(allowed)))


def main():
    pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "/home/pedro/Downloads/portoghese-brasiliano-per-italofoni.pdf")
    if not pdf.is_file():
        raise SystemExit("PDF mancante: %s" % pdf)
    errors = []
    warnings = []
    info = run(["pdfinfo", str(pdf)])
    fields = {}
    for line in info.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    page_count = int(fields["Pages"])
    if page_count > 139:
        errors.append("T8: %d pagine, massimo 139" % page_count)
    if page_count > 135:
        warnings.append("obiettivo 130–135 non raggiunto: %d pagine" % page_count)
    size = pdf.stat().st_size
    if size > 35_000_000:
        errors.append("T8: PDF oltre 35 MB: %d byte" % size)
    for key, expected in (("Title", "Portoghese brasiliano per italofoni"),
                          ("Author", "Pedro Corgnati"), ("Tagged", "yes")):
        if fields.get(key) != expected:
            errors.append("T9: %s = %r, atteso %r" % (key, fields.get(key), expected))
    raw = pdf.read_bytes()
    chunks = [raw]
    for match in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.S):
        try:
            chunks.append(zlib.decompress(match.group(1)))
        except zlib.error:
            pass
    pdf_objects = b"\n".join(chunks)
    for marker in (b"/Lang (it)", b"/StructTreeRoot", b"/Marked true"):
        if marker not in pdf_objects:
            errors.append("T9: catalogo senza %s" % marker.decode("ascii"))
    pages = run(["pdftotext", "-layout", str(pdf), "-"]).split("\f")
    if len(pages) < page_count:
        errors.append("T9: testo estratto incompleto")
    images = image_rows(pdf)
    check_openers(pdf, pages, images, errors)
    check_outline(pdf, errors)
    urls = run(["pdfinfo", "-url", str(pdf)])
    if "https://corgly.app" not in urls:
        errors.append("T9: link corgly.app assente")
    if "https://riviste.unimi.it/index.php/promoitals/article/view/13756" not in urls:
        errors.append("T9: URL F61 non aggiornato")
    xmp = run(["pdfinfo", "-meta", str(pdf)])
    if 'pdfuaid:part="1"' not in xmp:
        errors.append("T9: dichiarazione PDF/UA-1 assente nei metadati XMP")
    integrity = subprocess.run(
        ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=nullpage", str(pdf)],
        text=True, capture_output=True)
    if integrity.returncode:
        errors.append("Ghostscript: %s" % (integrity.stderr or integrity.stdout))
    check_occupancy(pdf, page_count, errors, warnings)
    if shutil.which("qpdf"):
        checked = subprocess.run(["qpdf", "--check", str(pdf)], text=True, capture_output=True)
        if checked.returncode:
            errors.append("qpdf: %s" % (checked.stderr or checked.stdout))
    else:
        warnings.append("qpdf non disponibile; usato Ghostscript nullpage, senza equivalenza dichiarata")
    for warning in warnings:
        print("validate_pdf.py: avviso:", warning)
    if errors:
        print("validate_pdf.py: %d errori" % len(errors))
        for item in dict.fromkeys(errors):
            print(" -", item)
        return 1
    print("validate_pdf.py: T4/T8/T9 ok; %d pagine; %d byte" % (page_count, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
