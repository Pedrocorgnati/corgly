#!/usr/bin/env python3
"""PDF del libro italiano: lingua it e tag, senza modificare il generatore condiviso.

Il generatore di SystemForge avvolge le pagine in html lang=pt-BR. Qui si riusa
la stessa concatenazione e si sostituisce solo la lingua del documento esterno.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "layout" / "pages"
GENERATOR = Path(
    "/home/pedro/Repositórios/systemForge/ai-forge/tools/legacy-books-pdf-generator"
)
sys.path.insert(0, str(GENERATOR))

from generate import BOOK_CSS, build_document, load_weasyprint  # noqa: E402


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(
        "/home/pedro/Downloads/portoghese-brasiliano-per-italofoni.pdf"
    )
    pages = sorted(PAGES.glob("*.html"))
    if not pages:
        sys.exit("nessuna pagina in layout/pages")
    document = build_document([str(path) for path in pages])
    document = document.replace('<html lang="pt-BR">', '<html lang="it">', 1)
    document = document.replace(
        "<title>Livro restaurado</title>",
        "<title>Portoghese brasiliano per italofoni</title>\n"
        '  <meta name="author" content="Pedro Corgnati" />\n'
        '  <meta name="description" content="Portoghese brasiliano per chi parla italiano" />',
        1,
    )
    HTML, CSS = load_weasyprint()
    html = HTML(string=document, base_url=str(PAGES / "00.html"))
    styles = [CSS(filename=BOOK_CSS)]

    def set_lang(_doc, pdf):
        import pydyf
        pdf.catalog["Lang"] = pydyf.String("it")

    html.write_pdf(
        str(output), stylesheets=styles,
        pdf_tags=True, pdf_variant="pdf/ua-1", finisher=set_lang,
    )
    print("pdf_variant: pdf/ua-1")
    size = output.stat().st_size
    if size > 35_000_000:
        raise SystemExit("PDF oltre 35 MB: %d byte" % size)
    with output.open("rb") as handle:
        if handle.read(5) != b"%PDF-":
            raise SystemExit("file di uscita non PDF: %s" % output)
    print("scritto", output, "(%d byte)" % size)


if __name__ == "__main__":
    main()
