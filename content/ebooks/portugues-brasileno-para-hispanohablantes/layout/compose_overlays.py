#!/usr/bin/env python3
"""Compone las escenas R1 y los objetos R2 del manifiesto imagegen.

No escribe nada para una fuente ausente. --check solo informa y nunca crea
carpetas, backups ni salidas. --book permite probar una raiz alternativa.
"""

import argparse
import hashlib
import os
import re
import shutil
import sys
from pathlib import Path

import yaml
from PIL import Image, ImageDraw

from render_figures import (
    FUENTES,
    NEUTRO,
    SANS,
    TERR,
    TEAL,
    TINTA,
    fuente,
    partir_lineas,
    sans,
)

LIBRO = Path(__file__).resolve().parent.parent
PT_MIN_MM = 8 * 25.4 / 72

HTML_OVERLAY = {
    "V9-01",
    *(f"V3-06-{escena}-{numero}" for escena in ("lanchonete", "papelaria", "oficina") for numero in range(1, 4)),
    *(f"V5-06-{numero}" for numero in range(1, 5)),
    *(f"V6-03-{numero}" for numero in range(1, 3)),
    *(f"V8-05-{escena}-{numero}" for escena in ("ayuda", "comida", "colega", "negativa") for numero in range(1, 4)),
}

R2_NUEVOS = {
    "OBJ-carro-novo": "objetos/carro-novo.png",
    "OBJ-casa-nova": "objetos/casa-nova.png",
    "OBJ-porco": "objetos/porco.png",
    "OBJ-porcos": "objetos/porcos.png",
    "OBJ-etiqueta-preco": "objetos/etiqueta-preco.png",
    "OBJ-mao-apontando": "objetos/mao-apontando.png",
}

R2_CONSERVAR = {
    "OBJ-copo-agua": "objetos/copo.png",
    "OBJ-predio-escritorio": "objetos/predio.png",
    "OBJ-olho": "objetos/olho.png",
    "OBJ-novelo-la": "objetos/la.png",
    "OBJ-doce": "objetos/doce.png",
    "OBJ-relogio-12": "objetos/relogio.png",
    "OBJ-banho": "objetos/banho.png",
    "OBJ-pneu": "objetos/pneu.png",
    "OBJ-xicara": "objetos/xicara.png",
    "OBJ-taca": "objetos/taca.png",
    "OBJ-polvo": "objetos/polvo.png",
    "OBJ-cachorro-adulto": "objetos/cachorro.png",
    "OBJ-rato": "objetos/rato.png",
    "OBJ-oficina": "objetos/oficina.png",
    "OBJ-leite": "objetos/leite.png",
    "OBJ-mala": "objetos/mala.png",
    "OBJ-arvore": "objetos/arvore.png",
    "OBJ-nariz": "objetos/nariz.png",
    "OBJ-cafezinho": "objetos/cafezinho.png",
    "OBJ-tv": "objetos/televisao.png",
    "OBJ-presunto": "objetos/presunto.png",
    "OBJ-borracha": "objetos/borracha.png",
    "OBJ-janela": "objetos/janela.png",
    "OBJ-cadeira": "objetos/cadeira.png",
    "OBJ-rua": "objetos/rua.png",
    "OBJ-pao": "objetos/pao.png",
    "OBJ-ponte": "objetos/ponte.png",
}

R2_SIN_USO = {
    "OBJ-cidade": "la sección trabaja el sonido, no el significado de ciudad",
    "OBJ-calendario-hoje": "hoje ya está en la apertura V0-01; otro calendario sería decorativo",
    "OBJ-chuva": "la lluvia ya cumple una función en las escenas V5-03a/b",
    "OBJ-sal": "la escena V3-04-pegar-escola ya ilustra pegar; no hace falta otra ficha",
    "OBJ-chave": "V6-04 es un diagrama SVG fuera de este manifiesto",
    "OBJ-despertador": "el despertador ya forma parte de la escena V3-04-acordar",
}


