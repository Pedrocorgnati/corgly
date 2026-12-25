import json
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def _fig(alt, inner, caption, key, svg=False):
    if svg:
        canvas = inner
    else:
        canvas = '<div role="img" aria-label="%s">%s</div>' % (alt, inner)
    vector_class = " diagramma-vetorial" if svg else ""
    return (
        '<figure class="ebook-figure diagramma%s" data-diagram="%s">%s'
        "<figcaption>%s</figcaption></figure>"
        % (vector_class, key, canvas, caption)
    )


def _cards(pairs):
    cells = []
    for title, body, kind in pairs:
        cells.append(
            '<td class="%s"><strong>%s</strong><br />%s</td>' % (kind, title, body)
        )
    return '<table class="diagramma"><tr>%s</tr></table>' % "".join(cells)


def _text(x, y, lines, size=28, fill="#252B2A", anchor="start", weight=400,
          style="normal"):
    if isinstance(lines, str):
        lines = [lines]
    attrs = (
        'x="%s" y="%s" font-family="Source Sans 3, sans-serif" '
        'font-size="%s" fill="%s" text-anchor="%s" font-weight="%s" '
        'font-style="%s"'
        % (x, y, size, fill, anchor, weight, style)
    )
    spans = []
    for index, line in enumerate(lines):
        dy = 0 if index == 0 else round(size * 1.18, 1)
        spans.append('<tspan x="%s" dy="%s">%s</tspan>' % (x, dy, escape(line)))
    return "<text %s>%s</text>" % (attrs, "".join(spans))


def _svg(key, alt, view_box, body, defs="", desc=""):
    marker = (
        '<marker id="arrow-%s" markerWidth="9" markerHeight="9" refX="8" '
        'refY="4.5" orient="auto"><path d="M0,0 L9,4.5 L0,9 Z" '
        'fill="#126B55" /></marker>' % key
    )
    description = "<desc>%s</desc>" % escape(desc or alt) if (desc or alt) else ""
    return (
        '<svg class="diagramma-svg" role="img" aria-label="%s" viewBox="%s" '
        'xmlns="http://www.w3.org/2000/svg">'
        "<title>%s</title>%s<defs>%s%s</defs>%s</svg>"
        % (alt, view_box, alt, description, marker, defs, body)
    )


def _line(x1, y1, x2, y2, key, color="#126B55", width=5, dash=""):
    dash_attr = ' stroke-dasharray="%s"' % dash if dash else ""
    return (
        '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" '
        'stroke-width="%s" stroke-linecap="round" marker-end="url(#arrow-%s)"%s />'
        % (x1, y1, x2, y2, color, width, key, dash_attr)
    )


def _oral_nasal(alt, cap):
    body = [
        _text(250, 38, "lá — orale", 32, "#285E78", "middle", 700),
        _text(750, 38, "lã — nasale", 32, "#126B55", "middle", 700),
        '<g transform="translate(0 45) scale(1 0.58) translate(0 -45)">',
        '<path d="M180 330 C95 305 70 230 92 145 C112 65 220 50 278 108 '
        'C305 135 298 163 330 184 L301 199 C306 252 270 289 228 301 L228 345" '
        'fill="none" stroke="#252B2A" stroke-width="7" stroke-linecap="round" />',
        '<path d="M680 330 C595 305 570 230 592 145 C612 65 720 50 778 108 '
        'C805 135 798 163 830 184 L801 199 C806 252 770 289 728 301 L728 345" '
        'fill="none" stroke="#252B2A" stroke-width="7" stroke-linecap="round" />',
        '<path d="M202 157 Q244 132 280 153" fill="none" stroke="#285E78" '
        'stroke-width="12" stroke-linecap="round" />',
        '<path d="M702 153 Q748 170 779 205" fill="none" stroke="#126B55" '
        'stroke-width="12" stroke-linecap="round" />',
        _line(230, 214, 350, 214, "svg-01", "#285E78", 7),
        _line(730, 214, 850, 214, "svg-01", "#126B55", 7),
        '<path d="M735 195 C770 145 806 133 850 143" fill="none" '
        'stroke="#126B55" stroke-width="7" stroke-linecap="round" '
        'marker-end="url(#arrow-svg-01)" />',
        '</g>',
        _text(250, 250, "aria dalla bocca", 28, "#285E78", "middle"),
        _text(750, 238, ["aria da bocca", "e naso"], 28, "#126B55", "middle"),
        _text(250, 305, "là", 36, "#285E78", "middle", 400, "italic"),
        _text(750, 305, "là'", 36, "#126B55", "middle", 400, "italic"),
    ]
    svg = _svg("svg-01", alt, "0 0 1000 320", "".join(body))
    return _fig(alt, svg, cap, "svg-01", True)


