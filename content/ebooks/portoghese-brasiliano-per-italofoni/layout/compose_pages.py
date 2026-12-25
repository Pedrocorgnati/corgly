#!/usr/bin/env python3
"""Compone le pagine di stampa del ebook dal manoscritto.

Legge il manoscritto di "Portoghese brasiliano per italofoni" e scrive una
pagina HTML autonoma per ogni pagina di stampa in layout/pages/, più
layout/manifest.json. generate.py legge queste pagine e produce il PDF con
WeasyPrint; le pagine non si modificano a mano.

Ingressi (sotto la cartella del libro, cioè la cartella padre di layout/):
  manuscript/[0-9][0-9]-*.md  i sedici capitoli, in ordine di nome
  manuscript/anexos.md        gli allegati
  manuscript/creditos.md      i crediti
  layout/ebook.css            la struttura di pagina, incassata in ogni pagina
  illustrations/cover.png     la copertina
  illustrations/cap-01.png .. cap-16.png   un disegno per capitolo

Uscita: le pagine in layout/pages/ (copertina, crediti, indice, orientamento
se presente, i sedici capitoli, fondamenti se presente dopo il capitolo 3,
allegati) e layout/manifest.json.

Dipendenze: libreria standard di Python 3 e il pacchetto `markdown` (3.5).
Deterministico: gli stessi ingressi producono sempre gli stessi byte.
"""

import html
import json
import re
import sys
from pathlib import Path

try:
    import markdown
except ImportError:
    print("compose_pages.py: errore: è richiesto il pacchetto 'markdown' (3.5)",
          file=sys.stderr)
    sys.exit(1)


BOOK_ID = "portoghese-brasiliano-per-italofoni"
BOOK_TITLE = "Portoghese brasiliano per italofoni"
COVER_TITLE = "Portoghese brasiliano per italofoni"
COVER_IMAGE_FILE = "cover.png"
COVER_ALT = (
    "Due adulti a un tavolino di un caffè, con un quaderno aperto, "
    "in una strada brasiliana al pomeriggio"
)

# Testo alternativo dei diagrammi vivi inseriti nei capitoli.
CHAPTER_ALTS = {
    "01": "Due cartelli: 0,80 è solo somiglianza; brasiliano è la variante del libro.",
    "02": "Sei coppie: esquisito/strano, cena/scena, burro/asino, caldo/brodo, máquina/apparecchio, a ponte/femminile.",
    "03": "Tre parole scritte e la lettura: não nàu', filho fìgliu, chave sciàvi. La n iniziale di não si pronuncia.",
    "04": "Due profili della testa: in lá il palato molle è sollevato e l'aria esce dalla bocca; in lã è abbassato e l'aria esce da bocca e naso. Letture là e là'.",
    "05": "Sillabe di leite, casa e Brasil. La sillaba forte è il blocco alto. Le letture sono lèici, càza e brazìu.",
    "06": "rua hùa, Brasil brazìu, casa càza. In basso, carro càhu diverso da caro càru.",
    "07": "Un bicchiere senza stelo, copo, accanto a un calice con lo stelo, taça.",
    "08": "Mappa fra la casa di Ana e l'ufficio di Bruno. Il libro va dall'ufficio alla casa: Traz o livro, verso chi parla; Vou levar o livro, via da chi parla. Você vem? Vou, cioè Vengo.",
    "09": "Albero di decisione per ser, estar e ficar: identità con Ana é professora; stato con Estou cansado; luogo, cambiamento e restare con Onde fica o banheiro, Ficou nervoso e Fiquei em casa.",
    "10": "Linea del tempo con adesso: punto per Ontem trabalhei; barra nel passato per Quando era criança, morava; barra interrotta per Estava estudando quando ele chegou; tratti ripetuti fino ad adesso per Tenho falado; barra che attraversa adesso per Estou estudando.",
    "11": "Quando você vem, domanda diretta. Se eu puder, vou, possibilità futura.",
    "12": "Ne prendo tre diventa Vou levar três. Non ci vado diventa Não vou lá.",
    "13": "Asse vicinanza-distanza con tre persone: você per il collega, a senhora per la nonna, o senhor per il signore anziano. La scena decide, non solo l'età.",
    "14": "Tre registri della stessa domanda: Cê tá onde, Você está onde, Onde você está. Il terzo è lo scritto sorvegliato.",
    "15": "Quattro intenzioni: Queria um café, Pode ser, Hoje não vou poder, Vou ver se consigo.",
    "16": "Matrice delle dodici settimane: pieno per il capitolo nuovo, contorno per il ripasso, stella per verifica o prova e triangolo per le tracce. Le settimane 4 e 8 hanno verifiche; la 12 ha la prova.",
}