def salida(nombre, *elementos, mm=70, formato="JPEG", tamano=None):
    return {
        "name": nombre,
        "items": list(elementos),
        "mm": mm,
        "format": formato,
        "size": tamano,
    }


def rotulo(pt, es=None, zona="bottom"):
    return {"kind": "label", "text": pt, "es": es, "zone": zona}


def globo(pt, quien=None, zona="top", altura=None):
    return {
        "kind": "speech", "text": pt, "speaker": quien,
        "zone": zona, "height": altura,
    }


def contraste(pt, marca, color):
    return {"kind": "compare", "text": pt, "mark": marca, "color": color, "zone": "top"}


def ondas():
    return {"kind": "waves", "zone": "top"}


ESPECIAL = {
    "IMG00": [salida("img00-portada.png", mm=140, formato="PNG", tamano=(1664, 2496))],
    "V0-01": [salida("v0-01.jpg", rotulo("informação", "información"), rotulo("farmácia", "farmacia"), rotulo("padaria", "panadería"), rotulo("hoje", "¿?"), mm=104)],
    "V1-01": [salida("v1-01.jpg", rotulo("avó", "abuela", "top"), rotulo("avô", "abuelo", "top"), mm=104)],
    "V2-01": [salida("v2-01.jpg", globo("Bom dia!", "Dona Cida"), rotulo("pão", "pan"), mm=104)],
    "V3-01": [salida("v3-01.jpg", globo("Tem sanduíche de presunto?", "Lucía"), mm=104)],
    "V4-01": [salida("v4-01.jpg", rotulo("janela", "ventana"), rotulo("cadeira", "silla"), rotulo("rua", "calle"), mm=104)],
    "V5-01": [salida("v5-01.jpg", globo("Quando você chegar, me liga.", "Thiago, al teléfono"), mm=104)],
    "V6-01": [salida("v6-01.jpg", globo("Me dá um café?", "Thiago"), mm=104)],
    "V7-01": [salida("v7-01.jpg", contraste("Vou a comprar pão", "error", TERR), contraste("Vou comprar pão", "correct", TEAL), mm=104)],
    "V7-02": [salida("v7-02.jpg", globo("Estou perdida!", "Lucía"), rotulo("O banco fica perto."), rotulo("O banco é perto."), mm=104)],
    "V8-01": [salida("v8-01.jpg", globo("O senhor sabe onde fica a estação?", "Lucía"), mm=104)],
    "V9-01": [salida("v9-01.jpg", mm=104)],
    "V0-03": [
        salida("v0-03.jpg", mm=104),
        salida("v0-03-solucion.jpg", rotulo("prédios", "edificios"), rotulo("lua", "luna"), rotulo("ruas", "calles"), rotulo("comida", "comida"), mm=104),
    ],
    "V0-04a": [salida("v0-04-nao-entendi.jpg", globo("Não entendi.", zona="bottom", altura=0.30), mm=32)],
    "V0-04b": [salida("v0-04-repetir.jpg", globo("Pode repetir, por favor?", zona="bottom", altura=0.30), mm=32)],
    "V0-04c": [salida("v0-04-devagar.jpg", globo("Pode falar mais devagar?", zona="bottom", altura=0.30), mm=32)],
    "V0-04d": [salida("v0-04-banheiro.jpg", globo("Onde fica o banheiro?", zona="bottom", altura=0.30), mm=32)],
    "V0-04e": [salida("v0-04-ajuda.jpg", globo("Você pode me ajudar?", zona="bottom", altura=0.30), mm=32)],
    "V0-04f": [salida("v0-04-obrigada.jpg", globo("Obrigado. / Obrigada.", zona="bottom", altura=0.30), mm=32)],
    "V2-06": [salida("v2-06-garganta.jpg", ondas(), rotulo("casa", "[ˈkaza]"), mm=104)],
    "V4-04a": [salida("v4-04-cade.jpg", globo("Cadê meu celular?", "Thiago", altura=0.24), mm=48)],
    "V4-04b": [salida("v4-04-onde-fica.jpg", globo("Onde fica o banco?", "Lucía", zona="bottom", altura=0.24), mm=48)],
    "V4-06a": [salida("v4-06-a-gente.jpg", rotulo("a gente", "= nosotros"), mm=48)],
    "V4-06b": [salida("v4-06-as-pessoas.jpg", rotulo("as pessoas", "= la gente"), mm=48)],
    "V5-03a": [salida("v5-03-habito.jpg", globo("Se chove, eu fico em casa.", zona="bottom", altura=0.24), mm=48)],
    "V5-03b": [salida("v5-03-amanha.jpg", globo("Se chover amanhã, eu fico em casa.", zona="bottom", altura=0.24), mm=48)],
    "V6-05": [salida("v6-05-presente.jpg", globo("Comprei um presente pra você.", "Thiago"), mm=104)],
    "V7-06a": [salida("v7-06-mercado.jpg", globo("Tem um mercado perto."), mm=48)],
    "V7-06b": [salida("v7-06-carro.jpg", globo("Eu tenho um carro.", "Lucía", zona="bottom", altura=0.24), mm=48)],
    "V7-08": [salida("v7-08-assistir.jpg", globo("Assisti o filme.", zona="bottom", altura=0.24), mm=104)],
}