def _bring_take(alt, cap):
    body = [
        '<rect x="35" y="12" width="385" height="78" rx="22" fill="#DCEDE8" />',
        '<rect x="565" y="12" width="400" height="78" rx="22" fill="#E4EEF3" />',
        _text(228, 42, ["Ana: “Traz o livro!”", "verso chi parla"], 28, "#126B55", "middle"),
        _text(765, 42, ["Bruno: “Vou levar o livro.”", "via da chi parla"], 28, "#285E78", "middle"),
        '<g transform="translate(0 100) scale(1 0.62) translate(0 -110)">',
        '<path d="M55 285 L55 190 L145 120 L235 190 L235 285 Z" fill="#F4EFE6" '
        'stroke="#126B55" stroke-width="6" />',
        '<rect x="118" y="218" width="55" height="67" fill="#E5B45C" />',
        '<path d="M755 285 L755 155 L945 155 L945 285 Z" fill="#F4EFE6" '
        'stroke="#285E78" stroke-width="6" />',
        '<path d="M790 155 L790 110 L910 110 L910 155" fill="none" '
        'stroke="#285E78" stroke-width="6" />',
        '<rect x="805" y="195" width="92" height="60" rx="5" fill="#B07050" />',
        '<line x1="851" y1="198" x2="851" y2="252" stroke="#F4EFE6" stroke-width="4" />',
        '</g>',
        _line(790, 230, 210, 230, "svg-02", "#126B55", 7, "12 10"),
        _text(145, 263, "casa di Ana", 28, anchor="middle", weight=700),
        _text(850, 263, "ufficio di Bruno", 28, anchor="middle", weight=700),
        '<rect x="185" y="285" width="630" height="50" rx="20" fill="#F4EFE6" />',
        _text(500, 320, "Você vem?  →  Vou!  (Vengo!)", 30, "#252B2A", "middle", 700),
    ]
    svg = _svg("svg-02", alt, "0 0 1000 350", "".join(body))
    return _fig(alt, svg, cap, "svg-02", True)


def _verb_tree(alt, cap):
    body = [
        '<rect x="245" y="18" width="510" height="72" rx="18" fill="#1F3A33" />',
        _text(500, 64, 'In italiano dici “è” o “sono”', 30, "#FAF9F6", "middle", 700),
    ]
    columns = [
        (20, ["Che cos’è,", "com’è fatto?"], "ser", ["Ana é professora."], "#285E78"),
        (345, ["Com’è adesso,", "dov’è adesso?"], "estar", ["Estou cansado."], "#126B55"),
        (670, ["Luogo fisso,", "cambiamento, restare"], "ficar",
         ["Onde fica o banheiro?", "Ficou nervoso.", "Fiquei em casa."], "#8A6424"),
    ]
    for x, question, verb, examples, color in columns:
        center = x + 155
        body.extend([
            _line(500, 92, center, 145, "svg-03", color, 4),
            '<rect x="%s" y="150" width="310" height="370" rx="18" '
            'fill="#FAF9F6" stroke="%s" stroke-width="4" />' % (x, color),
            _text(center, 196, question, 28, color, "middle", 700),
            _text(center, 285, verb, 38, color, "middle", 700, "italic"),
        ])
        y = 350
        for example in examples:
            body.append(_text(center, y, example, 28, anchor="middle", style="italic"))
            y += 52
    svg = _svg("svg-03", alt, "0 0 1000 540", "".join(body))
    return _fig(alt, svg, cap, "svg-03", True)


