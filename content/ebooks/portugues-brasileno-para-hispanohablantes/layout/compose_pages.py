#!/usr/bin/env python3
"""Compone las paginas del ebook a partir del manuscrito.

Lee el manuscrito de "Portugués de Brasil para hispanohablantes" y escribe una
pagina HTML autonoma por pagina de impresion en layout/pages/, mas
layout/manifest.json. render_pdf.py lee esas paginas y renderiza el PDF con
WeasyPrint; las paginas no se editan a mano.

Entradas (en el directorio del libro, es decir, el padre de layout/):
  manuscript/[0-9][0-9]-*.md   los diez capitulos, en orden de nombre
  manuscript/anexos.md         los anexos
  manuscript/creditos.md       creditos y avisos
  manuscript/images-plan.md    la tabla de imagenes (IMG00..IMG12)
  layout/ebook.css             el mobiliario de pagina, insertado en cada pagina
  illustrations/*              las escenas, diagramas y objetos del libro

Dependencias: biblioteca estandar de Python 3 y el paquete `markdown` (3.5).
Deterministico: las mismas entradas producen siempre los mismos bytes.
"""

import html
import json
import re
import sys
from pathlib import Path

try:
    import markdown
except ImportError:
    print("compose_pages.py: error: se requiere el paquete 'markdown' (3.5)",
          file=sys.stderr)
    sys.exit(1)


BOOK_ID = "portugues-brasileno-para-hispanohablantes"
BOOK_TITLE = ("Portugués de Brasil para hispanohablantes: "
              "lo que ya sabes y lo que cambia")
COVER_TITLE = "Portugués de Brasil para hispanohablantes"
COVER_SUBTITLE = "Lo que ya sabes y lo que cambia"
COVER_IMAGE_ID = "IMG00"
COVER_IMAGE_FILE = "img00-portada.jpg"

IMG_IDS = ["IMG%02d" % n for n in range(13)]

# Imagen -> capitulo que la lleva, en el orden en que aparecen las figuras.
# IMG00 va solo en la portada; los anexos no llevan imagen.
CHAPTER_IMAGES = {
    "00": ["IMG01"],
    "01": ["IMG02", "IMG03"],
    "02": ["IMG04", "IMG05"],
    "03": ["IMG06"],
    "04": ["IMG07"],
    "05": ["IMG08"],
    "06": ["IMG09"],
    "07": ["IMG10"],
    "08": ["IMG11"],
    "09": ["IMG12"],
}

MARKER_RE = re.compile(r"(?m)^<!--\s*figura:\s*((?:IMG\d\d)|(?:V[0-9]+-\d+))\s*-->\s*$")
SLOT_RE = re.compile(r"<p>FIGURASLOT((?:IMG\d\d)|(?:V[0-9]+-\d+))</p>")


def fallo(mensaje):
    print("compose_pages.py: error: %s" % mensaje, file=sys.stderr)
    sys.exit(1)


def raiz_del_libro():
    return Path(__file__).resolve().parent.parent


def rel(root, ruta):
    return str(ruta.relative_to(root))


def leer_texto(root, ruta):
    try:
        return ruta.read_text(encoding="utf-8")
    except OSError as exc:
        fallo("no se puede leer %s: %s" % (rel(root, ruta), exc))


