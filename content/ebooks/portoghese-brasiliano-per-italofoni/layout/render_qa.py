#!/usr/bin/env python3
"""Renderiza páginas e pranchas para inspeção visual do PDF italiano."""

import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
QA = ROOT / "layout" / "qa"


def run(args):
    subprocess.run(args, check=True)


def page_number(path):
    return int(re.search(r"(\d+)$", path.stem).group(1))


def image_pages(pdf):
    output = subprocess.check_output(["pdfimages", "-list", str(pdf)], text=True)
    return sorted({int(line.split()[0]) for line in output.splitlines()
                   if line.split() and line.split()[0].isdigit()})


def contacts(pages, output):
    output.mkdir(parents=True, exist_ok=True)
    for old in output.glob("sheet-*.png"):
        old.unlink()
    for sheet, start in enumerate(range(0, len(pages), 20)):
        chunk = pages[start:start + 20]
        canvas = Image.new("RGB", (5 * 331 + 54, 4 * 497 + 42), "white")
        for index, path in enumerate(chunk):
            with Image.open(path) as source:
                image = source.convert("RGB")
            x = 6 + (index % 5) * 337
            y = 6 + (index // 5) * 503
            canvas.paste(image, (x, y))
        canvas.save(output / ("sheet-%02d.png" % sheet), optimize=True)


def main():
    pdf = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "/home/pedro/Downloads/portoghese-brasiliano-per-italofoni.pdf")
    if not pdf.is_file():
        raise SystemExit("PDF mancante: %s" % pdf)
    low = QA / "pages-60"
    high = QA / "pages-110"
    low.mkdir(parents=True, exist_ok=True)
    high.mkdir(parents=True, exist_ok=True)
    for directory in (low, high):
        for old in directory.glob("page-*.png"):
            old.unlink()
    run(["pdftoppm", "-r", "60", "-png", str(pdf), str(low / "page")])
    pages = sorted(low.glob("page-*.png"), key=page_number)
    for number in image_pages(pdf):
        run(["pdftoppm", "-f", str(number), "-l", str(number), "-singlefile",
             "-r", "110", "-png", str(pdf), str(high / ("page-%03d" % number))])
    contacts(pages, QA / "contact")
    print("render_qa.py: %d páginas a 60 dpi, %d páginas com imagem a 110 dpi, %d pranchas" % (
        len(pages), len(list(high.glob("page-*.png"))), len(list((QA / "contact").glob("sheet-*.png")))))
    print("Inspecione as pranchas e as páginas a 110 dpi; a renderização não substitui a revisão visual.")


if __name__ == "__main__":
    main()
