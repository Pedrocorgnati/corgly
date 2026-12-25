#!/usr/bin/env python3
"""Junta las páginas de layout/pages/ y escribe el PDF marcado.

No usa el generador compartido: ese envuelve el libro con lang=pt-BR.
Este script mantiene html lang=es, incrusta los metadatos de cada página
y pide a WeasyPrint un PDF con etiquetas (pdf/ua-1 si la variante acepta
el documento; si no, pdf con --equivalente pdf_tags).
"""

import re
import sys
from pathlib import Path

from weasyprint import HTML


LIBRO = Path(__file__).resolve().parent.parent
PAGINAS = LIBRO / "layout" / "pages"
SALIDA = LIBRO / "dist" / "portugues-brasileno-para-hispanohablantes.pdf"


def fallar(mensaje):
    print("render_pdf.py: error: %s" % mensaje, file=sys.stderr)
    sys.exit(1)


def cuerpo_de(html):
    marca = '<div class="ebook-page'
    inicio = html.find(marca)
    cierre = html.find(">", inicio)
    cola = "</div>\n</div>\n</body>"
    fin = html.rfind(cola)
    if inicio < 0 or cierre < 0 or fin < cierre:
        fallar("no se encontró el cuerpo de una página")
    clase = re.search(r'class="([^"]+)"', html[inicio:cierre + 1]).group(1)
    return clase, html[cierre + 1:fin].strip()


def css_de(html):
    coincidencia = re.search(r"<style>\n(.*)\n</style>", html, flags=re.DOTALL)
    if not coincidencia:
        fallar("la primera página no trae <style>")
    return coincidencia.group(1)


def documento():
    archivos = sorted(p for p in PAGINAS.glob("*.html") if not p.name.startswith("_"))
    if len(archivos) < 13:
        fallar("faltan páginas compuestas en layout/pages/ (%d)" % len(archivos))
    primera = archivos[0].read_text(encoding="utf-8")
    css = css_de(primera)
    bloques = []
    for ruta in archivos:
        clase, interior = cuerpo_de(ruta.read_text(encoding="utf-8"))
        bloques.append('<div class="%s">\n%s\n</div>' % (clase, interior))
    return (
        "<!DOCTYPE html>\n"
        '<html lang="es">\n'
        "<head>\n"
        '<meta charset="utf-8" />\n'
        "<title>Portugués de Brasil para hispanohablantes: "
        "lo que ya sabes y lo que cambia</title>\n"
        '<meta name="author" content="Pedro Corgnati" />\n'
        '<meta name="description" content="Manual contrastivo de portugués de Brasil '
        'para hispanohablantes: lo que ya sabes y lo que cambia." />\n'
        '<meta name="keywords" content="portugués de Brasil, español, pronunciación, '
        'falsos amigos" />\n'
        '<meta name="dcterms.language" content="es" />\n'
        '<meta name="dcterms.rights" content="© 2026 Pedro Corgnati. '
        'Edición 1.1, octubre de 2026." />\n'
        "<style>\n%s\n</style>\n"
        "</head>\n<body>\n%s\n</body>\n</html>\n"
    ) % (css, "\n".join(bloques))


def main():
    if not PAGINAS.is_dir():
        fallar("falta layout/pages/; corre compose_pages.py antes")
    html = documento()
    destino_html = PAGINAS / "_book.html"
    destino_html.write_text(html, encoding="utf-8")
    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    documento_html = HTML(filename=str(destino_html))
    opciones = dict(
        pdf_tags=True,
        custom_metadata=True,
        optimize_images=True,
    )
    try:
        documento_html.write_pdf(str(SALIDA), pdf_variant="pdf/ua-1", **opciones)
        print("render_pdf.py: PDF/UA-1 escrito en %s" % SALIDA)
    except Exception as exc:  # noqa: BLE001 — la variante puede rechazar el libro
        print("render_pdf.py: pdf/ua-1 no aceptó el documento: %s" % exc,
              file=sys.stderr)
        documento_html.write_pdf(str(SALIDA), **opciones)
        print("render_pdf.py: PDF etiquetado (sin variante UA) escrito en %s" % SALIDA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
