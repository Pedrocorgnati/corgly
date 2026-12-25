#!/usr/bin/env python3
"""Figure di capitolo e copertina.

I diagrammi sono disegnati qui, con la paletta del libro. Le parole portoghesi
e le letture sono composte con EB Garamond, le etichette con Source Sans 3:
niente testo didattico generato da un modello di immagini. La scena della
copertina sta in illustrations/cover-scene.png. Il titolo non è dipinto in
quella scena; sulla copertina di vendita è composto qui, con EB Garamond.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ILL = ROOT / "illustrations"
FONT_DIR = ROOT / "layout" / "fonts"
GARAMOND = (
    ROOT.parents[4]
    / "ai-forge"
    / "tools"
    / "legacy-books-pdf-generator"
    / "fonts"
    / "eb-garamond"
)

W, H = 1600, 900
GREEN = (18, 107, 85)
GREEN_D = (14, 78, 62)
BLUE = (40, 94, 120)
BLUE_S = (214, 226, 232)
OCHER = (229, 180, 92)
OCHER_D = (138, 100, 36)
CORAL = (214, 122, 101)
CREAM = (244, 239, 230)
PAPER = (246, 243, 236)
INK = (37, 43, 42)
SKIN = (232, 196, 166)
SKIN_2 = (196, 152, 120)


def font(path, size):
    if not path.is_file():
        sys.exit("font mancante: %s" % path)
    return ImageFont.truetype(str(path), size)


def sans(size):
    return font(FONT_DIR / "SourceSans3-Bold.ttf", size)


def garamond(weight, size):
    name = {
        "regular": "EBGaramond-Regular.ttf",
        "bold": "EBGaramond-Bold.ttf",
        "italic": "EBGaramond-Italic.ttf",
    }[weight]
    return font(GARAMOND / name, size)


def new_canvas():
    return Image.new("RGBA", (W, H), PAPER + (255,))


def shadow(base, box, radius, blur=14, alpha=40):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(layer)
    draw.rounded_rectangle(box, radius=radius, fill=(37, 43, 42, alpha))
    base.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))


def mark(draw):
    """Segno breve, lo stesso su ogni figura di capitolo."""
    draw.rounded_rectangle((64, 48, 148, 60), radius=6, fill=OCHER)


def save(image, name):
    flat = Image.new("RGB", image.size, PAPER)
    flat.paste(image, mask=image.split()[-1])
    dest = ILL / name
    flat.save(dest, "PNG")
    print("scritto", name)


def tile(draw, box, fill):
    shadow_box = (box[0] + 6, box[1] + 10, box[2] + 6, box[3] + 10)
    # shadow is painted by the caller on the image; here only the face
    draw.rounded_rectangle(box, radius=28, fill=fill)


def bust(draw, cx, feet, fill):
    """Figura adulta, senza volto. La testa non è sproporzionata."""
    head = 34
    draw.rounded_rectangle((cx - 58, feet - 118, cx + 58, feet), radius=36, fill=fill)
    draw.ellipse((cx - head, feet - 196, cx + head, feet - 128), fill=SKIN)


def glass_tumbler(draw, cx, top):
    draw.rounded_rectangle((cx - 46, top + 18, cx + 46, top + 168), radius=16, fill=(186, 214, 216, 230))
    draw.ellipse((cx - 46, top, cx + 46, top + 36), fill=(214, 232, 230, 255))
    draw.ellipse((cx - 28, top + 8, cx + 28, top + 28), fill=(250, 249, 246, 180))
    draw.rounded_rectangle((cx - 46, top + 150, cx + 46, top + 176), radius=12, fill=(150, 186, 188, 255))


def glass_stem(draw, cx, top):
    draw.ellipse((cx - 52, top, cx + 52, top + 78), fill=(186, 214, 216, 240))
    draw.rectangle((cx - 7, top + 70, cx + 7, top + 150), fill=(168, 198, 200, 255))
    draw.ellipse((cx - 40, top + 142, cx + 40, top + 172), fill=(150, 186, 188, 255))
    draw.ellipse((cx - 30, top + 14, cx + 30, top + 40), fill=(250, 249, 246, 170))


def curve(start, control, end, steps=28):
    points = []
    for step in range(steps + 1):
        t = step / steps
        x = (1 - t) ** 2 * start[0] + 2 * (1 - t) * t * control[0] + t ** 2 * end[0]
        y = (1 - t) ** 2 * start[1] + 2 * (1 - t) * t * control[1] + t ** 2 * end[1]
        points.append((x, y))
    return points


def center_text(draw, text, face, cx, y, fill):
    box = draw.textbbox((0, 0), text, font=face)
    draw.text((cx - (box[2] - box[0]) / 2, y), text, font=face, fill=fill)


def panel(image, box, fill=CREAM):
    shadow(image, (box[0] + 8, box[1] + 12, box[2] + 8, box[3] + 12), 28)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle(box, radius=28, fill=fill)
    return draw


def draw_cap01():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    word = garamond("bold", 78)
    note = sans(34)
    panel(image, (90, 180, 760, 720))
    panel(image, (840, 180, 1510, 720), fill=(232, 241, 236, 255))
    draw = ImageDraw.Draw(image)
    center_text(draw, "0,80", word, 425, 300, BLUE)
    center_text(draw, "somiglianza", note, 425, 430, INK)
    center_text(draw, "non è facilità", note, 425, 490, INK)
    center_text(draw, "brasiliano", word, 1175, 300, GREEN)
    center_text(draw, "la variante", note, 1175, 430, INK)
    center_text(draw, "di questo libro", note, 1175, 490, INK)
    save(image, "cap-01.png")


def draw_cap02():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    pairs = (
        ("esquisito", "strano"),
        ("cena", "scena"),
        ("burro", "asino"),
        ("caldo", "brodo"),
        ("máquina", "apparecchio"),
        ("a ponte", "femminile"),
    )
    word = garamond("bold", 52)
    gloss = garamond("italic", 40)
    for index, (left, right) in enumerate(pairs):
        col, row = index % 3, index // 3
        x = 70 + col * 510
        y = 130 + row * 370
        panel(image, (x, y, x + 470, y + 330))
        draw = ImageDraw.Draw(image)
        center_text(draw, left, word, x + 235, y + 70, INK)
        center_text(draw, right, gloss, x + 235, y + 180, GREEN)
    save(image, "cap-02.png")


def draw_cap03():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    rows = (("não", "nàu'"), ("filho", "fìgliu"), ("chave", "sciàvi"))
    word = garamond("bold", 58)
    reading = garamond("italic", 52)
    label = sans(28)
    center_text(draw, "scritto", label, 430, 110, OCHER_D)
    center_text(draw, "si legge", label, 1170, 110, OCHER_D)
    for index, (left, right) in enumerate(rows):
        y = 170 + index * 220
        panel(image, (140, y, 720, y + 180))
        panel(image, (880, y, 1460, y + 180), fill=(232, 241, 236, 255))
        draw = ImageDraw.Draw(image)
        center_text(draw, left, word, 430, y + 48, INK)
        center_text(draw, right, reading, 1170, y + 48, GREEN)
    save(image, "cap-03.png")


def draw_cap04():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    pairs = (
        (("mão", "màu'"), ("mau", "màu")),
        (("lã", "là'"), ("lá", "là")),
    )
    word = garamond("bold", 64)
    reading = garamond("italic", 44)
    for index, (nasal, oral) in enumerate(pairs):
        y = 140 + index * 360
        panel(image, (80, y, 760, y + 320))
        panel(image, (840, y, 1520, y + 320))
        draw = ImageDraw.Draw(image)
        center_text(draw, nasal[0], word, 420, y + 70, GREEN)
        center_text(draw, nasal[1] + "  ·  nasale", reading, 420, y + 180, GREEN_D)
        center_text(draw, oral[0], word, 1180, y + 70, BLUE)
        center_text(draw, oral[1] + "  ·  orale", reading, 1180, y + 180, BLUE)
    save(image, "cap-04.png")


def draw_cap05():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    syllable = garamond("bold", 48)
    reading = garamond("italic", 44)
    tag = sans(28)
    # Altezza = sillaba forte. In Brasil la forte è sil, non Bra.
    groups = (
        (("lei", 250, GREEN, True), ("te", 100, BLUE, False), "lèici"),
        (("ca", 250, GREEN, True), ("sa", 100, BLUE, False), "càza"),
        (("Bra", 100, BLUE, False), ("sil", 250, GREEN, True), "brazìu"),
    )
    for index, (left, right, result) in enumerate(groups):
        x = 40 + index * 520
        base = 640
        draw.line((x, base, x + 470, base), fill=INK, width=4)
        draw.rounded_rectangle((x + 24, base - left[1], x + 180, base), radius=16, fill=left[2])
        draw.rounded_rectangle((x + 220, base - right[1], x + 376, base), radius=16, fill=right[2])
        for piece, cx in ((left, x + 102), (right, x + 298)):
            if piece[1] > 140:
                center_text(draw, piece[0], syllable, cx, base - piece[1] + 36, PAPER)
            else:
                center_text(draw, piece[0], syllable, cx, base - piece[1] - 52, INK)
        label_x = x + 102 if left[3] else x + 298
        center_text(draw, "sillaba forte", tag, label_x, base + 18, OCHER_D)
        center_text(draw, result, reading, x + 235, 150, GREEN)
    center_text(draw, "Il blocco alto è la sillaba forte.", tag, 800, 760, INK)
    save(image, "cap-05.png")


def draw_cap06():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    cards = (
        ("rua", "hùa", "r in gola"),
        ("Brasil", "brazìu", "l → u"),
        ("casa", "càza", "s sonora"),
    )
    word = garamond("bold", 58)
    reading = garamond("italic", 48)
    tag = sans(30)
    for index, (left, mid, note) in enumerate(cards):
        x = 70 + index * 510
        panel(image, (x, 140, x + 470, 620))
        draw = ImageDraw.Draw(image)
        center_text(draw, left, word, x + 235, 200, INK)
        center_text(draw, mid, reading, x + 235, 330, GREEN)
        center_text(draw, note, tag, x + 235, 480, OCHER_D)
    small = garamond("italic", 36)
    center_text(draw, "carro  càhu    ≠    caro  càru", small, 800, 700, BLUE)
    save(image, "cap-06.png")


def draw_cap07():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    glass_tumbler(draw, 480, 180)
    glass_stem(draw, 1120, 200)
    word = garamond("bold", 64)
    gloss = sans(32)
    center_text(draw, "copo", word, 480, 640, INK)
    center_text(draw, "il bicchiere", gloss, 480, 740, GREEN)
    center_text(draw, "taça", word, 1120, 640, INK)
    center_text(draw, "la coppa", gloss, 1120, 740, GREEN)
    save(image, "cap-07.png")


def draw_cap08():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    who = sans(32)
    line = garamond("italic", 42)
    panel(image, (70, 150, 760, 760))
    panel(image, (840, 150, 1530, 760), fill=(232, 241, 236, 255))
    draw = ImageDraw.Draw(image)
    center_text(draw, "ANA  ·  a casa", who, 415, 200, OCHER_D)
    center_text(draw, "Pode trazer", line, 415, 340, GREEN)
    center_text(draw, "o livro?", line, 415, 420, GREEN)
    center_text(draw, "verso di lei", who, 415, 580, INK)
    center_text(draw, "BRUNO  ·  in ufficio", who, 1185, 200, OCHER_D)
    center_text(draw, "Vou levar", line, 1185, 340, BLUE)
    center_text(draw, "o livro.", line, 1185, 420, BLUE)
    center_text(draw, "via da lui", who, 1185, 580, INK)
    save(image, "cap-08.png")


def draw_cap09():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    cards = (
        ("ser", "Ana é professora.", "identità"),
        ("estar", "Estou cansado.", "stato"),
        ("ficar", "Onde fica", "luogo"),
    )
    verb = sans(30)
    line = garamond("bold", 40)
    role = garamond("italic", 36)
    for index, (name, phrase, job) in enumerate(cards):
        x = 60 + index * 510
        panel(image, (x, 180, x + 480, 720))
        draw = ImageDraw.Draw(image)
        center_text(draw, name, verb, x + 240, 240, OCHER_D)
        if name == "ficar":
            center_text(draw, "Onde fica", line, x + 240, 360, INK)
            center_text(draw, "o banheiro?", line, x + 240, 430, INK)
        else:
            center_text(draw, phrase, line, x + 240, 380, INK)
        center_text(draw, job, role, x + 240, 560, GREEN)
    save(image, "cap-09.png")


def draw_cap10():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    draw.line((140, 430, 1460, 430), fill=INK, width=6)
    points = (300, 800, 1300)
    for x in points:
        draw.ellipse((x - 18, 412, x + 18, 448), fill=GREEN)
    phrase = garamond("bold", 40)
    tag = sans(28)
    labels = (
        (300, "Ontem trabalhei.", "fatto chiuso"),
        (800, "Eu morava lá.", "abitudine"),
        (1300, "Estou estudando.", "in corso"),
    )
    for x, text, note in labels:
        center_text(draw, text, phrase, x, 200, INK)
        center_text(draw, note, tag, x, 520, OCHER_D)
    save(image, "cap-10.png")


def draw_cap11():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    line = garamond("bold", 48)
    tag = sans(32)
    panel(image, (80, 180, 760, 720))
    panel(image, (840, 180, 1520, 720), fill=(232, 241, 236, 255))
    draw = ImageDraw.Draw(image)
    center_text(draw, "Quando você vem?", line, 420, 320, INK)
    center_text(draw, "domanda diretta", tag, 420, 460, BLUE)
    center_text(draw, "presente", tag, 420, 520, BLUE)
    center_text(draw, "Se eu puder, vou.", line, 1180, 320, INK)
    center_text(draw, "possibilità futura", tag, 1180, 460, GREEN)
    save(image, "cap-11.png")


def draw_cap12():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    left = garamond("italic", 42)
    right = garamond("bold", 46)
    tag = sans(28)
    rows = (
        ("Ne prendo tre.", "Vou levar três."),
        ("Non ci vado.", "Não vou lá."),
    )
    for index, (src, dst) in enumerate(rows):
        y = 160 + index * 340
        panel(image, (70, y, 720, y + 280))
        panel(image, (860, y, 1530, y + 280), fill=(232, 241, 236, 255))
        draw = ImageDraw.Draw(image)
        center_text(draw, src, left, 395, y + 90, BLUE)
        center_text(draw, "italiano", tag, 395, y + 180, OCHER_D)
        center_text(draw, dst, right, 1195, y + 90, GREEN)
        center_text(draw, "portoghese", tag, 1195, y + 180, OCHER_D)
    save(image, "cap-12.png")


def draw_cap13():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    cards = (
        ("Você quer?", "scena vicina"),
        ("O senhor quer?", "distanza"),
        ("A gente vai.", "«noi»"),
    )
    line = garamond("bold", 44)
    tag = sans(30)
    for index, (phrase, note) in enumerate(cards):
        x = 60 + index * 510
        panel(image, (x, 200, x + 480, 680))
        draw = ImageDraw.Draw(image)
        center_text(draw, phrase, line, x + 240, 340, INK)
        center_text(draw, note, tag, x + 240, 480, GREEN)
    foot = sans(30)
    center_text(draw, "sceglie la scena, non l'età", foot, 800, 760, OCHER_D)
    save(image, "cap-13.png")


def draw_cap14():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    cards = (
        ("Cê tá onde?", "amico"),
        ("Você está onde?", "quotidiano"),
        ("Onde você está?", "scritto sorvegliato"),
    )
    line = garamond("bold", 42)
    tag = sans(30)
    for index, (phrase, note) in enumerate(cards):
        x = 60 + index * 510
        panel(image, (x, 200, x + 480, 700))
        draw = ImageDraw.Draw(image)
        center_text(draw, phrase, line, x + 240, 340, INK)
        center_text(draw, note, tag, x + 240, 500, GREEN if index == 0 else BLUE)
    save(image, "cap-14.png")


def draw_cap15():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    cards = (
        ("Queria um café.", "chiedere"),
        ("Pode ser.", "accettare"),
        ("Hoje não vou poder.", "rifiutare"),
        ("Vou ver se consigo.", "non è un no"),
    )
    line = garamond("bold", 40)
    tag = sans(28)
    for index, (phrase, note) in enumerate(cards):
        col, row = index % 2, index // 2
        x = 80 + col * 760
        y = 140 + row * 360
        panel(image, (x, y, x + 680, y + 300))
        draw = ImageDraw.Draw(image)
        center_text(draw, phrase, line, x + 340, y + 80, INK)
        center_text(draw, note, tag, x + 340, y + 190, CORAL if index == 2 else GREEN)
    save(image, "cap-15.png")


def draw_cap16():
    image = new_canvas()
    draw = ImageDraw.Draw(image)
    mark(draw)
    label = sans(36)
    note = sans(24)
    xs = [130 + index * 118 for index in range(12)]
    draw.line((xs[0], 400, xs[-1], 400), fill=INK, width=4)
    marks = {4: "verifica", 8: "verifica", 12: "prova"}
    for index, x in enumerate(xs):
        week = index + 1
        draw.ellipse((x - 28, 372, x + 28, 428), fill=PAPER, outline=INK, width=4)
        text = str(week)
        box = draw.textbbox((0, 0), text, font=label)
        draw.text((x - (box[2] - box[0]) / 2, 250), text, font=label, fill=INK)
        if week > 1:
            draw.ellipse((x - 12, 470, x + 12, 494), fill=GREEN)
        if week in marks:
            center_text(draw, marks[week], note, x, 540, OCHER_D)
    center_text(draw, "punto verde = ripresa di quella settimana", sans(30), 800, 700, GREEN_D)
    save(image, "cap-16.png")

def trim_vertical(image):
    """Toglie il cielo vuoto e tiene tutta la larghezza, così il fondo resta uniforme ai lati."""
    pixels = image.load()
    width, height = image.size
    corner = pixels[4, 4]

    def row_has_subject(y):
        total = 0
        samples = 0
        for x in range(0, width, 6):
            pixel = pixels[x, y]
            total += abs(pixel[0] - corner[0]) + abs(pixel[1] - corner[1]) + abs(pixel[2] - corner[2])
            samples += 1
        return total / samples > 14

    rows = [y for y in range(height) if row_has_subject(y)]
    if not rows:
        return image
    top = max(0, rows[0] - 28)
    bottom = min(height, rows[-1] + 28)
    return image.crop((0, top, width, bottom))


COVER_FIELD = (36, 53, 48)


def install_cover():
    src = ILL / "cover-scene.png"
    if not src.is_file():
        sys.exit("manca la scena di copertina: %s" % src)
    photo = Image.open(src).convert("RGB")
    photo.save(ILL / "cover.png", "PNG")
    print("scritto cover.png", photo.size)
    write_sales_cover(photo)


def write_sales_cover(art):
    """Scheda di vendita: stesso campo scuro e stessa scena della copertina interna."""
    width, height = 1200, 1800
    image = Image.new("RGB", (width, height), COVER_FIELD)
    draw = ImageDraw.Draw(image)

    def center(text, face, y, fill):
        box = draw.textbbox((0, 0), text, font=face)
        draw.text(((width - (box[2] - box[0])) / 2, y), text, font=face, fill=fill)

    center("PER CHI PARLA ITALIANO", sans(30), 78, OCHER)
    center("Portoghese brasiliano", garamond("bold", 78), 150, (250, 249, 246))
    center("per italofoni", garamond("bold", 78), 246, (250, 249, 246))
    regular = font(FONT_DIR / "SourceSans3-Regular.ttf", 30)
    center("Suoni, falsi amici e grammatica", regular, 360, (215, 230, 223))
    center("a cui l'italiano non ti prepara", regular, 404, (215, 230, 223))
    draw.rectangle((540, 468, 660, 476), fill=OCHER)

    window_top = 520
    band = 108
    window_h = height - window_top - band
    center("Pedro Corgnati", garamond("italic", 42), height - 78, (250, 249, 246))
    scale = width / art.width
    scaled_h = int(art.height * scale)
    scaled = art.resize((width, scaled_h), Image.Resampling.LANCZOS)
    # Come object-position: center 72%. Se la finestra esce in basso, si ancora al bordo.
    center_y = int(scaled_h * 0.72)
    top = center_y - window_h // 2
    top = max(0, min(top, scaled_h - window_h))
    image.paste(scaled.crop((0, top, width, top + window_h)), (0, window_top))
    dest = ROOT / "sales" / "cover.webp"
    image.save(dest, "WEBP", quality=90)
    print("scritto sales/cover.webp", image.size)


def main():
    ILL.mkdir(parents=True, exist_ok=True)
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
    install_cover()


if __name__ == "__main__":
    main()