def escribir_texto(root, ruta, texto):
    try:
        with open(ruta, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(texto)
    except OSError as exc:
        fallo("no se puede escribir %s: %s" % (rel(root, ruta), exc))


def recolectar_capitulos(root):
    """Devuelve los diez archivos de capitulo ordenados por nombre."""
    manuscrito = root / "manuscript"
    if not manuscrito.is_dir():
        fallo("falta el directorio manuscript/")
    capitulos = sorted(manuscrito.glob("[0-9][0-9]-*.md"))
    if len(capitulos) != 10:
        fallo("se esperaban exactamente 10 archivos de capitulo que coincidan "
              "con manuscript/[0-9][0-9]-*.md, se encontraron %d" % len(capitulos))
    for numero, ruta in enumerate(capitulos):
        if ruta.name[:2] != "%02d" % numero:
            fallo("los archivos de capitulo deben estar numerados 00..09 en orden, "
                  "se encontro %s" % rel(root, ruta))
    return capitulos


def parsear_plan_imagenes(texto):
    """Convierte la tabla markdown de images-plan.md en {id: entrada}."""
    plan = {}
    for linea in texto.splitlines():
        if not (linea.startswith("| IMG") or linea.startswith("| V")):
            continue
        celdas = [celda.strip() for celda in linea.split("|")]
        if len(celdas) != 7 or celdas[0] != "" or celdas[-1] != "":
            fallo("manuscript/images-plan.md: no se puede interpretar la fila: %s" % linea)
        image_id, capitulo, proposito, proporcion, archivo = celdas[1:6]
        if image_id in plan:
            fallo("manuscript/images-plan.md: fila duplicada para %s" % image_id)
        plan[image_id] = {"capitulo": capitulo, "proposito": proposito,
                          "proporcion": proporcion, "archivo": archivo}
    faltantes = [image_id for image_id in IMG_IDS if image_id not in plan]
    sobrantes = sorted(
        image_id for image_id in plan
        if image_id not in IMG_IDS and not image_id.startswith("V")
    )
    if faltantes or sobrantes:
        fallo("manuscript/images-plan.md: se esperaban exactamente IMG00..IMG12; "
              "faltan: %s; inesperados: %s"
              % (", ".join(faltantes) or "ninguno",
                 ", ".join(sobrantes) or "ninguno"))
    return plan


def validar_mapa_imagenes(plan):
    """El mapa debe usar IMG01..IMG12 una sola vez y coincidir con la tabla."""
    usados = []
    for image_ids in CHAPTER_IMAGES.values():
        usados.extend(image_ids)
    if sorted(usados) != sorted(IMG_IDS[1:]):
        fallo("el mapa de imagenes debe usar IMG01..IMG12 exactamente una vez")

    esperado = {}
    for numero, image_ids in CHAPTER_IMAGES.items():
        for image_id in image_ids:
            esperado[image_id] = str(int(numero))
    for image_id in sorted(esperado):
        encontrado = plan[image_id]["capitulo"]
        if encontrado != esperado[image_id]:
            fallo("manuscript/images-plan.md: %s esta asignado al capitulo %s "
                  "pero la tabla dice '%s'"
                  % (image_id, esperado[image_id], encontrado))

    portada = plan[COVER_IMAGE_ID]
    if portada["capitulo"] != "capa":
        fallo("manuscript/images-plan.md: IMG00 debe tener capitulo 'capa', "
              "y tiene '%s'" % portada["capitulo"])
    if portada["archivo"] != COVER_IMAGE_FILE:
        fallo("manuscript/images-plan.md: el nombre de archivo de IMG00 debe ser %s, "
              "y es %s" % (COVER_IMAGE_FILE, portada["archivo"]))


def validar_ilustraciones(root, plan):
    faltantes = []
    for image_id in IMG_IDS:
        ruta = "illustrations/" + plan[image_id]["archivo"]
        if not (root / ruta).is_file():
            faltantes.append(ruta)
    if faltantes:
        fallo("faltan archivos de ilustracion: %s" % ", ".join(faltantes))


def titulo_encabezado(texto_md, nombre):
    """Texto de la primera linea '# ' del markdown, sin el '# '."""
    for linea in texto_md.splitlines():
        if linea.startswith("# "):
            return linea[2:].strip()
    fallo("%s: no se encontro ningun encabezado '# '" % nombre)
    return ""


def resumen_en_una_frase(texto_md, nombre):
    """Extrae para el índice el texto de la caja «En una frase»."""
    coincidencias = re.findall(
        r'<p class="en-una-frase">(.*?)</p>', texto_md, flags=re.DOTALL)
    if len(coincidencias) != 1:
        fallo("%s: se esperaba una caja «En una frase», se encontraron %d"
              % (nombre, len(coincidencias)))
    resumen = re.sub(r"<[^>]+>", "", coincidencias[0])
    resumen = html.unescape(resumen)
    resumen = re.sub(r"^\s*En una frase\.\s*", "", resumen)
    return re.sub(r"\s+", " ", resumen).strip()


def proteger_huecos(texto_md):
    """Los huecos de cuatro o mas guiones bajos se los come Markdown como enfasis."""
    def reemplazo(coincidencia):
        marcas = "&#95;" * len(coincidencia.group(0))
        return '<span class="blank">%s</span>' % marcas

    return re.sub(r"_{4,}", reemplazo, texto_md)


EJERCICIOS = {
    "Ejercicios",
    "Ejercicios integrados",
    "Ejercicios de recuperación",
    "Frases para completar",
    "Corrige la trampa",
    "Cuatro frases tuyas",
    "Qué dirías",
    "Tarjetas de recuperación",
    "Traduce al portugués",
    "Del libro al habla",
    "Arma tu semana",
    "Diagnóstico de partida",
    "Tu primer ejercicio de lectura",
}


def convertir(texto_md):
    cuerpo = markdown.markdown(proteger_huecos(texto_md),
                               extensions=["tables", "sane_lists"])
    cuerpo = clasificar_encabezados(cuerpo)
    cuerpo = marcar_notas(cuerpo)
    cuerpo = marcar_tablas(cuerpo)
    cuerpo = marcar_portugues(cuerpo)
    cuerpo = marcar_audio(cuerpo)
    cuerpo = marcar_iconos(cuerpo)
    cuerpo = marcar_dias(cuerpo)
    cuerpo = enlazar_fuentes(cuerpo)
    return enlazar_capitulos(cuerpo)


def clase_de_titulo(texto):
    if texto == "Soluciones":
        return "solutions"
    if texto == "Lo que ya sabes":
        return "know"
    if texto == "Lo que cambia":
        return "changes"
    if texto == "Repaso espaciado":
        return "review"
    if texto == "Rutina de práctica":
        return "routine"
    if texto in EJERCICIOS or texto.startswith("Mini ejercicio"):
        return "exercise"
    return ""


def clasificar_encabezados(cuerpo):
    """Da clase visual a ejercicios, soluciones, sintesis y repaso."""
    def reemplazo(coincidencia):
        etiqueta = coincidencia.group(1)
        atributos = coincidencia.group(2) or ""
        interior = coincidencia.group(3)
        texto = re.sub(r"<[^>]+>", "", interior)
        texto = re.sub(r"\s+", " ", texto).strip()
        clase = clase_de_titulo(texto)
        if not clase:
            return coincidencia.group(0)
        if re.search(r'class="', atributos):
            atributos = re.sub(r'class="', 'class="%s ' % clase, atributos, count=1)
        else:
            atributos += ' class="%s"' % clase
        return "<%s%s>%s</%s>" % (etiqueta, atributos, interior, etiqueta)

    return re.sub(r"<(h[23])([^>]*)>(.*?)</\1>", reemplazo, cuerpo, flags=re.DOTALL)


def marcar_notas(cuerpo):
    """Consejo y nota regional se distinguen de un dato de la lengua."""
    def reemplazo(coincidencia):
        interior = coincidencia.group(1)
        plano = re.sub(r"<[^>]+>", "", interior)
        plano = re.sub(r"\s+", " ", plano).strip()
        if plano.startswith("Nota regional"):
            clase = "nota-regional"
        elif plano.startswith("Consejo"):
            clase = "consejo"
        elif plano.startswith("Nota del libro, para"):
            clase = "nota-regional"
        elif plano.startswith("Nota del libro"):
            clase = "consejo"
        else:
            return coincidencia.group(0)
        return '<p class="%s">%s</p>' % (clase, interior)

    return re.sub(r"<p>(.*?)</p>", reemplazo, cuerpo, flags=re.DOTALL)


def marcar_portugues(cuerpo):
    """El italico del manuscrito es portugues de Brasil."""
    return cuerpo.replace("<em>", '<em lang="pt-BR">')


def marcar_iconos(cuerpo):
    """✓, ✗ y ☐ pasan a trazo SVG para no pedir una fuente de símbolos."""
    ok = (
        '<svg class="icono marca" aria-hidden="true" viewBox="0 0 24 24" '
        'width="11" height="11"><path d="M5 12.5l4.2 4.2L19 7" fill="none" '
        'stroke="currentColor" stroke-width="1.75" stroke-linecap="round" '
        'stroke-linejoin="round"/></svg>'
    )
    mal = (
        '<svg class="icono marca" aria-hidden="true" viewBox="0 0 24 24" '
        'width="11" height="11"><path d="M7 7l10 10M17 7L7 17" fill="none" '
        'stroke="currentColor" stroke-width="1.75" stroke-linecap="round"/></svg>'
    )
    caja = (
        '<svg class="icono marca" aria-hidden="true" viewBox="0 0 24 24" '
        'width="11" height="11"><rect x="4.5" y="4.5" width="15" height="15" '
        'fill="none" stroke="currentColor" stroke-width="1.75" rx="1.5"/></svg>'
    )
    return cuerpo.replace("✓", ok).replace("✗", mal).replace("☐", caja)


def icono_svg(nombre):
    """Iconos de trazo para la guía y los encabezados de sección."""
    trazos = {
        "audio": (
            '<path d="M4 10v4h3l4 3V7L7 10H4zM16 9a4 4 0 010 6"/>'
        ),
        "consejo": (
            '<path d="M8 15.5h8M9 18.5h6M10 21h4"/>'
            '<path d="M8.2 13.2A6 6 0 1 1 15.8 13c-1 .8-1.3 1.4-1.3 '
            '2.5h-5c0-1.1-.3-1.7-1.3-2.3z"/>'
        ),
        "nota-regional": (
            '<path d="M12 21s7-6.1 7-12A7 7 0 1 0 5 9c0 5.9 7 12 7 12z"/>'
            '<circle cx="12" cy="9" r="2.3"/>'
        ),
        "ejercicio": (
            '<path d="M4 20l4.2-1L19 8.2a2.1 2.1 0 0 0-3-3L5.2 16 4 20z"/>'
            '<path d="M13.8 7.2l3 3M5.2 16l3 3"/>'
        ),
        "soluciones": (
            '<circle cx="8" cy="8" r="4"/>'
            '<path d="M11 11l9 9M16 16l2-2M18 18l2-2"/>'
        ),
        "rutina": (
            '<rect x="4" y="5.5" width="16" height="15" rx="2"/>'
            '<path d="M8 3.5v4M16 3.5v4M4 10h16M8 15l2.2 2.2L16 12"/>'
        ),
    }
    if nombre not in trazos:
        fallo("icono desconocido: %s" % nombre)
    return (
        '<svg class="icono icono-%s" aria-hidden="true" viewBox="0 0 24 24" '
        'width="11" height="11" fill="none" stroke="currentColor" '
        'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
        '%s</svg>' % (nombre, trazos[nombre])
    )


def marcar_dias(cuerpo):
    """Cada ficha de dia lleva el pictograma de su semana: sonidos, palabras,
    gramática, habla. Los dias 29 y 30, de cierre, no llevan pictograma."""
    def icono(trazo):
        return (
            '<svg class="icono semana" aria-hidden="true" viewBox="0 0 24 24" '
            'width="4.5mm" height="4.5mm" fill="none" stroke="currentColor" '
            'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round">'
            "%s</svg>" % trazo
        )

    trazos = {
        1: ('<path d="M6.5 9.5a5.5 5.5 0 1 0 11 0c0 2.7-1.8 3.8-3 4.9-1 .8-1.5 '
            '1.5-1.5 2.5a2.7 2.7 0 1 1-5.4 0"/>'
            '<path d="M9.7 9.5a2.3 2.3 0 0 1 4.6 0c0 1-.5 1.6-1.1 2.2"/>'),
        2: ('<rect x="3.5" y="7.5" width="13" height="11" rx="1.5"/>'
            '<path d="M8 4.5h8.5a1.5 1.5 0 0 1 1.5 1.5v8.5"/>'
            '<path d="M7 11.5h6M7 15h4"/>'),
        3: ('<circle cx="12" cy="12" r="3.2"/>'
            '<path d="M12 3.8v2.5M12 17.7v2.5M3.8 12h2.5M17.7 12h2.5M6.2 6.2l1.8 '
            '1.8M15.9 15.9l1.9 1.9M17.8 6.2l-1.9 1.8M8.1 15.9l-1.9 1.9"/>'),
        4: ('<path d="M5 5.5h14a1.5 1.5 0 0 1 1.5 1.5v7a1.5 1.5 0 0 1-1.5 '
            '1.5h-7.6L7.8 19.3V16H5A1.5 1.5 0 0 1 3.5 14.5V7A1.5 1.5 0 0 1 5 5.5z"/>'
            '<path d="M7.5 9.5h9M7.5 12.5h5.5"/>'),
    }

    def reemplazo(coincidencia):
        bloque = coincidencia.group(0)
        dia = re.search(r"<strong>D[ií]a\s+(\d+)\.", bloque)
        if not dia:
            return bloque
        semana = (int(dia.group(1)) - 1) // 7 + 1
        if semana not in trazos:
            return bloque
        return bloque.replace("</strong>", "</strong>" + icono(trazos[semana]), 1)

    return re.sub(r'<div class="dia">.*?</div>', reemplazo, cuerpo, flags=re.DOTALL)


def marcar_audio(cuerpo):
    def icono(identificador):
        return (
            '<span class="audio-marca"><svg class="icono" aria-hidden="true" '
            'viewBox="0 0 24 24" width="11" height="11">'
            '<path d="M4 10v4h3l4 3V7L7 10H4zM16 9a4 4 0 010 6" fill="none" '
            'stroke="currentColor" stroke-width="1.75" stroke-linecap="round"/>'
            '</svg><a href="#audio-libro">%s</a></span>'
            % html.escape(identificador)
        )

    cuerpo = re.sub(
        r"\{\{audio:(\d+\.\d+)\}\}",
        lambda marca: icono(marca.group(1)),
        cuerpo,
    )
    return re.sub(
        r"\[\[AUDIO-PENDIENTE:\s*(\d+\.\d+)\]\]",
        lambda marca: icono(marca.group(1)),
        cuerpo,
    )


def enlazar_fuentes(cuerpo):
    def reemplazo(coincidencia):
        numero = coincidencia.group(1)
        return '<a class="fuente" href="#fuente-F%s">[F%s]</a>' % (numero, numero)

    return re.sub(r"\[F(\d+)\]", reemplazo, cuerpo)


def anclar_fuentes(cuerpo):
    def reemplazo(coincidencia):
        numero = coincidencia.group(1)
        return '<strong id="fuente-F%s">F%s.</strong>' % (numero, numero)

    return re.sub(r"<strong>F(\d+)\.</strong>", reemplazo, cuerpo)


def enlazar_capitulos(cuerpo):
    def reemplazo(coincidencia):
        palabra = coincidencia.group(1)
        numero = int(coincidencia.group(2))
        if numero > 9:
            return coincidencia.group(0)
        return '<a href="#cap%02d">%s %d</a>' % (numero, palabra, numero)

    return re.sub(r"\b(capítulos?|Capítulos?)\s+(\d+)\b", reemplazo, cuerpo)


def anclar_anexos(cuerpo):
    def reemplazo(coincidencia):
        interior = coincidencia.group(1)
        texto = re.sub(r"<[^>]+>", "", interior)
        texto = re.sub(r"\s+", " ", texto).strip()
        letra = {
            "Anexo A": "anexo-a",
            "Anexo B": "anexo-b",
            "Anexo C": "anexo-c",
            "Anexo D": "anexo-d",
            "Anexo E": "anexo-e",
            "Anexo F": "anexo-f",
            "Anexo G": "anexo-g",
        }.get(texto)
        if not letra:
            return coincidencia.group(0)
        return '<h2 id="%s">%s</h2>' % (letra, interior)

    return re.sub(r"<h2>(.*?)</h2>", reemplazo, cuerpo, flags=re.DOTALL)


def navegacion_ejercicios(cuerpo, ancla_sol):
    """Cada ejercicio apunta a las soluciones de su capítulo."""
    def reemplazo(coincidencia):
        return (coincidencia.group(0)
                + '<p class="nav-ejercicio"><a href="#%s">Soluciones</a></p>'
                % ancla_sol)

    return re.sub(
        r"<h[23][^>]*class=\"[^\"]*\bexercise\b[^\"]*\"[^>]*>.*?</h[23]>",
        reemplazo,
        cuerpo,
        flags=re.DOTALL,
    )


def marcar_tablas(cuerpo):
    """La tabla que nombra los dos idiomas usa el cuadro de comparacion."""
    def reemplazo(coincidencia):
        tabla = coincidencia.group(0)
        plano = re.sub(r"<[^>]+>", " ", tabla).lower()
        if "portugu" in plano and "español" in plano:
            return tabla.replace("<table>", '<table class="lang-pair">', 1)
        return tabla

    return re.sub(r"<table>.*?</table>", reemplazo, cuerpo, flags=re.DOTALL)


def inyectar_id_encabezado(cuerpo, ancla, nombre):
    """Separa el numero de capitulo del titulo y guarda el titular de pagina."""
    coincidencia = re.search(r"<h1>(.*?)</h1>", cuerpo, flags=re.DOTALL)
    if not coincidencia:
        fallo("%s: el HTML convertido no tiene <h1> que anclar" % nombre)
    texto = re.sub(r"<[^>]+>", "", coincidencia.group(1))
    texto = re.sub(r"\s+", " ", texto).strip()
    partes = re.match(r"^(Capítulo\s+\d+)\.\s+(.*)$", texto)
    numero_running = None
    if partes:
        kicker = partes.group(1)
        nombre_cap = partes.group(2)
        running = nombre_cap
        numero_running = kicker
        interior = (
            '<span class="chapter-kicker">%s</span>'
            '<span class="chapter-sep"> — </span>'
            '<span class="chapter-name">%s</span>'
            '<span class="chapter-rule"></span>'
        ) % (html.escape(kicker), html.escape(nombre_cap))
    else:
        running = texto
        interior = (
            '<span class="chapter-name">%s</span>'
            '<span class="chapter-rule"></span>'
        ) % html.escape(texto)
    atributo_numero = ""
    if numero_running is not None:
        atributo_numero = ' data-running-number="%s"' % escapar_alt(numero_running)
    nuevo = '<h1 id="%s" class="chapter-title" data-running="%s"%s>%s</h1>' % (
        ancla, escapar_alt(running), atributo_numero, interior)
    if numero_running is not None:
        nuevo += (
            '<span class="chapter-running" aria-hidden="true" '
            'data-running="%s" data-running-number="%s"></span>'
            % (escapar_alt(running), escapar_alt(numero_running))
        )
    return cuerpo.replace(coincidencia.group(0), nuevo, 1)


def anclar_soluciones(cuerpo, ancla):
    viejo = '<h2 class="solutions">'
    if viejo not in cuerpo:
        return cuerpo
    return cuerpo.replace(viejo, '<h2 id="%s" class="solutions">' % ancla, 1)


def envolver_soluciones(cuerpo, ancla_sol, ancla_cap):
    """Aísla las soluciones en páginas con fondo propio."""
    viejo = '<h2 id="%s" class="solutions">Soluciones</h2>' % ancla_sol
    if viejo not in cuerpo:
        return cuerpo
    numero = int(ancla_cap[-2:])
    nuevo = (
        '<section class="soluciones soluciones-cap-%d" data-pestana="%d">\n'
        '<h2 id="%s" class="solutions">%s<span>Soluciones</span></h2>\n'
        '<p class="soluciones-aviso"><strong>Intenta antes de mirar.</strong></p>\n'
        '<p class="nav-ejercicio"><a href="#%s">← volver al capítulo</a></p>'
        % (numero, numero, ancla_sol, icono_svg("soluciones"), ancla_cap)
    )
    return cuerpo.replace(viejo, nuevo, 1) + "\n</section>"


def escapar_alt(texto):
    """Escapa &, <, > y " sin entidades numericas (UTF-8 puro)."""
    return (texto.replace("&", "&amp;")
                 .replace("<", "&lt;")
                 .replace(">", "&gt;")
                 .replace('"', "&quot;"))


def html_figura(image_id, plan):
    entrada = plan[image_id]
    proposito = entrada["proposito"]
    clase = "ebook-figure abertura" if image_id.startswith("V") else "ebook-figure"
    archivo = entrada["archivo"]
    if archivo.endswith(".svg"):
        ruta = raiz_del_libro() / "illustrations" / archivo
        if not ruta.is_file():
            fallo("falta el diagrama %s" % archivo)
        svg = ruta.read_text(encoding="utf-8")
        svg = re.sub(r"<\?xml[^>]*\?>", "", svg)
        svg = re.sub(r"<!DOCTYPE[^>]*>", "", svg).strip()
        if "<script" in svg.lower():
            fallo("el diagrama %s trae script" % archivo)
        return ('<figure class="%s diagrama">%s'
                '<figcaption>%s</figcaption></figure>'
                % (clase, svg, html.escape(proposito, quote=False)))
    return ('<figure class="%s">'
            '<img src="../../illustrations/%s" alt="%s" />'
            '<figcaption>%s</figcaption>'
            '</figure>'
            % (clase, archivo, escapar_alt(proposito),
               html.escape(proposito, quote=False)))


def aplicar_marcadores(texto_md, esperados, nombre):
    """Sustituye <!-- figura: IMG0N --> y <!-- figura: V0-01 --> por un hueco."""
    encontrados = MARKER_RE.findall(texto_md)
    imgs = [marca for marca in encontrados if marca.startswith("IMG")]
    if imgs != esperados:
        fallo("%s: marcadores de figura %s; se esperaban %s, en ese orden"
              % (nombre, imgs or "ninguno", esperados))
    return MARKER_RE.sub(lambda marca: "\n\nFIGURASLOT%s\n\n" % marca.group(1),
                         texto_md)


def sustituir_slots(cuerpo, plan, esperados, nombre):
    """Cambia cada hueco por la figura, en el punto del texto donde se explica."""
    def sustituto(marca):
        image_id = marca.group(1)
        if image_id not in plan:
            fallo("%s: figura sin contrato %s" % (nombre, image_id))
        if image_id.startswith("IMG") and image_id not in esperados:
            fallo("%s: figura inesperada %s" % (nombre, image_id))
        return html_figura(image_id, plan)

    cuerpo, cantidad = SLOT_RE.subn(sustituto, cuerpo)
    if "FIGURASLOT" in cuerpo or cantidad < len(esperados):
        fallo("%s: quedaron huecos de figura sin convertir (%d, se esperaban al menos %d)"
              % (nombre, cantidad, len(esperados)))
    return cuerpo


def cuerpo_portada(plan):
    """El titulo es texto de la pagina. La escena no lo repite."""
    proposito = plan[COVER_IMAGE_ID]["proposito"]
    return (
        '<p class="cover-kicker">Desde tu español</p>\n'
        '<p class="cover-title">Portugués de Brasil<br>para hispanohablantes</p>\n'
        '<p class="cover-subtitle">%s</p>\n'
        '<p class="cover-pair"><span class="es">informa<span class="mark">ción</span></span>'
        '<span class="arrow">→</span>'
        '<span class="pt" lang="pt-BR">informa<span class="mark">ção</span></span></p>\n'
        '<hr class="cover-rule" />\n'
        '<div class="cover-art"><img src="../../illustrations/%s" alt="%s" /></div>\n'
        '<p class="cover-author">Pedro Corgnati</p>'
        % (html.escape(COVER_SUBTITLE), COVER_IMAGE_FILE, escapar_alt(proposito))
    )


def cuerpo_indice(meta_capitulos, titulo_anexos):
    lineas = [
        '<h1 id="indice" class="chapter-title" data-running="Índice">'
        '<span class="chapter-name">Índice</span>'
        '<span class="chapter-rule"></span></h1>',
        '<ol class="indice-capitulos">',
    ]
    for numero, titulo, resumen in meta_capitulos:
        titulo_corto = re.sub(r"^Capítulo\s+\d+\.\s*", "", titulo)
        lineas.extend([
            '<li class="indice-capitulo indice-cap-%d">' % int(numero),
            '<div class="indice-escena">'
            '<img src="../../illustrations/v%d-01.jpg" '
            'alt="Escena de apertura del capítulo %d" />'
            '<span class="indice-numero" aria-hidden="true">%d</span></div>'
            % (int(numero), int(numero), int(numero)),
            '<div class="indice-detalle">',
            '<a class="indice-titulo" href="#cap%s">%s</a>'
            % (numero, html.escape(titulo_corto, quote=False)),
            '<p class="indice-resumen">%s</p>' % html.escape(resumen, quote=False),
            '<p class="indice-soluciones"><a href="#sol%s">Soluciones</a></p>'
            % numero,
            '</div>',
            '</li>',
        ])
    lineas.append('</ol>')
    lineas.append('<ol class="indice-anexos">')
    lineas.append('<li><a class="indice-anexos-titulo" href="#anexos">%s</a>'
                  % html.escape(titulo_anexos, quote=False))
    lineas.append("<ol>")
    for letra, nombre in (
        ("a", "Anexo A. Falsos amigos"),
        ("b", "Anexo B. Correspondencias"),
        ("c", "Anexo C. Recursos"),
        ("d", "Anexo D. Consulta rápida"),
        ("e", "Anexo E. Fuentes"),
        ("f", "Anexo F. Para imprimir"),
        ("g", "Anexo G. Índice de palabras"),
    ):
        lineas.append('<li><a href="#anexo-%s">%s</a></li>' % (letra, nombre))
    lineas.append("</ol></li>")
    lineas.append("</ol>")
    return "\n".join(lineas)


def cuerpo_como_leer():
    """Leyenda visual de los componentes repetidos en el libro."""
    def fila(miniatura, descripcion, clase=""):
        return (
            '<div class="guia-linea%s">'
            '<div class="guia-miniatura%s">%s</div>'
            '<div class="guia-descripcion">%s</div></div>'
            % ((" " + clase) if clase else "", (" " + clase) if clase else "",
               miniatura, descripcion)
        )

    def etiqueta(nombre, texto):
        return '<span class="guia-etiqueta">%s<strong>%s</strong></span>' % (
            icono_svg(nombre), texto)

    lineas = [
        '<h1 id="como-leer" class="chapter-title" '
        'data-running="Cómo leer este libro">'
        '<span class="chapter-name">Cómo leer este libro</span>'
        '<span class="chapter-rule"></span></h1>',
        '<p class="guia-intro">Diez señales para encontrar la lengua, la práctica '
        'y las respuestas.</p>',
        '<div class="guia-visual">',
        fila('<em lang="pt-BR">hoje</em>',
             'El portugués de Brasil va en itálica y en teal.', 'guia-pt'),
        fila('<span class="guia-es">«hoy»</span>',
             'El español citado va entre comillas angulares y en redonda terracota.',
             'guia-es'),
        fila('<span class="incorrecto">' + marcar_iconos('✗')
             + ' Vou a comprar pão</span>',
             'La cruz señala la forma que conviene evitar.', 'guia-error'),
        fila(marcar_iconos('✓') + ' <em lang="pt-BR">Vou comprar pão.</em>',
             'El visto señala la forma recomendada.', 'guia-correcto'),
        fila(marcar_audio('{{audio:1.01}}'),
             'El icono y el número identifican la grabación prevista.', 'guia-audio'),
        fila(etiqueta('consejo', 'Consejo'),
             'Una recomendación de estudio, no un dato de la lengua.', 'guia-consejo'),
        fila(etiqueta('nota-regional', 'Nota regional · España'),
             'Una diferencia del español, sin cambiar la variante enseñada.',
             'guia-regional'),
        fila(etiqueta('ejercicio', 'Mini ejercicio'),
             'Una práctica breve para intentar antes de consultar la respuesta.',
             'guia-ejercicio'),
        fila(etiqueta('soluciones', 'Soluciones'),
             'Las respuestas, en páginas crema al final de cada capítulo.',
             'guia-soluciones'),
        fila(etiqueta('rutina', 'Rutina de práctica'),
             'Recuperar, repasar y reconocer lo que ya sabes y lo que cambia.',
             'guia-rutina'),
        '</div>',
    ]
    return "\n".join(lineas)


def cuerpo_y_ahora(md_plan):
    """Cierre posterior al plan de treinta días."""
    coincidencia = re.search(
        r"Si sigues, vuelve al día 1 con huecos más largos y con la columna "
        r"de fallos\. No hace falta empezar el libro de cero\.", md_plan)
    if not coincidencia:
        fallo("manuscript/09-plan-de-30-dias.md: no se encontró el cierre «Si sigues…»")
    si_sigues = html.escape(coincidencia.group(0), quote=False)
    return "\n".join([
        '<h1 id="y-ahora" class="chapter-title" data-running="¿Y ahora?">'
        '<span class="chapter-name">¿Y ahora?</span>'
        '<span class="chapter-rule"></span></h1>',
        '<h2>Después del día 30</h2>',
        '<p class="cierre-destacado">%s</p>' % si_sigues,
        '<h2>Otra medida, la misma comparación</h2>',
        '<p>Vuelve a hacer la <a href="#cap09">evaluación B del día 30</a> '
        'y compara el resultado con la evaluación A del día 1. Pon las dos hojas '
        'juntas: cada subítem vale 0, 1 o 2. La diferencia muestra el avance en '
        'esas cuatro competencias; no es una nota de nivel ni de fluidez.</p>',
        '<div class="tarjeta-audio">',
        '<h2>%sAudio complementario</h2>' % icono_svg("audio"),
        '<p>El audio complementario de este libro está previsto en '
        '<strong>corgly.app</strong>. La página exacta será informada; el autor '
        'todavía no ha confirmado la dirección ni la fecha de publicación.</p>',
        '</div>',
    ])


def ficha_creditos(html_creditos):
    """Reagrupa los créditos en filas rotuladas sin perder los párrafos."""
    inicio = html_creditos.find("<h2>")
    if inicio < 0:
        fallo("manuscript/creditos.md: no se encontraron secciones para la ficha")
    cabecera = html_creditos[:inicio]
    resto = html_creditos[inicio:]
    patron = re.compile(r"<h2>.*?</h2>|<p(?:\s[^>]*)?>.*?</p>", re.DOTALL)
    bloques = patron.findall(resto)
    if patron.sub("", resto).strip():
        fallo("manuscript/creditos.md: hay un bloque que la ficha no sabe conservar")

    filas = []

    def agregar(rotulo, contenido):
        for fila in filas:
            if fila[0] == rotulo:
                fila[1].append(contenido)
                return
        filas.append((rotulo, [contenido]))

    rotulos_ficha = ["Título", "Autor", "Edición", "Derechos"]
    rotulos_seccion = {
        "Cómo leer las marcas": "Cómo leer las marcas",
        "Ilustraciones": "Ilustraciones",
        "Variante enseñada": "Variante enseñada",
        "Fuentes tipográficas": "Fuentes tipográficas",
        "Alcance": "Alcance",
    }
    seccion = None
    indice_ficha = 0
    for bloque in bloques:
        if bloque.startswith("<h2>"):
            seccion = re.sub(r"<[^>]+>", "", bloque).strip()
            continue
        if seccion == "Ficha":
            rotulo = (rotulos_ficha[indice_ficha]
                      if indice_ficha < len(rotulos_ficha) else "Ficha")
            agregar(rotulo, bloque)
            indice_ficha += 1
            continue
        if seccion not in ("Aviso sobre el uso de inteligencia artificial", "Audio"):
            agregar(rotulos_seccion.get(seccion, seccion), bloque)
            continue

        apertura = re.match(r"<p([^>]*)>", bloque).group(1)
        interior = re.sub(r"^<p[^>]*>|</p>$", "", bloque, flags=re.DOTALL)
        frases = re.split(r"(?<=\.)\s+", interior.strip())
        for indice, frase in enumerate(frases):
            atributos = apertura if indice == 0 else ""
            parrafo = "<p%s>%s</p>" % (atributos, frase)
            if seccion == "Audio":
                if frase.startswith(("Las escenas nuevas", "El pulpo,",
                                     "La licencia de ese material",
                                     "Los diagramas del trapecio")):
                    rotulo = "IA · imágenes"
                elif frase.startswith("Los objetos sueltos"):
                    rotulo = "Banco Corgly"
                else:
                    rotulo = "Audio"
            elif frase.startswith("Este libro se escribió"):
                rotulo = "IA · texto"
            elif frase.startswith("Algunos objetos"):
                rotulo = "Banco Corgly"
            else:
                rotulo = "IA · imágenes"
            agregar(rotulo, parrafo)

    salida = [cabecera, '<div class="ficha-tecnica">']
    for rotulo, parrafos in filas:
        salida.extend([
            '<div class="ficha-linea">',
            '<div class="ficha-rotulo">%s</div>' % html.escape(rotulo, quote=False),
            '<div class="ficha-valor">%s</div>' % "\n".join(parrafos),
            '</div>',
        ])
    salida.append('</div>')
    return "\n".join(salida)


def documento_pagina(titulo, css, clase, contenido):
    return (
        "<!DOCTYPE html>\n"
        '<html lang="es">\n'
        "<head>\n"
        '<meta charset="utf-8" />\n'
        "<title>%s</title>\n"
        '<meta name="author" content="Pedro Corgnati" />\n'
        '<meta name="description" content="Manual contrastivo de portugués de Brasil para hispanohablantes: lo que ya sabes y lo que cambia." />\n'
        '<meta name="keywords" content="portugués de Brasil, español, pronunciación, falsos amigos" />\n'
        '<meta name="dcterms.language" content="es" />\n'
        '<meta name="dcterms.rights" content="© 2026 Pedro Corgnati. Edición 1.1, octubre de 2026. El aviso legal completo está pendiente de confirmación del autor." />\n'
        "</head>\n"
        "<body>\n"
        "<style>\n"
        "%s"
        "</style>\n"
        '<div lang="es">\n'
        '<div class="ebook-page %s">\n'
        "%s\n"
        "</div>\n"
        "</div>\n"
        "</body>\n"
        "</html>\n"
        % (html.escape(titulo, quote=False), css, clase, contenido)
    )


def cuerpo_manifest():
    tipos_pagina = (["cover", "text", "text", "text"]
                    + ["chapter"] * 10 + ["text", "text"])
    paginas = [{"number": numero, "type": tipo}
               for numero, tipo in enumerate(tipos_pagina, start=1)]
    datos = {
        "schema_version": "1.0.0",
        "book_id": BOOK_ID,
        "title": BOOK_TITLE,
        "language": "es",
        "format": {"size": "14x21cm",
                   "margins_mm": {"top": 18, "bottom": 18,
                                  "inner": 18, "outer": 18}},
        "font": {"family": "EB Garamond"},
        "pages": paginas,
    }
    return json.dumps(datos, indent=2, ensure_ascii=False) + "\n"


def main():
    root = raiz_del_libro()
    capitulos = recolectar_capitulos(root)

    manuscrito = root / "manuscript"
    ruta_anexos = manuscrito / "anexos.md"
    ruta_creditos = manuscrito / "creditos.md"
    ruta_plan = manuscrito / "images-plan.md"
    ruta_css = root / "layout" / "ebook.css"
    for ruta in (ruta_anexos, ruta_creditos, ruta_plan, ruta_css):
        if not ruta.is_file():
            fallo("falta el archivo de entrada: %s" % rel(root, ruta))

    css = leer_texto(root, ruta_css)
    if not css.endswith("\n"):
        css += "\n"
    plan = parsear_plan_imagenes(leer_texto(root, ruta_plan))
    validar_mapa_imagenes(plan)
    validar_ilustraciones(root, plan)

    md_creditos = leer_texto(root, ruta_creditos)
    md_anexos = leer_texto(root, ruta_anexos)
    md_plan = leer_texto(root, capitulos[-1])

    meta_capitulos = []
    paginas_capitulos = []
    total_figuras = 0
    for indice, ruta in enumerate(capitulos, start=1):
        numero = ruta.name[:2]
        nombre = "manuscript/" + ruta.name
        md_texto = leer_texto(root, ruta)
        titulo = titulo_encabezado(md_texto, nombre)
        resumen = resumen_en_una_frase(md_texto, nombre)
        esperados = CHAPTER_IMAGES[numero]
        md_texto = aplicar_marcadores(md_texto, esperados, nombre)
        cuerpo = inyectar_id_encabezado(convertir(md_texto),
                                        "cap" + numero, nombre)
        cuerpo = sustituir_slots(cuerpo, plan, esperados, nombre)
        cuerpo = ('<p class="pestaña" aria-hidden="true">%d</p>' % int(numero)) + cuerpo
        cuerpo = anclar_soluciones(cuerpo, "sol" + numero)
        cuerpo = navegacion_ejercicios(cuerpo, "sol" + numero)
        cuerpo = envolver_soluciones(cuerpo, "sol" + numero, "cap" + numero)
        total_figuras += len(esperados)
        meta_capitulos.append((numero, titulo, resumen))
        paginas_capitulos.append(("%02d-cap%s.html" % (indice + 3, numero),
                                  titulo, "ebook-chapter cap-%s" % numero, cuerpo))

    titulo_anexos = titulo_encabezado(md_anexos, "manuscript/anexos.md")
    html_anexos = inyectar_id_encabezado(convertir(md_anexos), "anexos",
                                         "manuscript/anexos.md")
    html_anexos = anclar_fuentes(anclar_anexos(html_anexos))
    titulo_creditos = titulo_encabezado(md_creditos, "manuscript/creditos.md")
    html_creditos = inyectar_id_encabezado(
        convertir(md_creditos), "creditos", "manuscript/creditos.md")
    html_creditos = ficha_creditos(html_creditos)

    paginas = [
        ("00-cover.html", COVER_TITLE, "ebook-cover", cuerpo_portada(plan)),
        ("01-creditos.html", titulo_creditos, "ebook-credits", html_creditos),
        ("02-indice.html", "Índice", "ebook-contents",
         cuerpo_indice(meta_capitulos, titulo_anexos)),
        ("03-como-leer.html", "Cómo leer este libro", "ebook-guide",
         cuerpo_como_leer()),
    ] + paginas_capitulos + [
        ("14-anexos.html", titulo_anexos, "ebook-chapter", html_anexos),
        ("15-y-ahora.html", "¿Y ahora?", "ebook-closing", cuerpo_y_ahora(md_plan)),
    ]

    dir_paginas = root / "layout" / "pages"
    try:
        dir_paginas.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fallo("no se puede crear %s: %s" % (rel(root, dir_paginas), exc))
    for antiguo in sorted(dir_paginas.glob("*.html")):
        if antiguo.name.startswith("_"):
            continue
        try:
            antiguo.unlink()
        except OSError as exc:
            fallo("no se puede eliminar la pagina antigua %s: %s"
                  % (rel(root, antiguo), exc))

    for nombre_archivo, titulo, clase, cuerpo in paginas:
        escribir_texto(root, dir_paginas / nombre_archivo,
                       documento_pagina(titulo, css, clase, cuerpo))
    escribir_texto(root, root / "layout" / "manifest.json", cuerpo_manifest())

    print("compose_pages.py: se escribieron %d paginas (%d figuras) en "
          "layout/pages/ y layout/manifest.json" % (len(paginas), total_figuras))
    return 0


if __name__ == "__main__":
    sys.exit(main())
