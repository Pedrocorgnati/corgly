#!/usr/bin/env python3
"""Dibuja las figuras del ebook con texto exacto.

Los diagramas llevan acentos, pares mínimos y etiquetas en español. Un modelo
de imagen no sostiene ese texto, así que cada lámina se compone aquí con
EB Garamond. El texto de figura queda en 42 px o más: la lámina de 1536 px
se imprime a unos 10,4 cm, y 42 px quedan cerca de 8 pt.

Verde petróleo es portugués. Terracota es español. Mostaza es atención.
Esas funciones no se intercambian: el verde no marca «correcto» ni el
terracota marca «error». El español citado puede ir en gris.

Los objetos que sí existen en el material de Corgly Desktop (ventana,
silla, calle, jamón, goma, pan) se importan y se les quita el fondo negro.
No se importa cachorro.png: es un cachorro, y en portugués la palabra
significa perro adulto; la imagen enseñaría el falso amigo. No se importa
ponte.png.

La escena de la portada no se dibuja aquí. portada() solo lee img00 y
escribe la miniatura de venta.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

LIBRO = Path(__file__).resolve().parent.parent
SALIDA = LIBRO / "illustrations"
VENTA = LIBRO / "sales" / "cover.webp"
DESKTOP = Path("/home/pedro/Repositórios/systemForge/corgly/corgly-desktop/public")
FUENTES = Path(
    "/home/pedro/Repositórios/systemForge/ai-forge/tools/"
    "legacy-books-pdf-generator/fonts/eb-garamond"
)

CREMA = (250, 248, 243)
BLANCO = (255, 252, 248)
TINTA = (32, 39, 45)
SUAVE = (92, 97, 105)
TERR = (153, 73, 56)
TERR_S = (243, 223, 215)
TEAL = (23, 100, 93)
TEAL_S = (220, 237, 233)
ORO = (136, 98, 24)
ORO_S = (250, 236, 206)
NEUTRO = (246, 243, 237)
LINEA = (226, 220, 210)

PAISAJE = (1536, 1024)
ALTO = (1536, 1180)


def fuente(peso, tamano):
    nombre = {
        "regular": "EBGaramond-Regular.ttf",
        "bold": "EBGaramond-Bold.ttf",
        "italic": "EBGaramond-Italic.ttf",
        "bolditalic": "EBGaramond-BoldItalic.ttf",
    }[peso]
    return ImageFont.truetype(str(FUENTES / nombre), tamano)


def medir(dibujo, texto, tipo):
    caja = dibujo.textbbox((0, 0), texto, font=tipo)
    return caja[2] - caja[0], caja[3] - caja[1], caja[1]


def ajustar(dibujo, texto, ancho, inicio, peso="regular", minimo=42):
    tamano = inicio
    while tamano > minimo:
        tipo = fuente(peso, tamano)
        if dibujo.textlength(texto, font=tipo) <= ancho:
            return tipo
        tamano -= 2
    return fuente(peso, minimo)


def texto_en(dibujo, caja, texto, tipo, color, ancla="c"):
    x, y, w, h = caja
    if "\n" in texto:
        alineacion = "left" if ancla == "w" else "center"
        bb = dibujo.multiline_textbbox((0, 0), texto, font=tipo, align=alineacion)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        if ancla == "w":
            origen_x = x - bb[0]
        else:
            origen_x = x + (w - tw) / 2 - bb[0]
        if ancla == "n":
            origen_y = y - bb[1]
        else:
            origen_y = y + (h - th) / 2 - bb[1]
        dibujo.multiline_text(
            (origen_x, origen_y), texto, font=tipo, fill=color, align=alineacion,
        )
        return tw, th
    tw, th, subida = medir(dibujo, texto, tipo)
    if ancla == "c":
        origen_x = x + (w - tw) / 2
        origen_y = y + (h - th) / 2 - subida
    elif ancla == "w":
        origen_x = x
        origen_y = y + (h - th) / 2 - subida
    else:
        origen_x = x + (w - tw) / 2
        origen_y = y - subida
    dibujo.text((origen_x, origen_y), texto, font=tipo, fill=color)
    return tw, th


def texto_partes(dibujo, caja, partes, tipo, tipo_marca, color, color_marca):
    """Partes: (texto, marcar). El avance es el del glifo, no el ancho de la caja.

    La raya va bajo la tinta. Un offset de 4 px sobre la caja de «Ag» cruzaba
    la cedilla; el trazo de 3 px va centrado, así que +8 lo deja entero debajo.
    """
    anchos = []
    for texto, marcar in partes:
        tipo_uso = tipo_marca if marcar else tipo
        anchos.append(dibujo.textlength(texto, font=tipo_uso))
    x, y, w, h = caja
    _, th, subida = medir(dibujo, "Ag", tipo_marca)
    cursor = x + (w - sum(anchos)) / 2
    origen_y = y + (h - th) / 2 - subida
    for (texto, marcar), tw in zip(partes, anchos):
        tipo_uso = tipo_marca if marcar else tipo
        dibujo.text(
            (cursor, origen_y), texto, font=tipo_uso,
            fill=color_marca if marcar else color,
        )
        if marcar:
            bb = dibujo.textbbox((cursor, origen_y), texto, font=tipo_uso)
            base = bb[3] + 8
            dibujo.line((bb[0], base, bb[2], base), fill=color_marca, width=3)
        cursor += tw


def lienzo(tamano):
    imagen = Image.new("RGB", tamano, CREMA)
    return imagen, ImageDraw.Draw(imagen)


def tarjeta(dibujo, caja, relleno, radio=28, borde=None, grosor=0):
    if borde and grosor:
        dibujo.rounded_rectangle(
            caja, radius=radio, fill=relleno, outline=borde, width=grosor,
        )
    else:
        dibujo.rounded_rectangle(caja, radius=radio, fill=relleno)


def cargar_icono(nombre, umbral=30):
    imagen = Image.open(DESKTOP / nombre).convert("RGBA")
    pixeles = imagen.load()
    ancho, alto = imagen.size
    for y in range(alto):
        for x in range(ancho):
            rojo, verde, azul, _ = pixeles[x, y]
            if rojo <= umbral and verde <= umbral and azul <= umbral:
                pixeles[x, y] = (0, 0, 0, 0)
    recorte = imagen.getbbox()
    if recorte:
        imagen = imagen.crop(recorte)
    return imagen


def encajar(imagen, ancho_max, alto_max):
    ancho, alto = imagen.size
    escala = min(ancho_max / ancho, alto_max / alto)
    return imagen.resize(
        (max(1, int(ancho * escala)), max(1, int(alto * escala))),
        Image.Resampling.LANCZOS,
    )


def pegar(base, icono, x, y):
    base.paste(icono, (int(x), int(y)), icono)


def guardar(imagen, nombre):
    ruta = SALIDA / nombre
    imagen.save(ruta, "PNG", optimize=True)
    print(nombre, imagen.size)


SANS = Path("/usr/share/fonts/truetype/liberation")
CAMPO = (25, 45, 52)
ORO_CAMPO = (232, 184, 76)
CLARO = (213, 228, 226)
GRIS_CALIDO = (232, 216, 198)
TEAL_CLARO = (159, 217, 208)


def sans(peso, tamano):
    nombre = {
        "regular": "LiberationSans-Regular.ttf",
        "bold": "LiberationSans-Bold.ttf",
    }[peso]
    return ImageFont.truetype(str(SANS / nombre), tamano)


def partir_lineas(dibujo, texto, tipo, ancho):
    lineas = []
    actual = ""
    for palabra in texto.split():
        prueba = palabra if not actual else actual + " " + palabra
        if medir(dibujo, prueba, tipo)[0] <= ancho or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra
    if actual:
        lineas.append(actual)
    return lineas


def texto_rastreado(dibujo, centro_y, texto, tipo, color, rastreo, ancho):
    piezas = []
    for caracter in texto:
        piezas.append((caracter, medir(dibujo, caracter, tipo)[0]))
    total = sum(ancho_c for _, ancho_c in piezas) + rastreo * (len(piezas) - 1)
    cursor = (ancho - total) / 2
    _, alto, subida = medir(dibujo, texto, tipo)
    origen_y = centro_y - subida
    for caracter, ancho_c in piezas:
        dibujo.text((cursor, origen_y), caracter, font=tipo, fill=color)
        cursor += ancho_c + rastreo
    return alto


def recortar_a_sangre(arte, ancho, alto, ancla=0.78):
    escala = max(ancho / arte.width, alto / arte.height)
    nuevo = arte.resize(
        (max(1, round(arte.width * escala)), max(1, round(arte.height * escala))),
        Image.Resampling.LANCZOS,
    )
    izquierda = round(ancho * 0.5 - nuevo.width * 0.5)
    arriba = round(alto * ancla - nuevo.height * ancla)
    return nuevo.crop((-izquierda, -arriba, -izquierda + ancho, -arriba + alto))


def portada():
    """Miniatura de tienda. Solo lee img00-portada.png; escribe sales/cover.webp."""
    ancho, alto = 800, 1200
    venta = Image.new("RGB", (ancho, alto), CAMPO)
    dibujo = ImageDraw.Draw(venta)
    ppm = alto / 210.0
    y = 10 * ppm

    tipo_kicker = sans("bold", 16)
    y += 1 * ppm
    alto_kicker = texto_rastreado(
        dibujo, y, "DESDE TU ESPAÑOL", tipo_kicker, ORO_CAMPO, 3, ancho,
    )
    y += alto_kicker + 5 * ppm

    tipo_titulo = fuente("bold", 64)
    for linea in ("Portugués de Brasil", "para hispanohablantes"):
        _, alto_linea = texto_en(dibujo, (0, y, ancho, 62), linea, tipo_titulo, CREMA, "n")
        y += 62 * 0.96
    y += 4 * ppm - (62 - 62 * 0.96)

    tipo_sub = sans("regular", 21)
    _, alto_sub = texto_en(
        dibujo, (40, y, ancho - 80, 28),
        "Lo que ya sabes y lo que cambia", tipo_sub, CLARO, "n",
    )
    y += alto_sub + 3 * ppm
    dibujo.line((ancho / 2 - 11 * ppm, y, ancho / 2 + 11 * ppm, y), fill=ORO_CAMPO, width=4)
    y += 4 * ppm

    tipo_par = fuente("bold", 42)
    partes = [
        ("informa", GRIS_CALIDO, False),
        ("ción", GRIS_CALIDO, True),
        (" → ", ORO_CAMPO, False),
        ("informa", TEAL_CLARO, False),
        ("ção", TEAL_CLARO, True),
    ]
    anchos = [dibujo.textlength(texto, font=tipo_par) for texto, _, _ in partes]
    cursor = (ancho - sum(anchos)) / 2
    ascenso = tipo_par.getmetrics()[0]
    marcas = []
    for (texto, color, marcar), tw in zip(partes, anchos):
        dibujo.text((cursor, y), texto, font=tipo_par, fill=color)
        if marcar:
            marcas.append(dibujo.textbbox((cursor, y), texto, font=tipo_par))
        cursor += tw
    fondo = max(bb[3] for bb in marcas)
    base = fondo + 8
    for bb, (_, color, _) in zip(marcas, (p for p in partes if p[2])):
        dibujo.line((bb[0], base, bb[2], base), fill=color, width=3)
    y = base + 6
    print("portada texto hasta", round(y))

    banda = round(14 * ppm)
    y_arte = round(y + 3 * ppm)
    alto_arte = alto - banda - y_arte
    arte = Image.open(SALIDA / "img00-portada.jpg").convert("RGB")
    venta.paste(recortar_a_sangre(arte, ancho, alto_arte), (0, y_arte))
    tipo_autor = sans("bold", 22)
    texto_en(
        dibujo, (0, alto - banda, ancho, banda),
        "Pedro Corgnati", tipo_autor, CREMA,
    )
    VENTA.parent.mkdir(parents=True, exist_ok=True)
    venta.save(VENTA, "WEBP", quality=90, method=6)
    print("cover.webp", venta.size, "arte", y_arte, alto_arte, "banda", banda)


def tres_columnas():
    imagen, dibujo = lienzo(ALTO)
    tipo = fuente("regular", 48)
    tipo_marca = fuente("bold", 48)
    casi = [
        ([("fam", False), ("í", True), ("lia", False)], [("familia", False)]),
        ([("problema", False)], [("problema", False)]),
        ([("natural", False)], [("natural", False)]),
    ]
    forma = [
        ([("p", False), ("o", True), ("rta", False)], [("p", False), ("ue", True), ("rta", False)]),
        ([("f", True), ("alar", False)], [("h", True), ("ablar", False)]),
        ([("informa", False), ("ção", True)], [("informa", False), ("ción", True)]),
    ]
    sonido = [
        ([("ca", False), ("s", True), ("a", False)], "[ˈkaza]", "casa"),
        ([("t", True), ("ia", False)], "[ˈtʃia]", "tía"),
        ([("Brasi", False), ("l", True)], "[braˈziw]", "Brasil"),
    ]
    columnas = [
        (36, "Casi igual", "se lee sin esfuerzo", "par", casi),
        (528, "Cambia la forma", "suele cambiar así", "par", forma),
        (1020, "Cambia el sonido", "otra boca", "sonido", sonido),
    ]
    for x, titulo, subtitulo, modo, filas in columnas:
        tarjeta(dibujo, (x, 28, x + 480, 1048), NEUTRO, 32)
        texto_en(dibujo, (x + 16, 40, 448, 64), titulo, fuente("bold", 46), TINTA)
        texto_en(dibujo, (x + 16, 108, 448, 52), subtitulo, fuente("italic", 42), SUAVE)
        for indice, fila in enumerate(filas):
            y = 176 + indice * 280
            tarjeta(dibujo, (x + 24, y, x + 456, y + 264), BLANCO, 24)
            if modo == "par":
                portugues, espanol = fila
                texto_partes(
                    dibujo, (x + 24, y + 8, 432, 120),
                    portugues, tipo, tipo_marca, TINTA, TEAL,
                )
                texto_partes(
                    dibujo, (x + 24, y + 132, 432, 120),
                    espanol, tipo, tipo_marca, SUAVE, TERR,
                )
            else:
                portugues, ipa, espanol = fila
                texto_partes(
                    dibujo, (x + 24, y + 6, 432, 92),
                    portugues, tipo, tipo_marca, TINTA, TEAL,
                )
                texto_en(dibujo, (x + 24, y + 98, 432, 68), ipa, fuente("italic", 42), TEAL)
                texto_en(dibujo, (x + 24, y + 172, 432, 78), espanol, fuente("regular", 44), SUAVE)
    texto_en(
        dibujo, (36, 1064, 1464, 100),
        "Arriba, portugués. Abajo, español. En color, lo que cambia.",
        fuente("italic", 42), SUAVE,
    )
    guardar(imagen, "img01-lo-que-ya-sabes.png")


def vocales():
    imagen, dibujo = lienzo(ALTO)
    texto_en(dibujo, (40, 12, 1456, 58), "En la sílaba fuerte", fuente("bold", 52), TINTA)

    def fila(y, titulo, letras, abiertas, simbolos=None):
        texto_en(dibujo, (40, y, 1456, 46), titulo, fuente("italic", 42), SUAVE)
        n = len(letras)
        diametro = 124
        hueco = 14
        total = n * diametro + (n - 1) * hueco
        origen = (1536 - total) / 2
        for i, letra in enumerate(letras):
            cx = origen + i * (diametro + hueco)
            abierta = letra in abiertas
            dibujo.ellipse(
                (cx, y + 52, cx + diametro, y + 52 + diametro),
                fill=BLANCO,
                outline=ORO if abierta else TEAL,
                width=10 if abierta else 4,
            )
            texto_en(
                dibujo, (cx, y + 52, diametro, diametro),
                letra, fuente("bold", 58), TINTA,
            )
            if simbolos:
                texto_en(
                    dibujo, (cx - 10, y + 52 + diametro + 8, diametro + 20, 50),
                    simbolos[i], fuente("italic", 42), TEAL,
                )

    fila(78, "Español · cinco", ["a", "e", "i", "o", "u"], ())
    fila(
        276, "Portugués · siete",
        ["a", "é", "ê", "i", "ó", "ô", "u"], ("é", "ó"),
        ["[a]", "[ɛ]", "[e]", "[i]", "[ɔ]", "[o]", "[u]"],
    )
    texto_en(
        dibujo, (40, 524, 1456, 52),
        "é y ó, con aro, son las abiertas.",
        fuente("italic", 42), ORO,
    )

    pares = [
        (48, "Abierta", [("café", "[ɛ]"), ("avó", "[ɔ]")]),
        (792, "Cerrada", [("você", "[e]"), ("avô", "[o]")]),
    ]
    for x, titulo, palabras in pares:
        ancho = 696
        tarjeta(dibujo, (x, 592, x + ancho, 1092), NEUTRO, 28)
        texto_en(dibujo, (x + 16, 604, ancho - 32, 56), titulo, fuente("bold", 46), TINTA)
        for i, (palabra, fono) in enumerate(palabras):
            px = x + 28 + i * ((ancho - 40) / 2)
            ancho_ficha = (ancho - 72) / 2
            tarjeta(dibujo, (px, 676, px + ancho_ficha, 1068), BLANCO, 22)
            texto_en(dibujo, (px, 688, ancho_ficha, 210), palabra, fuente("bold", 68), TINTA)
            texto_en(dibujo, (px, 910, ancho_ficha, 130), fono, fuente("italic", 48), TEAL)
    texto_en(
        dibujo, (40, 1108, 1456, 60),
        "7 en la fuerte · 5 antes · 3 al final. Es un modelo, no una ley.",
        fuente("italic", 42), SUAVE,
    )
    guardar(imagen, "img02-siete-vocales.png")


def acentos():
    imagen, dibujo = lienzo(PAISAJE)
    texto_en(
        dibujo, (40, 24, 1456, 68),
        "Solo en e y en o",
        fuente("bold", 56), TINTA,
    )
    mitades = [
        (48, "agudo", "e, o abiertas", ["café", "avó", "pé"], ORO_S),
        (792, "circunflejo", "e, o cerradas", ["você", "avô"], TEAL_S),
    ]
    for x, titulo, pie, palabras, relleno in mitades:
        ancho = 696
        tarjeta(dibujo, (x, 112, x + ancho, 818), relleno, 32)
        texto_en(dibujo, (x, 134, ancho, 72), titulo, fuente("bold", 58), TINTA)
        n = len(palabras)
        ancho_ficha = 190 if n == 3 else 250
        total = n * ancho_ficha + (n - 1) * 28
        origen = x + (ancho - total) / 2
        for i, palabra in enumerate(palabras):
            fx = origen + i * (ancho_ficha + 28)
            tarjeta(dibujo, (fx, 252, fx + ancho_ficha, 592), BLANCO, 24)
            tipo = ajustar(dibujo, palabra, ancho_ficha - 16, 64, "bold", 42)
            texto_en(dibujo, (fx, 252, ancho_ficha, 340), palabra, tipo, TINTA)
        texto_en(dibujo, (x, 614, ancho, 188), pie, fuente("bold", 42), TINTA)
    texto_en(
        dibujo, (48, 852, 1440, 140),
        "En a, i y u el agudo no abre la vocal.",
        fuente("italic", 42), SUAVE,
    )
    guardar(imagen, "img03-pistas-acentos.png")


def nasal():
    imagen, dibujo = lienzo(PAISAJE)
    tarjeta(dibujo, (36, 36, 980, 988), NEUTRO, 32)
    texto_en(
        dibujo, (60, 52, 880, 64),
        "nasal, y los labios siguen abiertos",
        fuente("italic", 42), SUAVE,
    )
    texto_en(dibujo, (60, 124, 880, 170), "bem", fuente("bold", 120), TINTA)
    texto_en(dibujo, (60, 300, 880, 70), "[bẽj]", fuente("italic", 48), TEAL)
    notas = [
        "El aire también sale por la nariz.",
        "Con la -m final, los labios no se cierran.",
        "Si cierras los labios, suena extranjera.",
    ]
    for i, nota in enumerate(notas):
        y = 400 + i * 180
        tarjeta(dibujo, (72, y, 948, y + 160), BLANCO, 22)
        texto_en(dibujo, (88, y, 844, 160), nota, fuente("regular", 42), TINTA)

    tarjeta(dibujo, (1016, 36, 1500, 490), TEAL_S, 28)
    texto_en(dibujo, (1016, 52, 484, 56), "nasal", fuente("bold", 44), TEAL)
    texto_en(dibujo, (1016, 116, 484, 220), "lã", fuente("bold", 120), TINTA)
    texto_en(dibujo, (1016, 360, 484, 90), "lana", fuente("italic", 44), SUAVE)

    tarjeta(dibujo, (1016, 520, 1500, 988), BLANCO, 28, LINEA, 3)
    texto_en(dibujo, (1016, 540, 484, 56), "oral", fuente("bold", 44), TINTA)
    texto_en(dibujo, (1016, 610, 484, 220), "lá", fuente("bold", 120), TINTA)
    texto_en(dibujo, (1016, 860, 484, 90), "allá", fuente("italic", 44), SUAVE)
    guardar(imagen, "img04-vocal-nasal.png")


def sonidos():
    imagen, dibujo = lienzo(ALTO)
    fichas = [
        ("t y d antes de i", "tia · cidade", ["t como «ch»", "d como «dy»"]),
        ("r fuerte", "carro", ["como una j suave"]),
        ("l al final", "Brasil", ["se oye u"]),
        ("s y ç", "casa / caça", ["casa con [z]", "caça con [s]"]),
        ("j y ch", "hoje · chuva", ["ninguna es la jota española"]),
        ("nh y lh", "banho · filho", ["nh como ñ", "lh, un solo sonido"]),
    ]
    for i, (titulo, ejemplo, pistas) in enumerate(fichas):
        columna = i % 2
        fila = i // 2
        x = 32 + columna * 752
        y = 24 + fila * 386
        tarjeta(dibujo, (x, y, x + 720, y + 370), NEUTRO, 28)
        texto_en(dibujo, (x + 24, y + 16, 672, 56), titulo, fuente("bold", 44), TINTA)
        texto_en(
            dibujo, (x + 24, y + 78, 672, 124),
            ejemplo, ajustar(dibujo, ejemplo, 660, 64, "bold", 42), TEAL,
        )
        if len(pistas) == 1:
            texto_en(dibujo, (x + 24, y + 230, 672, 110), pistas[0], fuente("regular", 42), TINTA)
        else:
            texto_en(dibujo, (x + 24, y + 214, 672, 64), pistas[0], fuente("regular", 42), TINTA)
            texto_en(dibujo, (x + 24, y + 282, 672, 68), pistas[1], fuente("regular", 42), TINTA)
    guardar(imagen, "img05-sonidos-nuevos.png")


def fila_falso_amigo(base, dibujo, y, palabra, icono, significado, matiz):
    alto = 268
    tarjeta(dibujo, (28, y, 1508, y + alto), BLANCO, 28)
    tarjeta(dibujo, (44, y + 14, 640, y + alto - 14), TEAL_S, 22)
    texto_en(
        dibujo, (60, y + 22, 564, 50),
        "palabra portuguesa", fuente("italic", 42), TEAL,
    )
    texto_en(dibujo, (60, y + 78, 564, 160), palabra, fuente("bold", 64), TEAL)
    if icono is not None:
        figura = encajar(icono, 210, 210)
        pegar(base, figura, 668, y + (alto - figura.height) / 2)
    else:
        texto_en(dibujo, (648, y + 40, 200, alto - 80), "sin dibujo", fuente("italic", 42), SUAVE)
    tarjeta(dibujo, (880, y + 14, 1492, y + alto - 14), TERR_S, 22)
    texto_en(dibujo, (900, y + 20, 572, 50), "significa", fuente("italic", 42), TERR, "w")
    texto_en(dibujo, (900, y + 74, 572, 64), significado, fuente("bold", 46), TINTA, "w")
    tipo_matiz = fuente("italic", 42)
    lineas = partir_lineas(dibujo, matiz, tipo_matiz, 560)
    for i, linea in enumerate(lineas):
        texto_en(
            dibujo, (900, y + 148 + i * 50, 572, 48),
            linea, tipo_matiz, SUAVE, "w",
        )


def falsos_amigos():
    imagen, dibujo = lienzo(PAISAJE)
    presunto = cargar_icono("presunto.png")
    borracha = cargar_icono("borracha.png")
    fila_falso_amigo(
        imagen, dibujo, 16, "presunto", presunto, "jamón cocido",
        "A secas es jamón cocido; el curado suele ser presunto cru.",
    )
    fila_falso_amigo(
        imagen, dibujo, 298, "borracha", borracha, "goma de borrar",
        "no es quien bebió de más",
    )
    fila_falso_amigo(imagen, dibujo, 580, "cachorro", None, "perro", "no es la cría")
    texto_en(
        dibujo, (32, 868, 1472, 130),
        "A la derecha, lo que significa en español.",
        fuente("italic", 42), SUAVE,
    )
    guardar(imagen, "img06-antivirus-falsos-amigos.png")


def ficha_palabra(base, dibujo, caja, palabra, glosa, icono=None):
    x, y, w, h = caja
    tarjeta(dibujo, (x, y, x + w, y + h), BLANCO, 22)
    tipo_glo = fuente("italic", 42)
    lineas = partir_lineas(dibujo, glosa, tipo_glo, w - 32)
    if icono is not None:
        tipo_pal = fuente("bold", 46)
        bb = dibujo.textbbox((0, 0), palabra, font=tipo_pal)
        alto_pal = bb[3] - bb[1]
        alto_glo = 48 * len(lineas)
        hueco_icono = 16
        bloque = hueco_icono + alto_pal + 8 + alto_glo
        max_h = h - 24 - bloque
        figura = encajar(icono, w - 36, max(1, int(max_h)))
        grupo = figura.height + bloque
        top = y + (h - grupo) / 2
        pegar(base, figura, x + (w - figura.width) / 2, top)
        y_tinta = top + figura.height + hueco_icono
        tw = bb[2] - bb[0]
        dibujo.text(
            (x + (w - tw) / 2 - bb[0], y_tinta - bb[1]),
            palabra, font=tipo_pal, fill=TEAL,
        )
        for i, linea in enumerate(lineas):
            texto_en(
                dibujo, (x + 8, y_tinta + alto_pal + 8 + i * 48, w - 16, 46),
                linea, tipo_glo, SUAVE,
            )
        if y_tinta - (top + figura.height) < 12:
            raise RuntimeError("hueco insuficiente en %s" % palabra)
    else:
        tipo_pal = fuente("bold", 52)
        bb = dibujo.textbbox((0, 0), palabra, font=tipo_pal)
        alto_pal = bb[3] - bb[1]
        alto_glo = 50 * len(lineas)
        grupo = alto_pal + 16 + alto_glo
        top = y + (h - grupo) / 2
        tw = bb[2] - bb[0]
        dibujo.text(
            (x + (w - tw) / 2 - bb[0], top - bb[1]),
            palabra, font=tipo_pal, fill=TEAL,
        )
        for i, linea in enumerate(lineas):
            texto_en(
                dibujo, (x + 8, top + alto_pal + 16 + i * 50, w - 16, 48),
                linea, tipo_glo, SUAVE,
            )


def sin_cognado():
    imagen, dibujo = lienzo(PAISAJE)
    janela = cargar_icono("janela.png")
    cadeira = cargar_icono("cadeira.png")
    rua = cargar_icono("rua.png")
    grupos = [
        (32, "Objetos y lugares", [
            ("janela", "ventana", janela),
            ("cadeira", "silla", cadeira),
            ("rua", "calle", rua),
        ]),
        (528, "Verbos", [
            ("achar", "pensar o encontrar", None),
            ("ficar", "quedarse, quedar, ponerse", None),
            ("morar", "vivir en un lugar", None),
        ]),
        (1024, "Palabras cortas", [
            ("até", "hasta", None),
            ("ninguém", "nadie", None),
            ("chato", "aburrido, pesado", None),
        ]),
    ]
    for x, titulo, fichas in grupos:
        ancho = 480
        tarjeta(dibujo, (x, 24, x + ancho, 1000), NEUTRO, 28)
        texto_en(dibujo, (x, 36, ancho, 60), titulo, fuente("bold", 44), TINTA)
        n = len(fichas)
        alto = (850 / n) - 16
        for i, (palabra, glosa, icono) in enumerate(fichas):
            y = 112 + i * (alto + 16)
            ficha_palabra(imagen, dibujo, (x + 20, y, ancho - 40, alto), palabra, glosa, icono)
    guardar(imagen, "img07-palabras-sin-cognado.png")


def dibujar_linea_mixta(dibujo, x, y, trozos, tipo, tipo_verbo, color_verbo):
    cursor = x
    for texto, es_verbo in trozos:
        tipo_uso = tipo_verbo if es_verbo else tipo
        color = color_verbo if es_verbo else TINTA
        dibujo.text((cursor, y), texto, font=tipo_uso, fill=color)
        cursor += dibujo.textlength(texto, font=tipo_uso)


def futuro():
    imagen, dibujo = lienzo(ALTO)
    tipo = fuente("italic", 46)
    tipo_verbo = fuente("bolditalic", 50)
    frases = [
        ("quando", [
            [("Quando você ", False), ("chegar,", True), (" me liga.", False)],
        ]),
        ("se", [
            [("Se eu ", False), ("puder,", True), (" vou com você.", False)],
        ]),
        ("assim que", [
            [("Assim que ele ", False), ("terminar", True)],
            [("o trabalho, podemos sair.", False)],
        ]),
    ]
    texto_en(dibujo, (36, 24, 1464, 80), "Solo si todavía no pasó", fuente("bold", 52), TINTA)
    for i, (disparador, lineas) in enumerate(frases):
        y = 124 + i * 268
        tarjeta(dibujo, (36, y, 1500, y + 252), NEUTRO, 28)
        tarjeta(dibujo, (56, y + 24, 380, y + 228), ORO_S, 22)
        texto_en(
            dibujo, (56, y + 24, 324, 204),
            disparador, ajustar(dibujo, disparador, 300, 48, "bold", 42), ORO,
        )
        y_frase = y + 36
        for linea in lineas:
            dibujar_linea_mixta(dibujo, 410, y_frase, linea, tipo, tipo_verbo, TEAL)
            y_frase += 68
        texto_en(dibujo, (410, y_frase + 8, 1060, 56), "todavía no pasó", fuente("italic", 42), SUAVE, "w")
    tarjeta(dibujo, (36, 950, 1500, 1148), BLANCO, 28, LINEA, 3)
    texto_en(dibujo, (56, 968, 1420, 56), "Hábito real · indicativo", fuente("bold", 42), ORO, "w")
    texto_en(
        dibujo, (56, 1040, 1420, 80),
        "Se chove, eu fico em casa.",
        fuente("italic", 44), TEAL, "w",
    )
    guardar(imagen, "img08-futuro-subjuntivo.png")


def frase_color(dibujo, caja, partes):
    """Partes (texto, tipo, color) en una línea, alineadas por la base."""
    x, y, w, h = caja
    anchos = []
    ascensos = []
    descensos = []
    for texto, tipo, _color in partes:
        anchos.append(dibujo.textlength(texto, font=tipo))
        ascenso, descenso = tipo.getmetrics()
        ascensos.append(ascenso)
        descensos.append(descenso)
    ascenso = max(ascensos)
    descenso = max(descensos)
    base = y + (h - (ascenso + descenso)) / 2 + ascenso
    cursor = x + (w - sum(anchos)) / 2
    for (texto, tipo, color), tw, asc in zip(partes, anchos, ascensos):
        dibujo.text((cursor, base - asc), texto, font=tipo, fill=color)
        cursor += tw


def pronombres():
    imagen, dibujo = lienzo(PAISAJE)
    tipo_grande = fuente("bold", 76)
    tipo_resto = fuente("bold", 46)
    tarjeta(dibujo, (32, 24, 752, 520), TEAL_S, 32)
    texto_en(dibujo, (48, 40, 688, 52), "portugués de Brasil", fuente("bold", 44), TEAL)
    texto_en(dibujo, (48, 98, 688, 50), "natural al hablar", fuente("italic", 42), SUAVE)
    tarjeta(dibujo, (64, 164, 720, 360), BLANCO, 24)
    frase_color(dibujo, (80, 174, 624, 176), [
        ("Me", tipo_grande, TEAL),
        (" dá um café", tipo_resto, TINTA),
    ])
    texto_en(dibujo, (48, 380, 688, 110), "Me dá um café.", fuente("italic", 44), TINTA)

    tarjeta(dibujo, (784, 24, 1504, 520), TERR_S, 32)
    texto_en(dibujo, (800, 40, 688, 52), "español", fuente("bold", 44), TERR)
    texto_en(dibujo, (800, 98, 688, 50), "en el pedido", fuente("italic", 42), SUAVE)
    tarjeta(dibujo, (816, 164, 1472, 360), BLANCO, 24)
    frase_color(dibujo, (832, 174, 624, 176), [
        ("Da", tipo_grande, TINTA),
        ("me", tipo_grande, TERR),
        (" un café", tipo_resto, TINTA),
    ])
    texto_en(dibujo, (800, 380, 688, 110), "Dame un café.", fuente("italic", 44), TINTA)

    texto_en(
        dibujo, (40, 560, 1456, 200),
        "Delante, en Brasil, es lo natural al hablar.\nEn el pedido español va pegado. No es una prohibición.",
        fuente("italic", 42), SUAVE,
    )
    guardar(imagen, "img09-pronombres.png")


def trampas():
    imagen, dibujo = lienzo((1536, 880))
    pan = cargar_icono("pão.png")
    columnas = [
        (32, "ir sin a", "Nada entre ir y el infinitivo.", "Vou comprar pão"),
        (528, "gostar de", "El de no se cae.", "Gosto de café"),
        (1024, "contracciones", "La preposición se funde.", "Moro no Rio"),
    ]
    tipo_pista = fuente("italic", 42)
    for x, titulo, pista, ejemplo in columnas:
        tarjeta(dibujo, (x, 20, x + 480, 430), NEUTRO, 28)
        texto_en(dibujo, (x + 16, 32, 448, 60), titulo, fuente("bold", 46), TINTA)
        lineas = partir_lineas(dibujo, pista, tipo_pista, 448)
        for i, linea in enumerate(lineas):
            texto_en(dibujo, (x + 16, 100 + i * 48, 448, 46), linea, tipo_pista, SUAVE)
        if titulo == "ir sin a":
            figura = encajar(pan, 128, 96)
            pegar(imagen, figura, x + (480 - figura.width) / 2, 168)
            y_ejemplo = 276
        else:
            y_ejemplo = 210
        tarjeta(dibujo, (x + 28, y_ejemplo, x + 452, y_ejemplo + 124), BLANCO, 22)
        texto_en(
            dibujo, (x + 28, y_ejemplo, 424, 124),
            ejemplo, ajustar(dibujo, ejemplo, 400, 48, "bold", 42), TEAL,
        )
    formas = [
        ("em", "o", "no"),
        ("de", "o", "do"),
        ("em", "a", "na"),
        ("de", "a", "da"),
        ("a", "a", "à"),
        ("por", "o", "pelo"),
    ]
    for i, (a, b, resultado) in enumerate(formas):
        col = i % 3
        fil = i // 3
        x = 32 + col * 504
        y = 450 + fil * 96
        tarjeta(dibujo, (x, y, x + 488, y + 84), BLANCO, 18)
        texto_en(
            dibujo, (x, y, 488, 84),
            "%s + %s  =  %s" % (a, b, resultado),
            fuente("bold", 44), TINTA,
        )
    tarjeta(dibujo, (32, 656, 1504, 856), ORO_S, 24)
    texto_en(dibujo, (52, 672, 1400, 72), "no  =  en el", fuente("bold", 48), TINTA)
    texto_en(
        dibujo, (52, 756, 1400, 80),
        "La negación es não.   Estou no carro  =  estoy en el carro.",
        fuente("italic", 42), SUAVE,
    )
    guardar(imagen, "img10-trampas-pequenas.png")


def tratamiento():
    imagen, dibujo = lienzo(PAISAJE)
    columnas = [
        (32, "você", "entre iguales,\nen todo Brasil", "você quer", "El tú de todos los días."),
        (528, "o senhor\na senhora", "si el trato\nes de respeto", "no por la edad sola", "El contexto decide."),
        (
            1024, "tu", "se oye en algunas regiones",
            "Sur, Nordeste,\nNorte y Río de Janeiro",
            "São Paulo: casi solo você.",
        ),
    ]
    for x, forma, pista, detalle, cierre in columnas:
        tarjeta(dibujo, (x, 36, x + 480, 900), NEUTRO, 28)
        texto_en(dibujo, (x + 16, 52, 448, 200), forma, fuente("bold", 56), TINTA)
        texto_en(dibujo, (x + 16, 268, 448, 160), pista, fuente("italic", 42), SUAVE)
        tarjeta(dibujo, (x + 28, 460, x + 452, 700), BLANCO, 20)
        texto_en(dibujo, (x + 28, 460, 424, 240), detalle, fuente("regular", 42), TINTA)
        texto_en(dibujo, (x + 16, 720, 448, 150), cierre, fuente("italic", 42), SUAVE)
    texto_en(
        dibujo, (32, 920, 1472, 80),
        "Tres situaciones, no una escalera.",
        fuente("italic", 42), SUAVE,
    )
    guardar(imagen, "img11-tratamiento.png")


def mapa_tu():
    """V8-02. Mapa esquemático de Brasil: dónde se oye tu, dónde casi solo você."""
    imagen, dibujo = lienzo(PAISAJE)
    tipo_reg = fuente("bold", 48)
    tipo_etq = fuente("regular", 42)
    tipo_it = fuente("italic", 42)
    tipo_nota = fuente("italic", 40)

    def pildora(cx, cy, partes):
        anchos = [dibujo.textlength(t, font=f) for t, f, _c in partes]
        ancho = int(sum(anchos)) + 56
        alto = 74
        tarjeta(dibujo, (cx - ancho / 2, cy - alto / 2, cx + ancho / 2, cy + alto / 2),
                BLANCO, 26, LINEA, 2)
        frase_color(dibujo, (cx - ancho / 2, cy - alto / 2, ancho, alto), partes)

    def rotulo(cx, cy, texto, tipo, color, ancho_caja):
        texto_en(dibujo, (cx - ancho_caja / 2, cy - 34, ancho_caja, 68), texto, tipo, color)

    texto_en(dibujo, (36, 22, 1464, 66), "¿Dónde se oye tu?",
             fuente("bold", 56), TINTA)

    regiones = [
        ("centro-oeste", [(655, 445), (700, 560), (620, 700), (402, 746), (232, 702),
                          (142, 622), (96, 522), (152, 386), (252, 406), (372, 432),
                          (520, 452)], BLANCO),
        ("norte", [(78, 352), (124, 244), (286, 182), (505, 163), (702, 176),
                   (775, 225), (726, 302), (668, 372), (655, 445), (520, 452),
                   (372, 432), (252, 406), (152, 386)], TEAL_S),
        ("nordeste", [(775, 225), (862, 218), (936, 298), (1018, 352), (950, 418),
                      (876, 472), (858, 540), (700, 560), (655, 445), (668, 372),
                      (726, 302)], TEAL_S),
        ("sur", [(620, 700), (644, 762), (712, 786), (688, 852), (600, 908),
                 (478, 932), (332, 892), (258, 806), (232, 702), (402, 746)], TEAL_S),
        ("sao-paulo", [(700, 560), (832, 586), (790, 668), (712, 786), (644, 762),
                       (620, 700)], NEUTRO),
        ("rio", [(832, 586), (860, 538), (872, 596), (856, 636), (808, 658),
                 (790, 668)], TEAL_S),
    ]
    for _nombre, puntos, relleno in regiones:
        dibujo.polygon(puntos, fill=relleno)
    for _nombre, puntos, _relleno in regiones:
        dibujo.line(puntos + [puntos[0]], fill=SUAVE, width=3, joint="curve")

    tag_tu = [("se oye ", tipo_etq, TINTA), ("tu", tipo_it, TEAL)]
    tag_voce = [("casi solo ", tipo_etq, TINTA), ("você", tipo_it, TEAL)]

    rotulo(420, 285, "Norte", tipo_reg, TINTA, 260)
    pildora(420, 372, tag_tu)
    rotulo(796, 325, "Nordeste", tipo_reg, TINTA, 260)
    pildora(796, 400, tag_tu)
    rotulo(400, 585, "Centro-Oeste", fuente("bold", 44), TINTA, 300)
    rotulo(388, 852, "Sur", tipo_reg, TINTA, 120)
    pildora(530, 852, tag_tu)
    texto_en(dibujo, (640, 620, 130, 122), "São\nPaulo", fuente("bold", 46), TINTA)

    dibujo.line((864, 592, 884, 596), fill=SUAVE, width=3)
    texto_en(dibujo, (885, 556, 160, 88), "Río de\nJaneiro", fuente("bold", 44), TINTA)
    dibujo.line((850, 634, 874, 668), fill=SUAVE, width=3)
    pildora(965, 700, tag_tu)
    dibujo.line((788, 700, 806, 756), fill=SUAVE, width=3)
    pildora(948, 792, tag_voce)

    tarjeta(dibujo, (1120, 140, 1496, 676), NEUTRO, 28)
    texto_en(dibujo, (1144, 156, 328, 56), "Claves", fuente("bold", 44), TINTA, "w")
    claves = [
        (246, TEAL_S, None, tag_tu),
        (330, NEUTRO, LINEA, tag_voce),
        (414, BLANCO, LINEA, [("sin marca (F63)", tipo_etq, TINTA)]),
    ]
    for y, relleno, borde, partes in claves:
        tarjeta(dibujo, (1144, y, 1188, y + 44), relleno, 8, borde, 2)
        anchos = [dibujo.textlength(t, font=f) for t, f, _c in partes]
        frase_color(dibujo, (1200, y - 10, sum(anchos), 64), partes)
    dibujo.line((1144, 496, 1472, 496), fill=LINEA, width=2)
    texto_en(dibujo, (1144, 516, 328, 52), "Nordeste", fuente("bold", 42), TINTA, "w")
    texto_en(dibujo, (1144, 566, 328, 100), "menos buena\nparte de Bahía",
             tipo_nota, SUAVE, "w")

    pie = "Esquema simplificado según F63; el uso real varía por ciudad, edad y relación."
    texto_en(dibujo, (36, 966, 1464, 46), pie,
             ajustar(dibujo, pie, 1464, 42, "italic", 38), SUAVE)
    guardar(imagen, "img13-mapa-tu.png")


def plan():
    imagen, dibujo = lienzo(ALTO)
    texto_en(dibujo, (32, 16, 1472, 58), "Treinta días", fuente("bold", 46), TINTA)
    semanas = [
        ("Primera", "sonidos"),
        ("Segunda", "palabras"),
        ("Tercera", "gramática"),
        ("Cuarta", "habla"),
    ]
    for i, (nombre, foco) in enumerate(semanas):
        y = 88 + i * 168
        tarjeta(dibujo, (32, y, 390, y + 152), NEUTRO, 20)
        texto_en(dibujo, (32, y + 8, 358, 72), nombre, fuente("bold", 44), TINTA)
        texto_en(dibujo, (32, y + 78, 358, 64), foco, fuente("italic", 44), SUAVE)
        for dia in range(7):
            x = 410 + dia * 158
            numero = str(i * 7 + dia + 1)
            tarjeta(dibujo, (x, y + 16, x + 142, y + 136), BLANCO, 16)
            texto_en(dibujo, (x, y + 16, 142, 120), numero, fuente("bold", 52), TINTA)
    y = 88 + 4 * 168
    tarjeta(dibujo, (32, y, 390, y + 152), ORO_S, 20)
    texto_en(dibujo, (32, y + 8, 358, 72), "Cierre", fuente("bold", 44), TINTA)
    texto_en(dibujo, (32, y + 78, 358, 64), "el mes", fuente("italic", 42), SUAVE)
    for indice, numero in enumerate(("29", "30")):
        x = 410 + indice * 158
        tarjeta(dibujo, (x, y + 16, x + 142, y + 136), BLANCO, 16)
        texto_en(dibujo, (x, y + 16, 142, 120), numero, fuente("bold", 52), TINTA)
    texto_en(
        dibujo, (740, y + 16, 760, 120),
        "Seguir después es opcional.",
        fuente("italic", 44), SUAVE, "w",
    )
    pasos = ["Recordar", "Practicar", "Anotar"]
    for i, nombre in enumerate(pasos):
        x = 32 + i * 500
        tarjeta(dibujo, (x, 1000, x + 460, 1148), NEUTRO, 24)
        texto_en(dibujo, (x, 1000, 460, 148), nombre, fuente("bold", 44), TINTA)
    guardar(imagen, "img12-plan-30-dias.png")


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    portada()
    tres_columnas()
    vocales()
    acentos()
    nasal()
    sonidos()
    falsos_amigos()
    sin_cognado()
    futuro()
    pronombres()
    trampas()
    tratamiento()
    mapa_tu()
    plan()


if __name__ == "__main__":
    main()