def salidas_para(entrada):
    image_id = entrada["id"]
    if entrada["register"] == "R2":
        if image_id in R2_NUEVOS:
            return [salida(R2_NUEVOS[image_id], formato="PNG")]
        return []
    if image_id.startswith("CAST-"):
        return []
    if image_id in ESPECIAL:
        return ESPECIAL[image_id]
    return [salida(Path(entrada["file"]).stem + ".jpg")]


def destino_conservado(image_id):
    return R2_CONSERVAR.get(image_id)


def minimo_px(ancho, mm):
    return max(1, round(PT_MIN_MM * ancho / mm))


def caja_px(caja, tamano):
    x, y, w, h = caja
    ancho, alto = tamano
    return (round(x * ancho), round(y * alto), round(w * ancho), round(h * alto))


def cajas_elementos(elementos, tamano):
    agrupados = {}
    for elemento in elementos:
        if elemento["kind"] != "waves":
            agrupados.setdefault((elemento["zone"], elemento["kind"]), []).append(elemento)
    resultado = []
    ancho, alto = tamano
    paisaje = ancho > alto
    for (zona, kind), grupo in agrupados.items():
        if kind == "compare":
            for indice, elemento in enumerate(grupo):
                y = 0.035 + indice * 0.145
                resultado.append((elemento, (0.06, y, 0.88, 0.13)))
            continue
        if kind == "speech" and len(grupo) == 1:
            elemento = grupo[0]
            altura = elemento.get("height") or (0.24 if paisaje else 0.30)
            y = 0.035 if zona == "top" else 0.965 - altura
            resultado.append((elemento, (0.06, y, 0.88, altura)))
            continue
        cantidad = len(grupo)
        margen = 0.035
        hueco = 0.014
        altura = 0.18 if paisaje else 0.22
        y = 0.035 if zona == "top" else 0.965 - altura
        ancho_caja = (1 - 2 * margen - hueco * (cantidad - 1)) / cantidad
        for indice, elemento in enumerate(grupo):
            x = margen + indice * (ancho_caja + hueco)
            resultado.append((elemento, (x, y, ancho_caja, altura)))
    return resultado


def fuente_ajustada(dibujo, texto, peso, inicio, minimo, ancho):
    for tamano in range(inicio, minimo - 1, -2):
        tipo = fuente(peso, tamano)
        if dibujo.textlength(texto, font=tipo) <= ancho:
            return tipo
    raise ValueError(f"texto no cabe en una línea: {texto}")