def _tense_timeline(alt, cap):
    body = [
        _text(800, 35, "adesso", 28, "#8A6424", "middle", 700),
        '<line x1="800" y1="48" x2="800" y2="500" stroke="#8A6424" '
        'stroke-width="4" stroke-dasharray="10 8" />',
        _line(315, 525, 940, 525, "svg-04", "#252B2A", 4),
    ]
    rows = [
        (90, ["Ontem trabalhei."], "point"),
        (180, ["Quando era criança,", "morava…"], "past"),
        (285, ["Estava estudando", "quando ele chegou."], "interrupt"),
        (390, ["Tenho falado."], "repeat"),
        (480, ["Estou estudando."], "now"),
    ]
    for y, label, kind in rows:
        body.append(_text(20, y - 8, label, 28))
        if kind == "point":
            body.append('<circle cx="520" cy="%s" r="14" fill="#126B55" />' % (y - 18))
        elif kind == "past":
            body.append('<line x1="350" y1="%s" x2="660" y2="%s" '
                        'stroke="#285E78" stroke-width="18" stroke-linecap="round" />' % (y - 18, y - 18))
        elif kind == "interrupt":
            body.extend([
                '<line x1="350" y1="%s" x2="640" y2="%s" stroke="#285E78" '
                'stroke-width="18" stroke-linecap="round" />' % (y - 18, y - 18),
                '<circle cx="640" cy="%s" r="16" fill="#D67A65" />' % (y - 18),
            ])
        elif kind == "repeat":
            for x in (370, 455, 540, 625, 710, 795):
                body.append('<line x1="%s" y1="%s" x2="%s" y2="%s" '
                            'stroke="#126B55" stroke-width="10" stroke-linecap="round" />'
                            % (x, y - 35, x, y - 3))
        elif kind == "now":
            body.append('<line x1="650" y1="%s" x2="890" y2="%s" '
                        'stroke="#126B55" stroke-width="18" stroke-linecap="round" />' % (y - 18, y - 18))
    svg = _svg("svg-04", alt, "0 0 1000 550", "".join(body))
    return _fig(alt, svg, cap, "svg-04", True)


def _address_axis(alt, cap):
    defs = (
        '<clipPath id="face-a"><circle cx="170" cy="125" r="72" /></clipPath>'
        '<clipPath id="face-b"><circle cx="500" cy="125" r="72" /></clipPath>'
        '<clipPath id="face-c"><circle cx="830" cy="125" r="72" /></clipPath>'
        '<marker id="arrow-back-svg-05" markerWidth="9" markerHeight="9" '
        'refX="1" refY="4.5" orient="auto"><path d="M9,0 L0,4.5 L9,9 Z" '
        'fill="#126B55" /></marker>'
    )
    body = [
        '<circle cx="170" cy="125" r="76" fill="#DCEDE8" />',
        '<circle cx="500" cy="125" r="76" fill="#F4EFE6" />',
        '<circle cx="830" cy="125" r="76" fill="#E4EEF3" />',
        '<image href="../../assets/cast/ref-luca.png" x="91" y="46" width="158" '
        'height="158" preserveAspectRatio="xMidYMid slice" clip-path="url(#face-a)" />',
        '<image href="../../assets/cast/ref-lucia.png" x="421" y="46" width="158" '
        'height="158" preserveAspectRatio="xMidYMid slice" clip-path="url(#face-b)" />',
        '<image href="../../assets/cast/ref-antonio.png" x="751" y="46" width="158" '
        'height="158" preserveAspectRatio="xMidYMid slice" clip-path="url(#face-c)" />',
        '<line x1="120" y1="235" x2="880" y2="235" stroke="#126B55" '
        'stroke-width="5" marker-start="url(#arrow-back-svg-05)" '
        'marker-end="url(#arrow-svg-05)" />',
        _text(80, 220, "vicinanza", 28, "#126B55"),
        _text(920, 220, "distanza", 28, "#126B55", "end"),
        _text(170, 302, ["você", "collega"], 30, "#126B55", "middle", 700),
        _text(500, 302, ["a senhora", "nonna"], 30, "#252B2A", "middle", 700),
        _text(830, 302, ["o senhor", "signore anziano"], 30, "#285E78", "middle", 700),
        _text(500, 402, "La scena decide, non solo l’età", 30, anchor="middle", weight=700),
    ]
    svg = _svg("svg-05", alt, "0 0 1000 425", "".join(body), defs)
    return _fig(alt, svg, cap, "svg-05", True)