# Occhiello e tema. Il numero nel titolo markdown resta nell'indice.
CHAPTER_OPEN = {
    "01": ("Capitolo 01 · La scelta", "tema-scelta"),
    "02": ("Capitolo 02 · Lessico", "tema-lessico"),
    "03": ("Capitolo 03 · Pronuncia", "tema-pronuncia"),
    "04": ("Capitolo 04 · Pronuncia", "tema-pronuncia"),
    "05": ("Capitolo 05 · Pronuncia", "tema-pronuncia"),
    "06": ("Capitolo 06 · Pronuncia", "tema-pronuncia"),
    "07": ("Capitolo 07 · Lessico", "tema-lessico"),
    "08": ("Capitolo 08 · Grammatica", "tema-grammatica"),
    "09": ("Capitolo 09 · Grammatica", "tema-grammatica"),
    "10": ("Capitolo 10 · Grammatica", "tema-grammatica"),
    "11": ("Capitolo 11 · Grammatica", "tema-grammatica"),
    "12": ("Capitolo 12 · Grammatica", "tema-grammatica"),
    "13": ("Capitolo 13 · Parlato", "tema-parlato"),
    "14": ("Capitolo 14 · Parlato", "tema-parlato"),
    "15": ("Capitolo 15 · Parlato", "tema-parlato"),
    "16": ("Capitolo 16 · Piano", "tema-piano"),
}

# Didascalia sotto il disegno: dice il punto, così il lettore non deve
# indovinarlo dalla figura.
CHAPTER_CAPTIONS = {
    "01": "0,80 misura parole simili, non quanto sia facile imparare. Il libro insegna il brasiliano.",
    "02": "La forma inganna. Il senso portoghese sta sotto la parola.",
    "03": "La lettura è di questo libro. In não la n iniziale si pronuncia: non chiudere come anno.",
    "04": "Cambia soprattutto il naso, e la a nasale è un po' più chiusa. Mão è la mano, mau è cattivo.",
    "05": "Il blocco alto è la sillaba forte: lèici, càza, brazìu. Non è una misura del suono.",
    "06": "Tre abitudini diverse: r in gola, l che diventa u, s sonora tra vocali.",
    "07": "Copo è il bicchiere. Taça è la coppa. Non sono lo stesso oggetto.",
    "08": "Stesso libro, due verbi. Ana lo vuole verso di sé. Bruno lo porta via da sé.",
    "09": "Ser classifica. Estar è lo stato di adesso. Ficar localizza, segnala un cambiamento o un restare.",
    "10": "Punto: fatto chiuso. Barra: sfondo, abitudine o azione in corso.",
    "11": "La domanda diretta resta al presente. La possibilità futura cambia forma.",
    "12": "Ne e ci non hanno un pronome corrispondente: resta il numero, o lá, o niente.",
    "13": "Você, a senhora e o senhor dipendono dalla scena, non da un'età fissa.",
    "14": "Stessa domanda, tre registri: amico, quotidiano, scritto sorvegliato.",
    "15": "Chiedere, accettare, rifiutare e rinviare non sono la stessa frase.",
    "16": "Pieno: capitolo nuovo. Contorno: ripasso. Stella: verifica o prova.",
}

CHAPTER_COUNT = 16
H2_RE = re.compile(r"<h2")


def fail(message):
    print("compose_pages.py: errore: %s" % message, file=sys.stderr)
    sys.exit(1)


def book_root():
    return Path(__file__).resolve().parent.parent


def rel(root, path):
    return str(path.relative_to(root))


def read_text(root, path):
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        fail("impossibile leggere %s: %s" % (rel(root, path), exc))


def write_text(root, path, text):
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError as exc:
        fail("impossibile scrivere %s: %s" % (rel(root, path), exc))


