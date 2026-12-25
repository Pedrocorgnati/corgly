#!/usr/bin/env python3
"""Ricostruisce le illustrazioni del ebook con testo esatto.

I diagrammi di capitolo sono disegnati qui, con EB Garamond: le etichette
portoghesi e le letture italiane escono dal codice, non da un modello di
immagine. Le figure degli oggetti arrivano da corgly-desktop/public solo
quando il disegno mostra il senso portoghese della parola; lo sfondo nero
viene tolto e l'oggetto resta su bianco.
"""

import sys
from collections import deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ILL = ROOT / "illustrations"
VOCAB = ILL / "vocab"
DESKTOP = ROOT.parents[3] / "corgly-desktop" / "public"
FONT_DIR = (
    ROOT.parents[4]
    / "ai-forge"
    / "tools"
    / "legacy-books-pdf-generator"
    / "fonts"
    / "eb-garamond"
)

W, H = 1600, 1000
INK = (28, 24, 20)
MUTED = (96, 82, 68)
GREEN = (31, 92, 64)
GREEN_S = (226, 238, 228)
RED = (168, 64, 48)
RED_S = (248, 226, 218)
BLUE = (32, 74, 118)
BLUE_S = (220, 230, 240)
GOLD = (184, 132, 42)
GOLD_S = (248, 236, 206)
LINE = (40, 34, 28)
PAPER = (255, 255, 255)

# (file sorgente in public/, nome ascii di destinazione)
VOCAB_SOURCES = [
    ("burro.png", "burro.png"),
    ("manteiga.png", "manteiga.png"),
    ("caldo.png", "caldo.png"),
    ("cena.png", "cena.png"),
    ("jantar.png", "jantar.png"),
    ("loja.png", "loja.png"),
    ("carro.png", "carro.png"),
    ("copo.png", "copo.png"),
    ("taça.png", "taca.png"),
    ("prato.png", "prato.png"),
    ("gramado.png", "gramado.png"),
    ("presunto.png", "presunto.png"),
    ("pasta.png", "pasta.png"),
    ("macarrão.png", "macarrao.png"),
    ("calça.png", "calca.png"),
    ("meia.png", "meia.png"),
    ("prego.png", "prego.png"),
    ("pão.png", "pao.png"),
]


def font(weight, size):
    name = {
        "regular": "EBGaramond-Regular.ttf",
        "bold": "EBGaramond-Bold.ttf",
        "italic": "EBGaramond-Italic.ttf",
    }[weight]
    path = FONT_DIR / name
    if not path.is_file():
        sys.exit("font mancante: %s" % path)
    return ImageFont.truetype(str(path), size)


def canvas():
    image = Image.new("RGB", (W, H), PAPER)
    return image, ImageDraw.Draw(image)


def text_size(draw, value, face):
    box = draw.textbbox((0, 0), value, font=face)
    return box[2] - box[0], box[3] - box[1]


def center_text(draw, value, face, cx, y, fill=INK):
    width, _height = text_size(draw, value, face)
    draw.text((cx - width / 2, y), value, font=face, fill=fill)
    return width


def round_rect(draw, box, radius, fill, outline=LINE, width=3):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def card(draw, box, fill):
    round_rect(draw, box, 28, fill, LINE, 4)


def pair_card(draw, box, fill, word, reading, gloss):
    card(draw, box, fill)
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    f_word = font("bold", 72)
    f_read = font("italic", 46)
    f_gloss = font("regular", 32)
    center_text(draw, word, f_word, cx, y0 + 36)
    center_text(draw, reading, f_read, cx, y0 + 130, MUTED)
    center_text(draw, gloss, f_gloss, cx, y1 - 78, INK)


def title(draw, value):
    center_text(draw, value, font("bold", 40), W / 2, 36, GREEN)


def footer(draw, value):
    """La didascalia sta nell'HTML, come testo selezionabile. Qui non si ripete."""
    return None


def save(image, name):
    path = ILL / name
    image.save(path, "PNG")
    print("scritto", path.name, image.size)