def bloque_ajustado(dibujo, texto, inicio, minimo, ancho, alto, peso="italic", speaker=None):
    for tamano in range(inicio, minimo - 1, -2):
        tipo = fuente(peso, tamano)
        lineas = partir_lineas(dibujo, texto, tipo, ancho)
        if any(dibujo.textlength(linea, font=tipo) > ancho for linea in lineas):
            continue
        tipo_quien = None
        alto_quien = 0
        if speaker:
            tamano_quien = max(minimo, round(tamano * 0.68))
            tipo_quien = sans("bold", tamano_quien)
            if dibujo.textlength(speaker, font=tipo_quien) > ancho:
                continue
            alto_quien = round(tamano_quien * 1.2) + round(tamano * 0.18)
        alto_lineas = round(tamano * 1.18) * len(lineas)
        if alto_quien + alto_lineas <= alto:
            return tipo, lineas, round(tamano * 1.18), tipo_quien, alto_quien
    raise ValueError(f"globo sin espacio tipográfico: {texto}")


def dibujar_marca(dibujo, caja, marca, color):
    x, y, w, h = caja
    lado = min(h * 0.36, w * 0.08)
    cx = x + lado * 0.9
    cy = y + h / 2
    grosor = max(3, round(lado * 0.13))
    if marca == "correct":
        puntos = [(cx - lado * 0.48, cy), (cx - lado * 0.10, cy + lado * 0.36), (cx + lado * 0.55, cy - lado * 0.40)]
        dibujo.line(puntos, fill=color, width=grosor, joint="curve")
    else:
        dibujo.line((cx - lado * 0.42, cy - lado * 0.42, cx + lado * 0.42, cy + lado * 0.42), fill=color, width=grosor)
        dibujo.line((cx + lado * 0.42, cy - lado * 0.42, cx - lado * 0.42, cy + lado * 0.42), fill=color, width=grosor)


def dibujar_tarjeta(imagen, dibujo, elemento, caja, mm):
    x, y, w, h = caja
    dibujo.rounded_rectangle((x, y, x + w, y + h), radius=max(12, round(h * 0.12)), fill=NEUTRO + (242,), outline=(255, 255, 255, 210), width=2)
    relleno = max(12, round(w * 0.035))
    ix, iy = x + relleno, y + relleno * 0.75
    iw, ih = w - 2 * relleno, h - 2 * relleno * 0.75
    minimo = minimo_px(imagen.width, mm)
    kind = elemento["kind"]
    if kind == "label":
        inicio = minimo + 14
        texto = elemento["text"]
        espanol = elemento.get("es")
        for tamano in range(inicio, minimo - 1, -2):
            tipo = fuente("italic", tamano)
            tipo_es = fuente("regular", tamano) if espanol else None
            if dibujo.textlength(texto, font=tipo) > iw:
                continue
            if espanol and dibujo.textlength(espanol, font=tipo_es) > iw:
                continue
            alto_linea = round(tamano * 1.18)
            total = alto_linea * (2 if espanol else 1)
            if total <= ih:
                break
        else:
            raise ValueError(f"rótulo sin espacio tipográfico: {texto}")
        y_texto = iy + (ih - total) / 2
        for indice, (linea, tipo_uso, color) in enumerate(((texto, tipo, TEAL), (espanol, tipo_es, TERR))):
            if linea is None:
                continue
            bb = dibujo.textbbox((0, 0), linea, font=tipo_uso)
            tw = bb[2] - bb[0]
            dibujo.text((ix + (iw - tw) / 2 - bb[0], y_texto + indice * alto_linea - bb[1]), linea, font=tipo_uso, fill=color)
        return
    if kind == "compare":
        color = elemento["color"]
        marca_ancho = round(iw * 0.12)
        dibujar_marca(dibujo, (ix, iy, marca_ancho, ih), elemento["mark"], color)
        tipo = fuente_ajustada(dibujo, elemento["text"], "italic", minimo + 14, minimo, iw - marca_ancho)
        texto = elemento["text"]
        bb = dibujo.textbbox((0, 0), texto, font=tipo)
        th = bb[3] - bb[1]
        dibujo.text((ix + marca_ancho, iy + (ih - th) / 2 - bb[1]), texto, font=tipo, fill=color)
        return
    tipo, lineas, alto_linea, tipo_quien, alto_quien = bloque_ajustado(
        dibujo, elemento["text"], minimo + 14, minimo, iw, ih,
        speaker=elemento.get("speaker"),
    )
    total = alto_quien + alto_linea * len(lineas)
    cursor_y = iy + (ih - total) / 2
    if tipo_quien:
        dibujo.text((ix, cursor_y), elemento["speaker"], font=tipo_quien, fill=TEAL)
        cursor_y += alto_quien
    for linea in lineas:
        bb = dibujo.textbbox((0, 0), linea, font=tipo)
        tw = bb[2] - bb[0]
        dibujo.text((ix + (iw - tw) / 2 - bb[0], cursor_y - bb[1]), linea, font=tipo, fill=TINTA)
        cursor_y += alto_linea