def _tu_map(alt, cap):
    data = json.loads((ROOT / "layout" / "data" / "brazil_states.json").read_text(encoding="utf-8"))
    # Classificazione allineata a F41+F86 (Q-01): prevalenza attestata solo in
    # molte località del Rio Grande do Sul; nessuna colorazione per fasce di
    # stato, perché F86 mostra quote variabili per località e interazione.
    prevalent = "#126B55"
    variable = "#D9DDD8"
    body = ['<g transform="translate(5,15) scale(0.92)">']
    for state in data["states"]:
        fill = prevalent if state["code"] == "RS" else variable
        body.append(
            '<path d="%s" fill="%s" stroke="#FAF9F6" stroke-width="1.2">'
            "<title>%s (%s)</title></path>"
            % (state["path"], fill, escape(state["name"]), state["code"])
        )
    body.append("</g>")
    legend = [
        (75, prevalent, ["Prevalente", "molte località del RS [F86]"]),
        (195, variable, ["Presente", "quote variabili per località"]),
    ]
    for y, color, lines in legend:
        body.extend([
            '<rect x="520" y="%s" width="55" height="55" fill="%s" stroke="#5E6864" '
            'stroke-width="2" />' % (y, color),
            _text(600, y + 24, lines, 28),
        ])
    body.extend([
        '<circle cx="330" cy="352" r="8" fill="#B07050" />',
        '<line x1="340" y1="348" x2="512" y2="322" stroke="#B07050" stroke-width="3" />',
        _text(520, 316, ["Nella città di San Paolo:", "quasi assente [F41]"], 28, "#B07050"),
        _text(520, 560, ["Uso indicativo: le quote cambiano per località", "e per tipo di interazione [F86]"], 28),
    ])
    svg = _svg("svg-06", alt, "0 0 1000 640", "".join(body))
    return _fig(alt, svg, cap, "svg-06", True)


PLAN_WEEKS = [
    {"new": "O·1·2", "review": "—", "tracks": []},
    {"new": "3", "review": "2", "tracks": ["03-01", "03-02"]},
    {"new": "F", "review": "3", "tracks": []},
    {"new": "4", "review": "F", "tracks": ["04-01"], "check": "verifica"},
    {"new": "5·6", "review": "4", "tracks": ["05-01", "06-01"]},
    {"new": "7", "review": "5", "tracks": []},
    {"new": "8", "review": "6·2", "tracks": []},
    {"new": "9", "review": "7", "tracks": [], "check": "verifica"},
    {"new": "10", "review": "8", "tracks": []},
    {"new": "11·12", "review": "9", "tracks": ["11-01"]},
    {"new": "13·14", "review": "10", "tracks": ["14-01"]},
    {"new": "15", "review": "2·7", "tracks": ["15-01"], "check": "prova"},
]