def escape_attr(value):
    """Escape per i valori di attributo: solo & < > e virgolette doppie.

    Apostrofi e « » restano letterali: l'HTML è UTF-8 puro, senza entità
    numeriche.
    """
    return (value.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;"))


def collect_chapters(root):
    """Restituisce i sedici file dei capitoli, in ordine di nome."""
    manuscript = root / "manuscript"
    if not manuscript.is_dir():
        fail("cartella mancante: manuscript/")
    chapters = sorted(manuscript.glob("[0-9][0-9]-*.md"))
    if len(chapters) != CHAPTER_COUNT:
        fail("attesi esattamente %d file dei capitoli in manuscript/[0-9][0-9]-*.md, trovati %d"
             % (CHAPTER_COUNT, len(chapters)))
    for number, path in enumerate(chapters, start=1):
        if path.name[:2] != "%02d" % number:
            fail("i capitoli devono essere numerati 01..16 in ordine, trovato %s"
                 % rel(root, path))
    return chapters


def check_illustrations(root):
    """Copertina e tutte le aperture usate dal compositore sono obbligatorie."""
    expected = ["illustrations/" + COVER_IMAGE_FILE]
    expected += ["illustrations/openers/op-%s.jpg" % key for key in OPENER_ALT]
    missing = [path for path in expected if not (root / path).is_file()]
    if missing:
        fail("file di illustrazione mancanti: %s" % ", ".join(missing))


def heading_text(md_text, name):
    """Testo della prima riga '# ' del markdown, senza il '# '."""
    for line in md_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    fail("%s: nessun titolo '# ' trovato" % name)
    return ""


def convert(md_text):
    return markdown.markdown(md_text, extensions=["tables", "sane_lists"])


def inject_heading_id(body, anchor, name, bookmark):
    """Trasforma il primo <h1> nel titolo di capitolo con ancora e classe."""
    if "<h1>" not in body:
        fail("%s: l'HTML convertito non ha un <h1> da ancorare" % name)
    opening = '<h1 id="%s" class="chapter-title" data-bookmark="%s">' % (
        anchor, escape_attr(bookmark))
    return body.replace("<h1>", opening, 1)


OPENER_ALT = {
    "00": "Luca comincia il percorso alla scrivania.",
    "01": "Luca parla in videochiamata con Ana, in Brasile.",
    "02": "Luca chiede il burro; il cameriere pensa a un asino.",
    "03": "Luca legge ad alta voce, Ana ascolta.",
    "04": "Luca prova le vocali nasali allo specchio.",
    "05": "Una padaria affollata: la frase sembra mangiata.",
    "06": "Rio e San Paolo: due modi di dire la s.",
    "07": "A cena da Ana: Luca scopre che copo è il bicchiere.",
    "08": "Ana a casa, Bruno in ufficio, un libro da spostare.",
    "09": "Ana è insegnante; stasera è stanca.",
    "10": "Ieri, da bambina, e adesso.",
    "11": "Se piove, non vado.",
    "12": "Alla feira: frutta e pane.",
    "13": "Chi chiamare você, chi o senhor.",
    "14": "Parlare tra amici.",
    "15": "Al bar: chiedere con cortesia.",
    "16": "Il kit dello studio quotidiano.",
    "F": "Luca si presenta a Bruno e Ana.",
    "ALL": "Gli strumenti da consultare.",
}


def opener_html(root, key):
    path = root / "illustrations" / "openers" / ("op-%s.jpg" % key)
    if not path.is_file():
        fail("apertura mancante: %s" % rel(root, path))
    alt = OPENER_ALT.get(key, "")
    if not alt:
        fail("testo alternativo mancante per l'apertura %s" % key)
    return ('<figure class="opener" data-opener="%s"><img '
            'src="../../illustrations/openers/op-%s.jpg" alt="%s" /></figure>'
            % (key, key, escape_attr(alt)))


def figure_html(number):
    """Diagramma a testo vivo. I capitoli 2 e 7 non ne hanno uno."""
    from html_figures import diagram_html
    return diagram_html(
        number,
        escape_attr(CHAPTER_ALTS[number]),
        html.escape(CHAPTER_CAPTIONS[number], quote=False),
    )


def insert_figures(body, figures):
    """Inserisce la k-esima figura subito prima della (k+1)-esima <h2."""
    positions = [match.start() for match in H2_RE.finditer(body)]
    inserts = {}
    tail = []
    for index, figure in enumerate(figures):
        position = index + 1  # indice 0-based della (k+1)-esima <h2
        if position < len(positions):
            inserts.setdefault(positions[position], []).append(figure)
        else:
            tail.append(figure)
    for position in sorted(inserts, reverse=True):
        body = body[:position] + "".join(inserts[position]) + body[position:]
    if tail:
        body = body + "".join(tail)
    return body


DIAGRAM_SLOT_RE = re.compile(
    r'<div\s+class="diagram-slot"\s+data-figure="([^"]+)"></div>'
)


def insert_named_figures(body):
    from html_figures import named_diagram_html

    def repl(match):
        name = match.group(1)
        figure = named_diagram_html(name)
        if not figure:
            fail("diagramma nominato sconosciuto: %s" % name)
        return figure

    return DIAGRAM_SLOT_RE.sub(repl, body)


NUM_PREFIX = re.compile(r"^\d+\.\s+")
H2_SPLIT = re.compile(r"(<h2\b[^>]*>.*?</h2>)", re.DOTALL)
TABLE_RE = re.compile(r"<table\b[^>]*>.*?</table>", re.DOTALL)
VOCAB_RE = re.compile(r'<table class="vocab">.*?</table>', re.DOTALL)
TD_RE = re.compile(r"<td\b[^>]*>.*?</td>", re.DOTALL)


def section_kind(title):
    """Classe del componente editoriale, a partire dal titolo di sezione."""
    low = title.strip().lower()
    if low.startswith("esercizi") or low.startswith("diagnosi") or low.startswith("prova finale"):
        return "comp-esercizio"
    if low.startswith("chiave"):
        return "comp-chiave"
    if low.startswith("da ricordare"):
        return "comp-ricordare"
    if low.startswith("note") or "scheda delle fonti" in low:
        return "comp-nota"
    if "dialogo" in low or low.startswith("tre scene") or low.startswith("tre battute"):
        return "comp-dialogo"
    return None


def inject_kicker(body, kicker):
    """Mette l'occhiello dentro l'h1 e toglie il numero già detto dall'occhiello."""
    if not kicker or "<h1 " not in body:
        return body

    def repl(match):
        inner = NUM_PREFIX.sub("", match.group(2)).strip()
        return (
            '%s<span class="chapter-kicker">%s </span>'
            '<span class="chapter-name">%s</span></h1>'
            % (match.group(1), html.escape(kicker), inner)
        )

    return re.sub(
        r'(<h1\b[^>]*>)(.*?)(</h1>)',
        repl,
        body,
        count=1,
        flags=re.DOTALL,
    )


def wrap_h2_sections(body):
    """Avvolge ogni sezione nel componente che le corrisponde."""
    parts = H2_SPLIT.split(body)
    if len(parts) < 3:
        return body
    out = [parts[0]]
    index = 1
    while index < len(parts):
        heading = parts[index]
        rest = parts[index + 1] if index + 1 < len(parts) else ""
        title = re.sub(r"<[^>]+>", "", heading)
        kind = section_kind(title)
        if kind:
            out.append('<section class="%s">%s%s</section>' % (kind, heading, rest))
        else:
            out.append(heading + rest)
        index += 2
    return "".join(out)


def reflow_vocab(body):
    """Tre carte per riga. Una riga corta si completa con celle vuote."""

    def repl(match):
        cells = TD_RE.findall(match.group(0))
        if not cells:
            return match.group(0)
        rows = []
        for start in range(0, len(cells), 3):
            chunk = cells[start:start + 3]
            while len(chunk) < 3:
                chunk.append('<td class="vocab-pad"></td>')
            rows.append("<tr>%s</tr>" % "".join(chunk))
        return '<table class="vocab">\n%s\n</table>' % "\n".join(rows)

    return VOCAB_RE.sub(repl, body)


def mark_tables(body):
    """Assegna alla tabella la funzione visiva, senza toccare il testo."""

    def repl(match):
        table = match.group(0)
        if any(name in table[:100] for name in ("vocab", "errore", "diagramma")):
            return table
        head = re.sub(r"<[^>]+>", " ", table[:700]).lower()
        kind = "table-base"
        th_count = len(re.findall(r"<th\b", table[:900]))
        if "inganna" in head or "parola italiana" in head or "senso che le dai" in head:
            kind = "table-falso"
        elif "si legge" in head or head.strip().startswith("segno"):
            kind = "table-suono"
        elif th_count >= 5 or "continui se" in head:
            kind = "table-piano"
        elif "vuoi" in head or "verbo" in head:
            kind = "table-confronto"
        data_rows = len(re.findall(r"<tr\b", table)) - (1 if "<th" in table else 0)
        if data_rows <= 8:
            kind += " keep-together"
        if table.startswith("<table>"):
            return table.replace("<table>", '<table class="%s">' % kind, 1)
        return table

    return TABLE_RE.sub(repl, body)


def mark_reading_columns(body):
    def repl_table(match):
        table = match.group(0)
        header = re.search(r"<tr\b[^>]*>.*?</tr>", table, flags=re.S)
        if not header:
            return table
        headings = re.findall(r"<th\b[^>]*>(.*?)</th>", header.group(0), flags=re.S)
        plain = [re.sub(r"<[^>]+>", "", item).strip().lower() for item in headings]
        if "si legge" not in plain:
            return table
        reading_index = plain.index("si legge")

        def repl_row(row_match):
            row = row_match.group(0)
            if "<th" in row:
                return row
            cells = list(re.finditer(r"(<td\b[^>]*>)(.*?)(</td>)", row, flags=re.S))
            if reading_index >= len(cells):
                return row
            cell = cells[reading_index]
            if 'class="tr"' in cell.group(2):
                return row
            replacement = (
                cell.group(1) + '<span class="tr" lang="it-x-trascr">'
                + cell.group(2) + "</span>" + cell.group(3)
            )
            return row[:cell.start()] + replacement + row[cell.end():]

        return re.sub(r"<tr\b[^>]*>.*?</tr>", repl_row, table, flags=re.S)

    return TABLE_RE.sub(repl_table, body)


def mark_short_boxes(body):
    def repl(match):
        section = match.group(0)
        items = len(re.findall(r"<li\b", section))
        if 0 < items <= 8:
            return section.replace('class="', 'class="keep-together ', 1)
        return section

    return re.sub(
        r'<section class="comp-(?:esercizio|chiave|ricordare)">.*?</section>',
        repl,
        body,
        flags=re.S,
    )


URL_RE = re.compile(r"(?<![\"'=])(https?://[^\s<>'\"]+)")


def link_urls(body):
    """Rende cliccabile un URL nudo, senza inserire un trattino di sillabazione."""

    def repl(match):
        raw = match.group(1)
        url = raw.rstrip(".,;)]")
        tail = raw[len(url):]
        return '<a href="%s">%s</a>%s' % (
            escape_attr(url), html.escape(url, quote=False), tail)

    return URL_RE.sub(repl, body)


ERRORE = {
    "02": ("Queria burro", "Queria manteiga"),
    "03": ("filho letto «filo»", "fìgliu"),
    "04": ("não chiuso come «anno»", "nàu'"),
    "05": ("leite → lèite", "lèici"),
    "06": ("passo con la doppia", "pàsu"),
    "07": ("sair per «salire»", "subir"),
    "08": ("Peço onde fica o banheiro", "Pergunto onde fica o banheiro"),
    "09": ("Sou cansado, oggi", "Estou cansado"),
    "10": ("Tenho comido, fatto finito", "Comi"),
    "11": ("Quando você vem, me avisa", "Quando você vier, me avisa"),
    "12": ("Ne tenho dois", "Tenho dois"),
    "13": ("A gente vamos", "A gente vai"),
    "14": ("Diz-me", "Me diz"),
    "15": ("Vou ver se consigo, per dire no", "Hoje não vou poder"),
    "F": ("você falo", "você fala"),
}


def insert_errore(body, number):
    pair = ERRORE.get(number)
    if not pair:
        return body
    card = (
        '<table class="errore"><tr>'
        '<td class="diresti"><strong>Diresti</strong><br /><s>%s</s></td>'
        '<td class="pt"><strong>In portoghese</strong><br />%s</td>'
        "</tr></table>"
        % (html.escape(pair[0], quote=False), html.escape(pair[1], quote=False))
    )
    marker = "</div>"
    position = body.find(marker)
    if position < 0:
        return body
    return body[:position + len(marker)] + card + body[position + len(marker):]


def mark_transcriptions(body):
    """Marca solo la lettura, mai il testo portoghese che la precede."""

    def mark_paragraph(match):
        inner = match.group(1)
        if not re.search(r"[àèìòù]", inner):
            return match.group(0)
        prefix, separator, reading = inner.partition(" – ")
        if separator and not re.search(r"[àèìòù]", prefix) and re.search(r"[àèìòù]", reading):
            marked = (
                prefix + separator
                + '<span class="tr" lang="it-x-trascr">' + reading + "</span>"
            )
        else:
            marked = '<span class="tr" lang="it-x-trascr">' + inner + "</span>"
        return "<p>" + marked + "</p>"

    def repl(match):
        inner = re.sub(r"<p>(.*?)</p>", mark_paragraph, match.group(1), flags=re.S)
        if 'class="tr"' in inner:
            return '<blockquote class="tr">' + inner + "</blockquote>"
        return match.group(0)

    return re.sub(r"<blockquote>\s*(.*?)\s*</blockquote>", repl, body, flags=re.S)


def polish_body(body, kicker):
    body = link_urls(body)
    body = insert_named_figures(body)
    body = inject_kicker(body, kicker)
    body = wrap_h2_sections(body)
    body = mark_short_boxes(body)
    body = reflow_vocab(body)
    body = mark_tables(body)
    body = mark_transcriptions(body)
    body = mark_reading_columns(body)
    return body


def cover_body():
    return ('<p class="cover-kicker">Corso contrastivo</p>\n'
            '<p class="cover-title">Portoghese brasiliano<br />per italofoni</p>\n'
            '<p class="cover-dek">Suoni, falsi amici e grammatica '
            'a cui l\'italiano non ti prepara</p>\n'
            '<p class="cover-rule"></p>\n'
            '<div class="cover-art"><img src="../../illustrations/%s" alt="%s" /></div>\n'
            '<p class="cover-author">Pedro Corgnati</p>'
            % (COVER_IMAGE_FILE, escape_attr(COVER_ALT)))


def contents_body(chapter_meta, allegati_title, orientamento_title, fondamenti_title):
    """Indice. I fondamenti stanno dopo il capitolo 3."""
    lines = ['<h1 id="indice">Indice</h1>']
    if orientamento_title:
        lines.append('<p class="contents-extra"><a href="#orientamento">%s</a></p>'
                     % html.escape(orientamento_title, quote=False))
    lines.append("<ol>")
    opened_second = False
    for number, title in chapter_meta:
        if number == "04" and fondamenti_title and not opened_second:
            lines.append("</ol>")
            lines.append('<p class="contents-extra"><a href="#fondamenti">%s</a></p>'
                         % html.escape(fondamenti_title, quote=False))
            lines.append('<ol start="4">')
            opened_second = True
        lines.append('<li><a href="#cap%s">%s</a></li>'
                     % (number, html.escape(title, quote=False)))
    lines.append("</ol>")
    lines.append('<p class="contents-extra"><a href="#allegati">%s</a></p>'
                 % html.escape(allegati_title, quote=False))
    return "\n".join(lines)


def page_document(title, css, page_class, content):
    if "ebook-chapter" in page_class.split():
        content = '<section class="chapter">\n%s\n</section>' % content
    return (
        "<!DOCTYPE html>\n"
        '<html lang="it">\n'
        "<head>\n"
        '<meta charset="utf-8" />\n'
        "<title>%s</title>\n"
        "</head>\n"
        "<body>\n"
        "<style>\n"
        "%s"
        "</style>\n"
        '<div lang="it">\n'
        '<div class="ebook-page %s">\n'
        "%s\n"
        "</div>\n"
        "</div>\n"
        "</body>\n"
        "</html>\n"
        % (html.escape(title, quote=False), css, page_class, content)
    )


def manifest_body(page_types):
    pages = [{"number": number, "type": page_type}
             for number, page_type in enumerate(page_types, start=1)]
    data = {
        "schema_version": "1.0.0",
        "book_id": BOOK_ID,
        "title": BOOK_TITLE,
        "language": "it",
        "format": {"size": "14x21cm",
                   "margins_mm": {"top": 18, "bottom": 18, "inner": 18, "outer": 18}},
        "font": {"family": "EB Garamond"},
        "pages": pages,
    }
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def main():
    root = book_root()
    chapters = collect_chapters(root)

    manuscript = root / "manuscript"
    allegati_path = manuscript / "anexos.md"
    crediti_path = manuscript / "creditos.md"
    css_path = root / "layout" / "ebook.css"
    for path in (allegati_path, crediti_path, css_path):
        if not path.is_file():
            fail("file di ingresso mancante: %s" % rel(root, path))

    css = read_text(root, css_path)
    if not css.endswith("\n"):
        css += "\n"
    check_illustrations(root)

    crediti_md = read_text(root, crediti_path)
    allegati_md = read_text(root, allegati_path)

    def section(filename, anchor):
        path = manuscript / filename
        if not path.is_file():
            return None
        name = "manuscript/" + filename
        md_text = read_text(root, path)
        title = heading_text(md_text, name)
        body = inject_heading_id(convert(md_text), anchor, name, title)
        if filename == "fondamenti.md":
            body = insert_errore(body, "F")
        return title, body

    orientamento = section("orientamento.md", "orientamento")
    if orientamento:
        orientamento = (orientamento[0], opener_html(root, "00") + orientamento[1])
    fondamenti = section("fondamenti.md", "fondamenti")
    if fondamenti:
        fondamenti = (fondamenti[0], opener_html(root, "F") + fondamenti[1])

    chapter_meta = []
    chapter_pages = []
    figures_total = 0
    for path in chapters:
        number = path.name[:2]
        name = "manuscript/" + path.name
        md_text = read_text(root, path)
        title = heading_text(md_text, name)
        body = convert(md_text)
        h2_count = len(H2_RE.findall(body))
        if h2_count < 2:
            fail("%s: il capitolo deve avere almeno due '## ', ne ha %d" % (name, h2_count))
        body = inject_heading_id(body, "cap" + number, name, title)
        figures = [item for item in [figure_html(number)] if item]
        body = insert_figures(body, figures)
        body = insert_errore(body, number)
        kicker, theme = CHAPTER_OPEN[number]
        body = opener_html(root, number) + body
        body = polish_body(body, kicker)
        figures_total += len(figures)
        chapter_meta.append((number, title))
        chapter_pages.append((title, "ebook-chapter %s cap-%s" % (theme, number), body, "chapter"))

    allegati_title = heading_text(allegati_md, "manuscript/anexos.md")
    allegati_html = opener_html(root, "ALL") + polish_body(
        inject_heading_id(
            convert(allegati_md), "allegati", "manuscript/anexos.md", allegati_title),
        "Consulta",
    )
    orientamento_title = orientamento[0] if orientamento else None
    fondamenti_title = fondamenti[0] if fondamenti else None

    # (titolo, classe, corpo, tipo nel manifest)
    pages = [
        (BOOK_TITLE, "ebook-cover", cover_body(), "cover"),
        (heading_text(crediti_md, "manuscript/creditos.md"),
         "ebook-credits", convert(crediti_md), "text"),
        ("Indice", "ebook-contents",
         contents_body(chapter_meta, allegati_title,
                       orientamento_title, fondamenti_title), "text"),
    ]
    if orientamento:
        pages.append((orientamento[0], "ebook-chapter tema-scelta",
                      polish_body(orientamento[1], "Orientamento"), "text"))
    for title, page_class, body, page_type in chapter_pages[:3]:
        pages.append((title, page_class, body, page_type))
    if fondamenti:
        pages.append((fondamenti[0], "ebook-chapter tema-grammatica",
                      polish_body(fondamenti[1], "Modulo · Grammatica"), "chapter"))
    for title, page_class, body, page_type in chapter_pages[3:]:
        pages.append((title, page_class, body, page_type))
    pages.append((allegati_title, "ebook-chapter tema-nota", allegati_html, "text"))

    pages_dir = root / "layout" / "pages"
    try:
        pages_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail("impossibile creare %s: %s" % (rel(root, pages_dir), exc))
    for old in sorted(pages_dir.glob("*.html")):
        try:
            old.unlink()
        except OSError as exc:
            fail("impossibile rimuovere la pagina vecchia %s: %s" % (rel(root, old), exc))

    page_types = []
    for index, (title, page_class, body, page_type) in enumerate(pages):
        filename = "%02d.html" % index
        page_types.append(page_type)
        write_text(root, pages_dir / filename,
                   page_document(title, css, page_class, body))
    write_text(root, root / "layout" / "manifest.json", manifest_body(page_types))

    print("compose_pages.py: scritte %d pagine (%d figure) in layout/pages/ e layout/manifest.json"
          % (len(pages), figures_total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