def dibujar_ondas(dibujo, tamano):
    ancho, alto = tamano
    cx, cy = ancho * 0.73, alto * 0.39
    radio = ancho * 0.055
    grosor = max(4, round(ancho * 0.006))
    for indice in range(3):
        r = radio + indice * ancho * 0.035
        dibujo.arc((cx - r, cy - r, cx + r, cy + r), -58, 58, fill=TEAL, width=grosor)


def componer_escena(fuente_ruta, especificacion, declarado=None):
    with Image.open(fuente_ruta) as original:
        imagen = original.convert("RGB")
    objetivo = especificacion.get("size")
    if objetivo:
        objetivo = tuple(objetivo)
        if imagen.size != objetivo:
            tw, th = objetivo
            escala = min(tw / imagen.width, th / imagen.height)
            nw = max(1, round(imagen.width * escala))
            nh = max(1, round(imagen.height * escala))
            encajada = imagen.resize((nw, nh), Image.Resampling.LANCZOS)
            if (nw, nh) != objetivo:
                lienzo = Image.new("RGB", objetivo, NEUTRO)
                lienzo.paste(encajada, ((tw - nw) // 2, (th - nh) // 2))
                imagen = lienzo
            else:
                imagen = encajada
    dibujo = ImageDraw.Draw(imagen, "RGBA")
    for elemento, caja in cajas_elementos(especificacion["items"], imagen.size):
        dibujar_tarjeta(imagen, dibujo, elemento, caja_px(caja, imagen.size), especificacion["mm"])
    if any(elemento["kind"] == "waves" for elemento in especificacion["items"]):
        dibujar_ondas(dibujo, imagen.size)
    return imagen


def componer_objeto(fuente_ruta):
    with Image.open(fuente_ruta) as original:
        imagen = original.convert("RGBA")
    alfa = imagen.getchannel("A")
    if alfa.getextrema()[0] == 255:
        raise ValueError("R2 sin transparencia real")
    recorte = alfa.getbbox()
    if not recorte:
        raise ValueError("R2 completamente transparente")
    imagen = imagen.crop(recorte)
    lado = 1024
    disponible = round(lado * (1 - 0.16))
    escala = min(disponible / imagen.width, disponible / imagen.height)
    imagen = imagen.resize((max(1, round(imagen.width * escala)), max(1, round(imagen.height * escala))), Image.Resampling.LANCZOS)
    salida_rgba = Image.new("RGBA", (lado, lado), (0, 0, 0, 0))
    salida_rgba.paste(imagen, ((lado - imagen.width) // 2, (lado - imagen.height) // 2), imagen)
    return salida_rgba



def fuente_original(book, entrada):
    """Devuelve el original crudo (sin normalizar) mas cercano en proporcion
    al tamano declarado. El imagegen ignora el tamano pedido; las versiones
    'file' fueron estiradas por el productor. Nunca usar una fuente cuya
    proporcion difiera del original: se elige por cercania de aspecto."""
    if entrada.get("register") == "R2":
        return None
    base = entrada["id"].lower()
    candidatas = []
    originals_dir = book / "assets/img/originals"
    if originals_dir.is_dir():
        for ruta in sorted(originals_dir.iterdir()):
            nombre = ruta.name.lower()
            if not nombre.startswith(base + "-v") or not nombre.endswith(".png"):
                continue
            m = re.search(r"-v(\d+)\.png$", nombre)
            if m:
                candidatas.append((int(m.group(1)), str(ruta)))
    if not candidatas:
        return None
    tw, th = tamano_declarado(entrada)
    objetivo = tw / th

    def distancia(item):
        _, ruta = item
        with Image.open(ruta) as im:
            w, h = im.size
        return abs((w / h) - objetivo)

    candidatas.sort(key=lambda item: (distancia(item), -item[0]))
    return candidatas[0][1]

def tamano_declarado(entrada):
    ancho, alto = entrada["size"].lower().split("x", 1)
    return int(ancho), int(alto)


def sha256(ruta):
    resumen = hashlib.sha256()
    with ruta.open("rb") as handle:
        for bloque in iter(lambda: handle.read(1024 * 1024), b""):
            resumen.update(bloque)
    return resumen.hexdigest()


def indice_originales(originals):
    indice = {}
    if not originals.is_dir():
        return indice
    for ruta in sorted(originals.iterdir()):
        if ruta.is_file() and ruta.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}:
            indice.setdefault(sha256(ruta), ruta)
    return indice


def archivar(fuente_ruta, image_id, originals, indice):
    digest = sha256(fuente_ruta)
    if digest in indice:
        return indice[digest], False
    originals.mkdir(parents=True, exist_ok=True)
    destino = originals / f"{image_id.lower()}-{digest[:12]}{fuente_ruta.suffix.lower()}"
    if destino.exists():
        raise FileExistsError(f"colisión de hash o nombre en {destino}")
    shutil.copy2(fuente_ruta, destino)
    indice[digest] = destino
    return destino, True


def backup_actual(destino, originals, indice):
    if not destino.is_file():
        return None
    nombre = destino.name
    if re.fullmatch(r"v[0-9]-01\.jpg", nombre):
        base = nombre[:-4] + "-grok.jpg"
    elif nombre == "img00-portada.png":
        base = "img00-portada-grok.png"
    else:
        return None
    backup = originals / base
    if backup.exists():
        return backup
    digest = sha256(destino)
    if nombre == "img00-portada.png" and digest in indice:
        return indice[digest]
    originals.mkdir(parents=True, exist_ok=True)
    shutil.copy2(destino, backup)
    indice.setdefault(digest, backup)
    return backup


def guardar_atomic(imagen, destino, formato):
    destino.parent.mkdir(parents=True, exist_ok=True)
    temporal = destino.with_name(destino.name + ".tmp")
    try:
        if formato == "JPEG":
            imagen.save(temporal, "JPEG", quality=85, optimize=True, progressive=True)
        else:
            imagen.save(temporal, "PNG", optimize=True)
        os.replace(temporal, destino)
    finally:
        temporal.unlink(missing_ok=True)


def fuentes_faltantes():
    nombres = ["EBGaramond-Regular.ttf", "EBGaramond-Italic.ttf", "EBGaramond-Bold.ttf", "EBGaramond-BoldItalic.ttf"]
    faltantes = [str(FUENTES / nombre) for nombre in nombres if not (FUENTES / nombre).is_file()]
    faltantes += [str(SANS / nombre) for nombre in ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf") if not (SANS / nombre).is_file()]
    return faltantes


def cargar_manifiesto(book):
    ruta = book / "layout" / "imagegen-manifest.yaml"
    datos = yaml.safe_load(ruta.read_text(encoding="utf-8"))
    entradas = datos["images"]
    ids = [entrada["id"] for entrada in entradas]
    if len(ids) != len(set(ids)):
        raise ValueError("hay ids duplicados en el manifiesto")
    for entrada in entradas:
        tamano_declarado(entrada)
    return entradas


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book", type=Path, default=LIBRO, help="raíz del libro (para pruebas en /tmp)")
    parser.add_argument("--check", action="store_true", help="solo informar; no escribir nada")
    parser.add_argument("--only", action="append", default=[], help="procesar solo este id; se puede repetir")
    args = parser.parse_args()
    book = args.book.resolve()
    entradas = cargar_manifiesto(book)
    seleccion = set(args.only)
    desconocidos = seleccion - {entrada["id"] for entrada in entradas}
    if desconocidos:
        parser.error("ids desconocidos: " + ", ".join(sorted(desconocidos)))
    if seleccion:
        entradas = [entrada for entrada in entradas if entrada["id"] in seleccion]

    errores = []
    for ruta in fuentes_faltantes():
        errores.append(f"FUENTE AUSENTE | {ruta}")
    for entrada in entradas:
        if "overlay_html" in entrada and entrada["id"] not in ESPECIAL and entrada["id"] not in HTML_OVERLAY:
            errores.append(f"OVERLAY SIN CONFIGURACIÓN | {entrada['id']}")

    originals = book / "_originals"
    indice = {} if args.check else indice_originales(originals)
    pendientes = 0
    generadas = 0
    conservadas = 0
    for entrada in entradas:
        image_id = entrada["id"]
        fuente_ruta = book / entrada["file"]
        original_crudo = fuente_original(book, entrada)
        if original_crudo:
            fuente_ruta = Path(original_crudo)
        especificaciones = salidas_para(entrada)
        nombres = ", ".join("illustrations/" + item["name"] for item in especificaciones)
        conservado = destino_conservado(image_id)
        if image_id in R2_SIN_USO or image_id.startswith("CAST-") or conservado:
            if image_id in R2_SIN_USO:
                print(f"SIN USO | {image_id} | {R2_SIN_USO[image_id]}")
            elif image_id.startswith("CAST-"):
                print(f"REFERENCIA | {image_id} | hoja de elenco; no es figura del libro")
            else:
                conservadas += 1
                print(f"CONSERVAR | {image_id} | illustrations/{conservado}; no se sustituye")
            if fuente_ruta.is_file() and not args.check:
                ruta, copiada = archivar(fuente_ruta, image_id, originals, indice)
                print(f"ORIGINAL | {image_id} | {ruta.relative_to(book)} | {'copiado' if copiada else 'hash ya archivado'}")
            continue
        if not fuente_ruta.is_file():
            pendientes += 1
            print(f"PENDIENTE | {image_id} | {entrada['file']} | {nombres or 'sin salida de libro'}")
            continue

        with Image.open(fuente_ruta) as imagen:
            if "x" in entrada["size"] and imagen.size != tamano_declarado(entrada):
                print(f"AVISO | {image_id} | tamaño real {imagen.size}, declarado {tamano_declarado(entrada)}")
        if not especificaciones:
            continue

        for especificacion in especificaciones:
            try:
                if entrada["register"] == "R2":
                    imagen_final = componer_objeto(fuente_ruta)
                else:
                    imagen_final = componer_escena(fuente_ruta, especificacion)
            except (OSError, ValueError) as exc:
                errores.append(f"ERROR | {image_id} | {exc}")
                continue
            destino = book / "illustrations" / especificacion["name"]
            if args.check:
                print(f"LISTO | {image_id} | illustrations/{especificacion['name']}")
                continue
            ruta_original, copiada = archivar(fuente_ruta, image_id, originals, indice)
            print(f"ORIGINAL | {image_id} | {ruta_original.relative_to(book)} | {'copiado' if copiada else 'hash ya archivado'}")
            backup = backup_actual(destino, originals, indice)
            if backup:
                print(f"BACKUP | {destino.name} | {backup.relative_to(book)}")
            guardar_atomic(imagen_final, destino, especificacion["format"])
            generadas += 1
            print(f"GENERADO | {image_id} | illustrations/{especificacion['name']}")

    if errores:
        print("\n".join(errores), file=sys.stderr)
    print(f"RESUMO | salidas generadas: {generadas}; fuentes pendientes: {pendientes}; objetos conservados: {conservadas}; errores: {len(errores)}")
    return 1 if errores else 0


if __name__ == "__main__":
    sys.exit(main())