def _star(cx, cy):
    import math
    points = []
    for index in range(10):
        angle = -math.pi / 2 + index * math.pi / 5
        radius = 18 if index % 2 == 0 else 8
        points.append("%.1f,%.1f" % (cx + radius * math.cos(angle), cy + radius * math.sin(angle)))
    return '<polygon points="%s" fill="#E5B45C" stroke="#8A6424" stroke-width="2"><title>verifica o prova</title></polygon>' % " ".join(points)


def _study_matrix(alt, cap):
    body = []
    desc = []
    for panel, start in enumerate((0, 6)):
        top = 15 + panel * 275
        body.append(_text(15, top + 28, ["Nuovo /", "Ripasso"], 28, "#252B2A", weight=700))
        for offset, week in enumerate(PLAN_WEEKS[start:start + 6]):
            number = start + offset + 1
            x = 145 + offset * 140
            body.extend([
                '<rect x="%s" y="%s" width="128" height="48" fill="#1F3A33" />' % (x, top),
                _text(x + 64, top + 34, str(number), 30, "#FAF9F6", "middle", 700),
                '<rect x="%s" y="%s" width="128" height="70" fill="#DCEDE8" '
                'stroke="#126B55" stroke-width="3" />' % (x, top + 56),
                _text(x + 64, top + 101, week["new"], 28, "#126B55", "middle", 700),
                '<rect x="%s" y="%s" width="128" height="70" fill="#FAF9F6" '
                'stroke="#285E78" stroke-width="4" />' % (x, top + 134),
                _text(x + 64, top + 179, week["review"], 28, "#285E78", "middle"),
            ])
            symbols = []
            if week.get("check"):
                symbols.append(_star(x + 42, top + 237))
            if week["tracks"]:
                symbols.append(
                    '<polygon points="%s,%s %s,%s %s,%s" fill="#126B55">'
                    "<title>traccia %s</title></polygon>"
                    % (x + 84, top + 220, x + 84, top + 252, x + 108, top + 236,
                       ", ".join(week["tracks"]))
                )
            body.extend(symbols)
            desc.append("Settimana %d: nuovo %s; ripasso %s; %s; %s." % (
                number, week["new"], week["review"], week.get("check", "nessuna verifica"),
                "tracce " + ", ".join(week["tracks"]) if week["tracks"] else "nessuna traccia"))
    body.extend([
        '<polygon points="20,560 20,592 46,576" fill="#126B55" />',
        _text(55, 585, "traccia", 28, "#126B55"),
        _text(160, 585, "O = Orientamento · F = Fondamenti", 28, "#252B2A"),
    ])
    svg = _svg("svg-07", alt, "0 0 1000 600", "".join(body), desc=" ".join(desc))
    return _fig(alt, svg, cap, "svg-07", True)


def _flashcard_timeline(alt, cap):
    body = [_line(70, 95, 930, 95, "svg-08", "#126B55", 5)]
    nodes = [
        (80, "0", ["lunedì"]),
        (285, "1", ["martedì"]),
        (490, "3", ["venerdì"]),
        (695, "8", ["sabato dopo"]),
        (900, "21", ["sabato di tre", "settimane dopo"]),
    ]
    for x, days, weekdays in nodes:
        body.extend([
            _text(x, 45, "giorno " + days, 30, "#252B2A", "middle", 700),
            '<circle cx="%s" cy="95" r="22" fill="#E5B45C" stroke="#8A6424" '
            'stroke-width="4" />' % x,
            _text(x, 145, weekdays, 28, "#285E78", "middle"),
        ])
    svg = _svg("svg-08", alt, "0 0 1000 210", "".join(body))
    return _fig(alt, svg, cap, "svg-08", True)