def draw_cover():
    """La copertina buona è il ponte già disegnato, ritagliato sul soggetto.

    Il titolo non sta nel disegno: lo mette l'HTML, così non c'è testo
    generato da un modello.
    """
    source = Image.open(ROOT / "_originals" / "cover.png").convert("RGB")
    mask = source.convert("L").point(lambda value: 255 if value < 245 else 0)
    bbox = mask.getbbox()
    if not bbox:
        sys.exit("copertina originale vuota")
    pad = 48
    box = (
        max(0, bbox[0] - pad),
        max(0, bbox[1] - pad),
        min(source.width, bbox[2] + pad),
        min(source.height, bbox[3] + pad),
    )
    cropped = source.crop(box).convert("RGB")
    pixels = cropped.load()
    for y in range(cropped.height):
        for x in range(cropped.width):
            red, green, blue = pixels[x, y]
            if min(red, green, blue) > 236:
                pixels[x, y] = PAPER
    cropped.save(ILL / "cover.png", "PNG")
    print("scritto cover.png", cropped.size)
    write_sales_cover(cropped)


def write_sales_cover(bridge):
    """Capa da loja: o mesmo ponte, com o título composto aqui, não pelo modelo."""
    width, height = 1200, 1800
    image = Image.new("RGB", (width, height), PAPER)
    draw = ImageDraw.Draw(image)
    center_text(draw, "Per chi parla italiano", font("italic", 42), width / 2, 150, GREEN)
    center_text(draw, "Portoghese brasiliano", font("bold", 78), width / 2, 250)
    center_text(draw, "per italofoni", font("bold", 78), width / 2, 350)
    center_text(
        draw,
        "Suoni, falsi amici e grammatica",
        font("regular", 36),
        width / 2,
        490,
        MUTED,
    )
    center_text(
        draw,
        "che l'italiano non ti prepara",
        font("regular", 36),
        width / 2,
        540,
        MUTED,
    )
    art = bridge.copy()
    art.thumbnail((1000, 900), Image.Resampling.LANCZOS)
    image.paste(art, ((width - art.width) // 2, 680))
    dest = ROOT / "sales" / "cover.webp"
    image.save(dest, "WEBP", quality=90)
    print("scritto sales/cover.webp", image.size)


def draw_cap01():
    image, draw = canvas()
    title(draw, "Una lingua, due varianti. Il libro segue il Brasile.")
    # Portogallo
    round_rect(draw, (180, 220, 700, 620), 24, PAPER)
    draw.rectangle((220, 280, 430, 540), fill=(0, 102, 68))
    draw.rectangle((430, 280, 660, 540), fill=(196, 40, 48))
    draw.ellipse((390, 360, 500, 470), fill=(252, 209, 22), outline=LINE, width=3)
    center_text(draw, "l'altra variante", font("italic", 32), 440, 560, MUTED)
    # Brasile, più grande: è la scelta
    round_rect(draw, (860, 180, 1460, 660), 24, GREEN_S)
    draw.rectangle((920, 240, 1400, 560), fill=(0, 156, 59), outline=LINE, width=3)
    draw.polygon([(1160, 270), (1360, 400), (1160, 530), (960, 400)], fill=(255, 223, 0), outline=LINE)
    draw.ellipse((1100, 340, 1220, 460), fill=(0, 39, 118))
    center_text(draw, "la variante di questo libro", font("bold", 32), 1160, 580, GREEN)
    footer(draw, "Il portoghese europeo entra solo come confronto.")
    save(image, "cap-01.png")


def draw_cap02():
    image, draw = canvas()
    title(draw, "Stessa forma, stessa famiglia. Il senso lo controlli dopo.")
    words_left = ["família", "hospital", "restaurante"]
    words_right = ["universidade", "problema", "importante"]
    for index, word in enumerate(words_left):
        y = 180 + index * 200
        card(draw, (80, y, 620, y + 160), GREEN_S)
        center_text(draw, word, font("bold", 54), 350, y + 46)
    for index, word in enumerate(words_right):
        y = 180 + index * 200
        card(draw, (980, y, 1520, y + 160), BLUE_S)
        center_text(draw, word, font("bold", 48), 1250, y + 48)
    draw.line((640, 500, 960, 500), fill=GREEN, width=10)
    draw.polygon([(940, 470), (1000, 500), (940, 530)], fill=GREEN)
    center_text(draw, "a ponte", font("bold", 36), 800, 420, GREEN)
    footer(draw, "Il significato, in queste sei, coincide. La pronuncia no.")
    save(image, "cap-02.png")


def draw_cap03():
    image, draw = canvas()
    title(draw, "Non leggere la parola come se fosse italiana.")
    rows = [
        ((70, 150, 760, 450), GOLD_S, "filho", "fìglio", "lh = gli di figlio"),
        ((70, 500, 760, 800), GREEN_S, "sonho", "sògno", "nh = gn di gnocco"),
        ((860, 280, 1530, 680), RED_S, "coração", "corasàu'", "ç sorda, e il naso"),
    ]
    for box, fill, word, reading, gloss in rows:
        card(draw, box, fill)
        x0, y0, x1, _y1 = box
        cx = (x0 + x1) / 2
        center_text(draw, word, font("bold", 68), cx, y0 + 36)
        center_text(draw, reading, font("italic", 44), cx, y0 + 140, MUTED)
        center_text(draw, gloss, font("regular", 30), cx, y0 + 220)
    footer(draw, "L'apostrofo è il naso. La n di coração non si pronuncia.")
    save(image, "cap-03.png")


def draw_cap04():
    image, draw = canvas()
    title(draw, "Cambia solo il naso. La bocca resta aperta.")
    boxes = [
        ((70, 160, 760, 470), GREEN_S, "lã", "là'", "lana · l'aria esce dal naso"),
        ((840, 160, 1530, 470), PAPER, "lá", "là", "«là» · niente naso"),
        ((70, 520, 760, 830), GREEN_S, "mão", "màu'", "mano · l'aria esce dal naso"),
        ((840, 520, 1530, 830), PAPER, "mau", "màu", "cattivo · niente naso"),
    ]
    for box, fill, word, reading, gloss in boxes:
        pair_card(draw, box, fill, word, reading, gloss)
    footer(draw, "là' non è làn. L'apostrofo non aggiunge una n.")
    save(image, "cap-04.png")


def draw_cap05():
    image, draw = canvas()
    title(draw, "La sillaba forte resta. La finale si accorcia.")
    rows = [
        ("casa", "càza", "finale debole"),
        ("leite", "lèici", "e → i, e t davanti a i → ci"),
        ("carro", "càhu", "rr in gola, finale verso u"),
    ]
    for index, (word, reading, gloss) in enumerate(rows):
        y = 170 + index * 230
        card(draw, (80, y, 1520, y + 200), GREEN_S if index != 1 else GOLD_S)
        center_text(draw, word, font("bold", 64), 360, y + 58)
        center_text(draw, "→", font("bold", 64), 700, y + 58, GREEN)
        center_text(draw, reading, font("bold", 64), 1040, y + 58)
        center_text(draw, gloss, font("italic", 30), 1040, y + 140, MUTED)
        # battito forte e battito debole
        draw.ellipse((1320, y + 50, 1400, y + 130), fill=GREEN)
        draw.ellipse((1430, y + 75, 1480, y + 125), fill=GOLD)
    footer(draw, "Il cerchio grande è la sillaba forte. Quello piccolo è la finale.")
    save(image, "cap-05.png")


def draw_cap06():
    image, draw = canvas()
    title(draw, "Tre suoni che l'italiano non trasferisce così.")
    cards = [
        ((60, 180, 520, 820), BLUE_S, "carro", "càhu", "rr: aria in gola", "caro è un colpo solo"),
        ((570, 180, 1030, 820), GOLD_S, "papel", "papèu", "l in coda → u", "come Brasil → brazìu"),
        ((1080, 180, 1540, 820), GREEN_S, "casa", "càza", "s tra vocali, sonora", "non una doppia"),
    ]
    for box, fill, word, reading, gloss, note in cards:
        card(draw, box, fill)
        x0, y0, x1, _y1 = box
        cx = (x0 + x1) / 2
        center_text(draw, word, font("bold", 64), cx, y0 + 80)
        center_text(draw, reading, font("italic", 52), cx, y0 + 190, MUTED)
        center_text(draw, gloss, font("regular", 30), cx, y0 + 340)
        center_text(draw, note, font("italic", 28), cx, y0 + 420, MUTED)
    footer(draw, "Caro, con una r, è «costoso». Carro è l'automobile.")
    save(image, "cap-06.png")


def paste_object(base, filename, box):
    src = Image.open(VOCAB / filename).convert("RGBA")
    x0, y0, x1, y1 = box
    src.thumbnail((x1 - x0, y1 - y0), Image.Resampling.LANCZOS)
    px = x0 + (x1 - x0 - src.size[0]) // 2
    py = y0 + (y1 - y0 - src.size[1]) // 2
    base.paste(src, (px, py), src)


def draw_cap07():
    image, draw = canvas()
    title(draw, "Stessa etichetta facile, due oggetti diversi.")
    card(draw, (70, 160, 760, 860), BLUE_S)
    card(draw, (840, 160, 1530, 860), RED_S)
    paste_object(image, "copo.png", (160, 220, 670, 640))
    paste_object(image, "taca.png", (930, 200, 1440, 640))
    draw = ImageDraw.Draw(image)
    center_text(draw, "copo", font("bold", 64), 415, 680)
    center_text(draw, "il bicchiere", font("italic", 36), 415, 760, MUTED)
    center_text(draw, "taça", font("bold", 64), 1185, 680)
    center_text(draw, "la coppa", font("italic", 36), 1185, 760, MUTED)
    footer(draw, "In italiano coppa non è questo bicchiere. Chiedi taça.")
    save(image, "cap-07.png")


def draw_cap08():
    image, draw = canvas()
    title(draw, "In italiano è un verbo. In portoghese sono due.")
    card(draw, (80, 200, 740, 780), GREEN_S)
    card(draw, (860, 200, 1520, 780), BLUE_S)
    center_text(draw, "pedir", font("bold", 72), 410, 260)
    center_text(draw, "una cosa", font("italic", 36), 410, 360, MUTED)
    center_text(draw, "Peço um café.", font("bold", 44), 410, 480)
    center_text(draw, "perguntar", font("bold", 64), 1190, 260)
    center_text(draw, "un'informazione", font("italic", 36), 1190, 360, MUTED)
    center_text(draw, "Pergunto onde", font("bold", 44), 1190, 470)
    center_text(draw, "fica o banheiro.", font("bold", 44), 1190, 530)
    draw.line((800, 140, 800, 180), fill=PAPER)
    footer(draw, "Peço onde fica è la frase italiana travestita. Non dirla.")
    save(image, "cap-08.png")


def draw_cap09():
    image, draw = canvas()
    title(draw, "Tre verbi. «Sono», in italiano, non ti dice quale.")
    cards = [
        ((50, 180, 520, 820), BLUE_S, "ser", "resta", "Ana é professora."),
        ((565, 180, 1035, 820), GOLD_S, "estar", "adesso", "Estou cansado."),
        ((1080, 180, 1550, 820), GREEN_S, "ficar", "luogo o cambio", "Onde fica o banheiro?"),
    ]
    for box, fill, word, job, example in cards:
        card(draw, box, fill)
        x0, y0, x1, _y1 = box
        cx = (x0 + x1) / 2
        center_text(draw, word, font("bold", 72), cx, y0 + 70)
        center_text(draw, job, font("italic", 36), cx, y0 + 180, MUTED)
        # esempio su due righe se lungo
        if len(example) > 22:
            center_text(draw, "Onde fica", font("bold", 36), cx, y0 + 340)
            center_text(draw, "o banheiro?", font("bold", 36), cx, y0 + 400)
        else:
            center_text(draw, example, font("bold", 36), cx, y0 + 360)
    footer(draw, "Prima chiediti: è fatto così, è di adesso, o sta lì?")
    save(image, "cap-09.png")


def draw_cap10():
    image, draw = canvas()
    title(draw, "Un fatto chiuso, e un fatto che continua.")
    draw.line((120, 520, 1480, 520), fill=BLUE, width=8)
    draw.polygon([(1460, 490), (1540, 520), (1460, 550)], fill=BLUE)
    draw.ellipse((250, 480, 330, 560), fill=GREEN)
    draw.ellipse((1080, 470, 1180, 570), outline=GOLD, width=10)
    draw.arc((1140, 430, 1320, 610), 300, 60, fill=GOLD, width=8)
    center_text(draw, "Ontem eu falei com ela.", font("bold", 36), 420, 300)
    center_text(draw, "fatto chiuso", font("italic", 30), 420, 620, MUTED)
    center_text(draw, "Ela está dançando.", font("bold", 40), 1180, 280)
    center_text(draw, "ancora in corso", font("italic", 30), 1180, 640, MUTED)
    footer(draw, "Il passato prossimo italiano, qui, è il passato semplice.")
    save(image, "cap-10.png")


def draw_cap11():
    image, draw = canvas()
    title(draw, "Se e quando, con un fatto che ancora non c'è.")
    card(draw, (60, 180, 760, 820), GOLD_S)
    card(draw, (840, 180, 1540, 820), GREEN_S)
    center_text(draw, "se", font("bold", 64), 410, 230)
    center_text(draw, "Se eu puder, vou.", font("bold", 40), 410, 380)
    center_text(draw, "non: Se eu posso", font("italic", 32), 410, 480, RED)
    center_text(draw, "quando", font("bold", 64), 1190, 230)
    center_text(draw, "Quando você vier,", font("bold", 40), 1190, 370)
    center_text(draw, "me avisa.", font("bold", 40), 1190, 430)
    center_text(draw, "non: Quando você vem", font("italic", 32), 1190, 540, RED)
    footer(draw, "Il presente italiano, in questo punto, non basta.")
    save(image, "cap-11.png")


def draw_cap12():
    image, draw = canvas()
    title(draw, "Togli il partitivo. Resta il nome.")
    card(draw, (80, 200, 740, 760), RED_S)
    center_text(draw, "del pane", font("bold", 72), 410, 340)
    # riga sopra le parole, non un divieto rotondo
    width, _ = text_size(draw, "del pane", font("bold", 72))
    draw.line((410 - width / 2, 400, 410 + width / 2, 360), fill=RED, width=6)
    center_text(draw, "non si traduce", font("italic", 32), 410, 480, MUTED)
    card(draw, (820, 200, 1520, 760), GREEN_S)
    paste_object(image, "pao.png", (980, 250, 1360, 560))
    draw = ImageDraw.Draw(image)
    center_text(draw, "Compro pão.", font("bold", 52), 1170, 590)
    footer(draw, "Do pão è «di quel pane», non una quantità indefinita.")
    save(image, "cap-12.png")


def draw_cap13():
    image, draw = canvas()
    title(draw, "Tre modi di rivolgersi. Non sono il tu e il Lei.")
    cards = [
        ((50, 180, 520, 820), BLUE_S, "o senhor", "più distante", "Com licença."),
        ((565, 180, 1035, 820), GREEN_S, "você", "il tu di tutti i giorni", "verbo di ele"),
        ((1080, 180, 1550, 820), GOLD_S, "a gente", "«noi», verbo al singolare", "A gente vai."),
    ]
    for box, fill, word, job, example in cards:
        card(draw, box, fill)
        x0, y0, x1, _y1 = box
        cx = (x0 + x1) / 2
        size = 64 if len(word) < 8 else 52
        center_text(draw, word, font("bold", size), cx, y0 + 80)
        center_text(draw, job, font("italic", 30), cx, y0 + 210, MUTED)
        center_text(draw, example, font("bold", 36), cx, y0 + 360)
    footer(draw, "Você prende il verbo di ele, non quello di tu.")
    save(image, "cap-13.png")


def draw_cap14():
    image, draw = canvas()
    title(draw, "Nel parlato la frase si accorcia.")
    bubbles = [
        ((80, 180, 760, 460), GREEN_S, "Tudo bem?"),
        ((840, 180, 1520, 460), BLUE_S, "tá bom"),
        ((80, 520, 760, 800), GOLD_S, "né?"),
        ((840, 520, 1520, 800), PAPER, "pra casa"),
    ]
    for box, fill, word in bubbles:
        card(draw, box, fill)
        x0, y0, x1, y1 = box
        center_text(draw, word, font("bold", 72), (x0 + x1) / 2, y0 + 90)
    footer(draw, "tá è está. pra è para. né chiede conferma.")
    save(image, "cap-14.png")


def draw_cap15():
    image, draw = canvas()
    title(draw, "Si chiede piano. Si rifiuta senza chiudere.")
    card(draw, (60, 170, 770, 840), GREEN_S)
    card(draw, (830, 170, 1540, 840), GOLD_S)
    center_text(draw, "la richiesta", font("italic", 32), 415, 220, MUTED)
    center_text(draw, "Queria um cafezinho,", font("bold", 40), 415, 340)
    center_text(draw, "por favor.", font("bold", 40), 415, 410)
    center_text(draw, "il rifiuto", font("italic", 32), 1185, 220, MUTED)
    center_text(draw, "Ah, que pena,", font("bold", 44), 1185, 340)
    center_text(draw, "hoje não vai dar...", font("bold", 40), 1185, 420)
    footer(draw, "Queria non è un passato. Ammorbidisce la richiesta.")
    save(image, "cap-15.png")


def draw_cap16():
    image, draw = canvas()
    title(draw, "Dodici settimane. Il punto verde è un ripasso.")
    f_num = font("bold", 54)
    origin_x, origin_y = 150, 150
    cell_w, cell_h = 300, 190
    gap_x, gap_y = 30, 28
    for n in range(1, 13):
        col = (n - 1) % 4
        row = (n - 1) // 4
        x = origin_x + col * (cell_w + gap_x)
        y = origin_y + row * (cell_h + gap_y)
        fill = GREEN_S if n in (3, 6, 9, 12) else PAPER
        card(draw, (x, y, x + cell_w, y + cell_h), fill)
        label = str(n)
        width, _ = text_size(draw, label, f_num)
        draw.text((x + (cell_w - width) / 2, y + 28), label, font=f_num, fill=INK)
        if n in (3, 6, 9, 12):
            draw.ellipse((x + cell_w - 64, y + cell_h - 58, x + cell_w - 24, y + cell_h - 18), fill=GREEN)
    footer(draw, "Settimane 3, 6, 9 e 12: si riprende, non si accumula.")
    save(image, "cap-16.png")


def is_background(pixel, limit):
    red, green, blue, _alpha = pixel
    return max(red, green, blue) < limit


def knockout(src, dest, limit=38):
    image = Image.open(src).convert("RGBA")
    width, height = image.size
    pixels = image.load()
    background = [bytearray(width) for _ in range(height)]
    queue = deque()

    def push(x, y):
        if background[y][x]:
            return
        if not is_background(pixels[x, y], limit):
            return
        background[y][x] = 1
        queue.append((x, y))

    for x in range(width):
        push(x, 0)
        push(x, height - 1)
    for y in range(height):
        push(0, y)
        push(width - 1, y)
    while queue:
        x, y = queue.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                push(nx, ny)

    seen = [bytearray(width) for _ in range(height)]
    components = []
    for y in range(height):
        for x in range(width):
            if background[y][x] or seen[y][x]:
                continue
            component = []
            queue.append((x, y))
            seen[y][x] = 1
            while queue:
                cx, cy = queue.popleft()
                component.append((cx, cy))
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = cx + dx, cy + dy
                    if (
                        0 <= nx < width
                        and 0 <= ny < height
                        and not seen[ny][nx]
                        and not background[ny][nx]
                    ):
                        seen[ny][nx] = 1
                        queue.append((nx, ny))
            components.append(component)
    if not components:
        sys.exit("nessun oggetto in %s" % src)
    components.sort(key=len, reverse=True)
    keep = set(components[0])
    for component in components[1:]:
        if len(component) > max(80, len(components[0]) * 0.03):
            keep.update(component)

    out = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    out_pixels = out.load()
    for x, y in keep:
        out_pixels[x, y] = pixels[x, y]
    bbox = out.getbbox()
    if not bbox:
        sys.exit("ritaglio vuoto: %s" % src)
    out = out.crop(bbox)
    pad = int(max(out.size) * 0.08) + 8
    side = max(out.size) + pad * 2
    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    square.paste(out, ((side - out.size[0]) // 2, (side - out.size[1]) // 2), out)
    square = square.resize((720, 720), Image.Resampling.LANCZOS)
    dest.parent.mkdir(parents=True, exist_ok=True)
    square.save(dest, "PNG")
    print("vocab", dest.name)


def import_vocab():
    if not DESKTOP.is_dir():
        sys.exit("cartella vocab mancante: %s" % DESKTOP)
    # Soglie scelte dopo prova: gli sfondi sono neri, gli oggetti no.
    special = {"burro.png": 28}
    for source_name, dest_name in VOCAB_SOURCES:
        source = DESKTOP / source_name
        if not source.is_file():
            sys.exit("manca in corgly-desktop/public: %s" % source_name)
        knockout(source, VOCAB / dest_name, special.get(source_name, 40))


def main():
    if "--legacy" not in sys.argv:
        sys.exit(
            "build_illustrations.py: figure e copertina del redesign si "
            "costruiscono con build_chapter_figures.py. Passa --legacy solo "
            "per ridisegnare la versione precedente."
        )
    ILL.mkdir(parents=True, exist_ok=True)
    import_vocab()
    draw_cover()
    draw_cap01()
    draw_cap02()
    draw_cap03()
    draw_cap04()
    draw_cap05()
    draw_cap06()
    draw_cap07()
    draw_cap08()
    draw_cap09()
    draw_cap10()
    draw_cap11()
    draw_cap12()
    draw_cap13()
    draw_cap14()
    draw_cap15()
    draw_cap16()


if __name__ == "__main__":
    main()