DIAGRAMS = {
    "01": lambda alt, cap: _fig(
        alt,
        _cards([
            ("0,80", "Misura le parole simili,<br />non quanto è facile imparare.", "neutro"),
            ("Brasiliano", "La variante<br />di questo libro.", "giusto"),
        ]),
        cap,
        "cap-01",
    ),
    "03": lambda alt, cap: _fig(
        alt,
        _cards([
            ("à", "Sillaba forte<br /><em>càza</em>", "suono"),
            ("'", "Naso<br /><em>nàu'</em>", "suono"),
            ("h", "R in gola<br /><em>hùa</em>", "suono"),
            ("z", "S sonora<br /><em>càza</em>", "suono"),
        ]),
        cap,
        "cap-03",
    ),
    "04": _oral_nasal,
    "05": lambda alt, cap: _fig(
        alt,
        '<table class="diagramma barre"><tr>'
        '<td>lèi<br /><strong>ci</strong></td>'
        '<td><strong>cà</strong><br />za</td>'
        '<td>bra<br /><strong>zìu</strong></td>'
        "</tr><tr><td>leite</td><td>casa</td><td>Brasil</td></tr></table>",
        cap,
        "cap-05",
    ),
    "06": lambda alt, cap: _fig(
        alt,
        _cards([
            ("rua", "R in gola<br /><em>hùa</em>", "suono"),
            ("Brasil", "L finale → u<br /><em>brazìu</em>", "suono"),
            ("casa", "S sonora<br /><em>càza</em>", "suono"),
        ]),
        cap,
        "cap-06",
    ),
    "08": _bring_take,
    "09": _verb_tree,
    "10": _tense_timeline,
    "11": lambda alt, cap: _fig(
        alt,
        _cards([
            ("Domanda diretta", "<em>Quando você vem?</em><br />presente", "neutro"),
            ("Fatto ancora eventuale", "<em>Se eu puder, vou.</em><br />forma nuova", "giusto"),
        ]),
        cap,
        "cap-11",
    ),
    "12": lambda alt, cap: _fig(
        alt,
        _cards([
            ("Ne prendo tre", "<em>Ne</em>: in portoghese non c'è un pronome.<br /><em>Vou levar três.</em>", "neutro"),
            ("Non ci vado", "Resta il luogo, o niente.<br /><em>Não vou lá.</em>", "suono"),
        ]),
        cap,
        "cap-12",
    ),
    "13": _address_axis,
    "14": lambda alt, cap: _fig(
        alt,
        _cards([
            ("Amico", "<em>Cê tá onde?</em>", "neutro"),
            ("Quotidiano", "<em>Você está onde?</em>", "suono"),
            ("Scritto", "<em>Onde você está?</em>", "giusto"),
        ]),
        cap,
        "cap-14",
    ),
    "15": lambda alt, cap: _fig(
        alt,
        _cards([
            ("Accettare", "<em>Claro! Pode ser.</em>", "giusto"),
            ("Rifiutare", "<em>Hoje não vou poder.</em>", "sbagliato"),
            ("Verifico e ti dico", "<em>Vou ver se consigo e te aviso.</em>", "neutro"),
        ]),
        cap,
        "cap-15",
    ),
    "16": _study_matrix,
}


SKIP = {"02", "07"}


def diagram_html(number, alt, caption):
    if number in SKIP:
        return ""
    builder = DIAGRAMS.get(number)
    if builder is None:
        return ""
    return builder(alt, caption)


def named_diagram_html(name):
    if name == "svg-06":
        alt = ("Mappa indicativa dell'uso di tu in Brasile secondo F41 e F86: "
               "prevalente in molte località del Rio Grande do Sul, presente con "
               "quote variabili per località nelle altre regioni, quasi assente "
               "nella città di San Paolo.")
        cap = "Indicativo, secondo [F41] e [F86]. La scena e la varietà locale decidono la forma."
        return _tu_map(escape(alt, quote=True), escape(cap))
    if name == "svg-08":
        alt = "Serie delle flashcard: giorno 0, poi 1, 3, 8 e 21 giorni dal ripasso precedente: lunedì, martedì, venerdì, sabato dopo e sabato di tre settimane dopo."
        cap = "Ogni intervallo ricomincia dal ripasso precedente."
        return _flashcard_timeline(escape(alt, quote=True), escape(cap))
    return ""
