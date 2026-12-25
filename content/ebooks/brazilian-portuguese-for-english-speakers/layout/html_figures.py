"""Figuras tipograficas do ebook ingles. Texto vivo, corpo de 8 pt ou mais.

Register R3 (spec §7.2): live HTML/SVG with real, selectable text, 1.5 pt
stroke, 6 pt corners, book palette. R2 tiles (object photos) live in
illustrations/objects/ and are referenced by file name only after checking
export_bank_objects.py / MISSING.md for availability.
"""


def _track(code):
    return ('<span class="track" role="img" aria-label="Audio track">'
            '&#9654; %s</span>' % code)


def _ipa(text):
    return '<span class="ipa" lang="und-fonipa">[%s]</span>' % text


def _resp(text):
    return '<span class="resp">%s</span>' % text


def _objimg(name, alt):
    return ('<img class="vobj" src="../../illustrations/objects/%s.jpg" '
            'alt="%s" />' % (name, alt))


def _iconimg(name, alt):
    return ('<img class="vobj vobj-icon" '
            'src="../../illustrations/icons/%s.png" alt="%s" />'
            % (name, alt))


def _tile(obj, pt, ipa, resp, en, track, alt="", vowel=None, icon=None):
    """One half of a minimal-pair card: photo tile, icon or typographic tile."""
    if icon:
        pic = _iconimg(icon, alt)
    elif obj:
        pic = _objimg(obj, alt)
    else:
        pic = ('<span class="vobj vobj-vowel" lang="pt-BR" role="img" '
               'aria-label="Typographic tile, no object">%s</span>' % vowel)
    meta = " ".join(x for x in
                    [_ipa(ipa) if ipa else "", _resp(resp) if resp else ""] if x)
    chip = " " + _track(track) if track else ""
    return (
        '<div class="vtile">%s<span class="pt" lang="pt-BR">%s</span>'
        '<span class="vmeta">%s</span><span class="en">%s</span>%s</div>'
        % (pic, pt, meta, en, chip)
    )


def _paircard(left, label, right):
    return ('<div class="vpair">%s<div class="vcontrast">%s</div>%s</div>'
            % (left, label, right))


def img01():
    learned = [
        ("informação", "information"),
        ("nação", "nation"),
        ("possível", "possible"),
        ("universidade", "university"),
        ("ciência", "science"),
    ]
    talk = [
        ("tô", "I'm"),
        ("cadê", "where is"),
        ("né", "right?"),
        ("a gente", "we"),
        ("pra", "to / for"),
    ]
    left = "".join(_card(a, b) for a, b in learned)
    right = "".join(_card(a, b) for a, b in talk)
    return (
        '<div class="vsplit">'
        '<div class="vcol vcol-help"><p class="vlabel">On the page</p>'
        '<p class="vsub">Learned words. English helps here.</p>%s</div>'
        '<div class="vcol vcol-far"><p class="vlabel">In conversation</p>'
        '<p class="vsub">Everyday words. English helps little here.</p>%s</div>'
        '</div>' % (left, right)
    )


def _card(pt, en, note=""):
    extra = '<span class="en">%s</span>' % note if note else ""
    return (
        '<div class="vcard"><span class="pt" lang="pt-BR">%s</span>'
        '<span class="en">%s</span>%s</div>' % (pt, en, extra)
    )


def img02():
    rows = [
        ("information", "informação"),
        ("science", "ciência"),
        ("possible", "possível"),
        ("city", "cidade"),
    ]
    body = "".join(
        '<div class="vmachine"><span class="en">%s</span>'
        '<span class="varrow">&#8594;</span>'
        '<span class="pt" lang="pt-BR">%s</span></div>' % pair
        for pair in rows
    )
    return (
        body
        + '<p class="vnote"><span class="pt" lang="pt-BR">diferença</span>'
        '<span class="en">, not diferência. And realize is not realizar: '
        'check the meaning.</span></p>'
    )


def img03():
    """V-16: the ten false friends, four-line trap pattern (spec §5.4).

    Split 6 + 4 with a "(continued)" label so no page carries an empty
    card-frame bottom (spec §5.4 layout option).
    """
    items = [
        ("pretender", "i13-pretender", True, "to pretend", "to intend",
         "to pretend &#8594; fingir",
         "A suitcase with a boarding pass, for pretender, to intend (to travel)."),
        ("puxar", "porta", False, "to push", "to pull",
         "to push &#8594; empurrar", "A door with a handle, for puxar, to pull."),
        ("assistir", "televisao", False, "to assist", "to watch",
         "to assist &#8594; ajudar", "A television, for assistir, to watch."),
        ("livraria", "i17-livraria", True, "library", "a bookstore",
         "library &#8594; biblioteca",
         "A small bookstore, for livraria, a bookstore."),
        ("atualmente", "relogio", False, "actually", "currently",
         "actually &#8594; na verdade", "A clock, for atualmente, currently."),
        ("eventualmente", "i14-eventualmente", True, "eventually",
         "occasionally", "eventually &#8594; por fim",
         "A calendar with two days far apart, for eventualmente, occasionally."),
        ("realizar", "lista", False, "to realize (notice)", "to carry out",
         "to realize &#8594; perceber", "A checklist, for realizar, to carry out."),
        ("parentes", "familia", False, "parents", "relatives",
         "parents &#8594; pais", "A family group, for parentes, relatives."),
        ("oficina", "wrench", False, "office", "a workshop or garage",
         "office &#8594; escritório", "A wrench, for oficina, a workshop."),
        ("particular", "escola", False, "particular (usually)", "private",
         "specific &#8594; específico",
         "A school building, for particular, usually private."),
    ]

    def cards(chunk):
        return '<div class="vgrid">' + "".join(
            '<div class="vcard vcard-ff">%s'
            '<span class="pt" lang="pt-BR">%s</span>'
            '<span class="vbad">&#10007; %s</span>'
            '<span class="vtrue">&#10003; %s</span>'
            '<span class="vsay">%s</span></div>'
            % ((_iconimg(item[1], item[6]) if item[2]
                else _objimg(item[1], item[6])),
               item[0], item[3], item[4], item[5])
            for item in chunk
        ) + "</div>"

    return (cards(items[:6])
            + '<p class="vlabel vgrid-continued">(continued)</p>'
            + cards(items[6:]))


_PERSON = (
    '<circle cx="34" cy="32" r="12.5" fill="#174B66"/>'
    '<path d="M45 33 l7 3 -7 3 z" fill="#174B66"/>'
    '<path d="M20 82 Q20 50 34 47.5 L35 47.5 Q49 50 49 82 Z" fill="#174B66"/>'
)


def _paper_panel(word, word_class, strip, caption):
    color = "#174B66" if word_class == "pt" else "#3B3F42"
    return (
        '<div class="vpanel">'
        '<svg viewBox="0 0 100 86" role="img" aria-label="%s">'
        '<rect x="0" y="0" width="100" height="86" rx="4" fill="#FFFDF8"/>'
        '<line x1="6" y1="82" x2="94" y2="82" stroke="#D5E0E6" stroke-width="1"/>'
        '%s%s'
        '<text x="50" y="13" text-anchor="middle" font-size="9" font-weight="bold" '
        'fill="%s" font-family="sans-serif">%s</text>'
        '</svg>'
        '<p class="vcap">%s</p>'
        '</div>'
        % (caption, _PERSON, strip, color, word, caption)
    )


# The same vertical paper strip, hung in front of the mouth, in all three
# panels (spec §5.2).
_STRIP_STILL = (
    '<rect x="46" y="36" width="9" height="30" fill="#FFFFFF" '
    'stroke="#174B66" stroke-width="1.2"/>'
)
_STRIP_FLIES = (
    '<g transform="rotate(38 46 66)">'
    '<rect x="46" y="36" width="9" height="30" fill="#FFFFFF" '
    'stroke="#174B66" stroke-width="1.2"/></g>'
    '<path d="M58 40 q5 2 7 7" fill="none" stroke="#DC705E" '
    'stroke-width="1.4" stroke-dasharray="2.4 2"/>'
    '<path d="M62 32 q8 3 11 10" fill="none" stroke="#DC705E" '
    'stroke-width="1.4" stroke-dasharray="2.4 2"/>'
)


def img04():
    """V-19: the paper test in three panels (replaces the PNG)."""
    return (
        '<div class="vpaper" role="img" aria-label="Three panels of the paper '
        'test. Daniel holds a paper strip in front of his mouth, says the '
        'English word pin and the strip flies, then says the Portuguese word '
        'pato and the strip stays still.">'
        + _paper_panel("", "en", _STRIP_STILL,
                       "1. Hold the strip in front of your mouth.")
        + _paper_panel("&#8220;pin&#8221;", "en", _STRIP_FLIES,
                       "2. English pin: the strip flies.")
        + _paper_panel("pato", "pt", _STRIP_STILL,
                       "3. Portuguese pato: the strip stays still.")
        + "</div>"
    )


def img05():
    """V-20: eight minimal-pair cards, twin tiles with a contrast label."""
    cards = [
        _paircard(
            _tile("duck", "pato", "ˈpatu", "PAH-too", "duck", "A3.01",
                  "A duck, for pato, duck."),
            "no puff / voiced",
            _tile(None, "bato", "ˈbatu", "BAH-too", "I hit", "A3.02",
                  "A fist knocking on a door, for bato, I hit.",
                  icon="i15-bato")),
        _paircard(
            _tile("nota-musical", "tom", "tõ", "TÕ", "tone", "A3.03",
                  "A musical note, for tom, tone."),
            "no puff / voiced",
            _tile("gift", "dom", "dõ", "DÕ", "gift", "A3.04",
                  "A gift box, for dom, gift.")),
        _paircard(
            _tile("glue", "cola", "ˈkɔlɐ", "KÓ-lah", "glue", "A3.05",
                  "A glue stick, for cola, glue."),
            "no puff / voiced",
            _tile("collar", "gola", "ˈgɔlɐ", "GÓ-lah", "collar", "A3.06",
                  "A shirt collar, for gola, collar.")),
        _paircard(
            _tile("avo-homem", "avô", "aˈvo", "ah-VÔ", "grandfather", "A3.07",
                  "An elderly man, for avô, grandfather."),
            "closed &#244; / open &#243;",
            _tile("avo", "avó", "aˈvɔ", "ah-VÓ", "grandmother", "A3.08",
                  "An elderly woman, for avó, grandmother.")),
        _paircard(
            _tile(None, "pôde", "ˈpodʒi", "PÔ-jee", "managed to", "A3.09",
                  "", "&#244;"),
            "closed &#244; / open &#243;",
            _tile(None, "pode", "ˈpɔdʒi", "PÓ-jee", "can", "A3.10", "", "&#243;")),
        _paircard(
            _tile(None, "sede", "ˈsedʒi", "SÊ-jee", "thirst", "A3.11",
                  "A glass of water, for sede, thirst.", icon="i08-sede-agua"),
            "closed &#234; / open &#233;",
            _tile("predio", "sede", "ˈsɛdʒi", "SÉ-jee", "headquarters", "A3.12",
                  "An office building, for sede, headquarters.")),
        _paircard(
            _tile("hand", "mão", "mɐ̃w̃", "MÃW", "hand", "A3.13",
                  "An open hand, for mão, hand."),
            "nasal / oral",
            _tile(None, "mau", "maw", "MAW", "bad", "A3.14",
                  "A thumbs-down, for mau, bad.", icon="i09-mau")),
        _paircard(
            _tile("yarn", "lã", "lɐ̃", "LÃ", "wool", "A3.15",
                  "A ball of yarn, for lã, wool."),
            "nasal / oral",
            _tile(None, "lá", "la", "LAH", "there", "A3.16",
                  "A hand pointing far away, for lá, there.", icon="i16-la")),
    ]
    return '<div class="vpairgrid">' + "".join(cards) + "</div>"


def img06():
    """V-23: caro x carro pair card with IPA, respelling and chips."""
    return (
        '<div class="vsplit">'
        '<div class="vcol vcol-far"><p class="vlabel">Changes the word</p>'
        '<div class="vpair vpair-flat">'
        + _tile("price", "caro", "ˈkaɾu", "KAH-roo", "expensive", "A4.01",
                "A blank price tag, for caro, expensive.")
        + '<div class="vcontrast">tap / strong r</div>'
        + _tile("car", "carro", "ˈkahu", "KAH-hoo", "car", "A4.04",
                "A small car with no badge, for carro.")
        + '</div></div>'
        '<div class="vcol vcol-help"><p class="vlabel">Accent, in the usual case</p>'
        '<p class="pt" lang="pt-BR">Brasil</p>'
        '<p class="en">l at the end of a syllable sounds like w</p>'
        '<p class="pt" lang="pt-BR">os dois</p>'
        '<p class="en">s at the end of a syllable, before a voiced sound</p></div>'
        '</div>'
    )


def img07():
    rows = [
        ("Tap", "caro", "The tongue tip strikes once, then leaves."),
        ("Strong r", "carro, rua", "Like the h of &#8220;house&#8221; in many accents."),
        ("s before a voiced sound", "os dois, desde", "The s is voiced. The spelling stays."),
        ("l at the end of a syllable", "Brasil, sol", "The l becomes a w on the vowel."),
    ]
    body = "".join(
        "<tr><td>%s</td><td lang=\"pt-BR\">%s</td><td>%s</td></tr>" % row
        for row in rows
    )
    return (
        '<table class="vtable"><thead><tr>'
        "<th>Sound</th><th>Example</th><th>What the mouth does</th>"
        "</tr></thead><tbody>%s</tbody></table>" % body
    )


def img08():
    """V-28: ser / estar / ficar vignettes with verb-color tags (spec §5.3)."""
    cells = [
        ("i11-medica", True, "Ela é médica.", "ser", "who someone is", "A5.01",
         "A woman doctor, for Ela é médica."),
        ("i12-cansado", True, "Estou cansado.", "estar", "a state right now",
         "A5.02", "A tired man yawning, for Estou cansado."),
        ("aeroporto", False, "Estou no aeroporto agora.", "estar",
         "where a person is now", "A5.03", "An airport arrivals hall."),
        ("reuniao", False, "A reunião é na sala 3.", "ser", "where an event is",
         "A5.13", "A meeting room."),
        ("i18-mapa", True, "Onde fica a clínica?", "ficar", "where a place sits",
         "A5.05", "A folded map with a pin, for o mapa / Onde fica a clínica?."),
        ("porta", False, "A porta ficou aberta.", "ficar",
         "a change, or a result", "A5.14", "A door left ajar."),
    ]
    body = "".join(
        '<div class="vcard vcard-verb">%s'
        '<span class="pt" lang="pt-BR">%s</span>'
        '<span class="vverb vverb-%s">%s</span>'
        '<span class="en">%s</span>%s</div>'
        % ((_iconimg(cell[0], cell[6]) if cell[1]
            else _objimg(cell[0], cell[6])),
           cell[2], cell[3], cell[3], cell[4],
           " " + _track(cell[5]) if cell[5] else "")
        for cell in cells
    )
    return '<div class="vgrid vgrid-3">' + body + '</div>'


def img09():
    return (
        '<div class="vfan">'
        '<p class="vlabel">English &#8220;I&#8217;ve&#8230;&#8221; is three Portuguese shapes</p>'
        '<div class="vcard"><span class="en">Finished, and it still matters</span>'
        '<span class="pt" lang="pt-BR">Já vi esse filme.</span>'
        '<span class="vbad">Tenho visto esse filme.</span></div>'
        '<div class="vcard"><span class="en">Still true</span>'
        '<span class="pt" lang="pt-BR">Moro aqui há anos.</span></div>'
        '<div class="vcard"><span class="en">A recent stretch</span>'
        '<span class="pt" lang="pt-BR">Tenho estudado.</span></div>'
        '<p class="vnote en">After quando and se, a future event is not the English present: '
        'Quando eu chegar em casa, eu te ligo. A habit stays in the ordinary present: '
        'Quando eu chego cedo.</p></div>'
    )


def img10():
    """V-35: the same lines said to a friend and written out in full (§5.1)."""
    chat = [
        ("Oi, cadê o João?", "Hi, where&#8217;s João?", "vchat-a"),
        ("Ele tá lá fora. Vamo esperar?", "He&#8217;s outside. Should we wait?",
         "vchat-b"),
        ("Tá, então a gente espera.", "OK, so we&#8217;ll wait.", "vchat-a"),
    ]
    full = [
        ("Olá, onde está o João?", "Hello, where is João?"),
        ("Ele está lá fora. Vamos esperar?", "He is outside. Should we wait?"),
        ("Está bem, então nós esperamos.", "All right, then we will wait."),
    ]
    chat_html = "".join(
        '<div class="%s"><p class="pt" lang="pt-BR">%s</p>'
        '<p class="en">%s</p></div>' % (cls, pt, en)
        for pt, en, cls in chat
    )
    full_html = "".join(
        '<p class="vmail-line"><span class="pt" lang="pt-BR">%s</span>'
        '<span class="en">%s</span></p>' % pair
        for pair in full
    )
    mini_mail = (
        '<div class="vmail-mini">'
        '<p class="vmail-mini-sub"><span class="pt" lang="pt-BR">Assunto:</span>'
        ' Reuni&#227;o de hoje</p>'
        '<p class="vmail-mini-line"><span class="pt" lang="pt-BR">Ol&#225;, Ana. '
        'O Jo&#227;o j&#225; saiu e chega em dez minutos. Podemos esperar '
        'por ele?</span></p>'
        '<p class="en">Subject: Today&#8217;s meeting &#8212; Hi, Ana. '
        'Jo&#227;o has already left and will arrive in ten minutes. Can we '
        'wait for him?</p>'
        '</div>'
    )
    return (
        '<div class="vsplit">'
        '<div class="vcol vmock-chat"><p class="vlabel">Said to a friend</p>'
        '%s</div>'
        '<div class="vcol vmock-full"><p class="vlabel">The same lines in full'
        '</p><div class="vfull-block">%s</div></div>'
        '</div>%s' % (chat_html, full_html, mini_mail)
    )


def img11():
    """V-40: three versions of declining lunch, as speech balloons."""
    cols = [
        ("Direct",
         '<div class="vbal"><p class="pt" lang="pt-BR">Não posso hoje.</p>'
         '<p class="en">I can&#8217;t today.</p></div>',
         '<p class="vtagline">A bare no. Correct, and it can land hard.</p>',
         ""),
        ("Polite",
         '<div class="vbal"><p class="pt" lang="pt-BR">Gostaria muito, mas '
         'hoje não vai dar.</p><p class="en">I&#8217;d love to, but '
         'I can&#8217;t make it today.</p></div>'
         '<div class="vbal vbal-alt"><p class="pt" lang="pt-BR">Bem que eu '
         'queria, mas hoje não vai dar.</p><p class="en">I wish I could, but '
         'I can&#8217;t make it today.</p></div>',
         '<p class="vtagline">The clear refusal, when they need to know. '
         '%s</p>' % _track("A7.17"),
         ""),
        ("What you may hear",
         '<div class="vbal vbal-warn"><p class="pt" lang="pt-BR">Vou ver se '
         'dá e te aviso, tá?</p><p class="en">I&#8217;ll see if it works out '
         'and let you know, OK?</p></div>',
         '<p class="vtagline vtagline-warn">Can already be a no. Do not '
         'leave anyone waiting on it.</p>',
         ""),
    ]
    return '<div class="vsplit vsplit-3">' + "".join(
        '<div class="vcol"><p class="vlabel">%s</p>%s%s</div>'
        % (col[0], col[1], col[2])
        for col in cols
    ) + "</div>"

def img12():
    """V-42 fallback (no phonetic validation): the b/d/g closure drill as a
    typographic card, real text, no mouth drawings."""
    return (
        '<div class="vsplit">'
        '<div class="vcol vcol-help"><p class="vlabel">Portuguese: a full '
        'stop</p>'
        '<p class="pt" lang="pt-BR">cada = KAH-dah</p>'
        '<p class="en">The lips or the tongue close completely, then release. '
        'The air stops for a moment.</p></div>'
        '<div class="vcol vcol-far"><p class="vlabel">The Spanish habit to '
        'refuse</p>'
        '<p class="vbad">air keeps flowing</p>'
        '<p class="en">Between vowels, a Spanish-trained mouth softens b, d '
        'and g into an incomplete consonant. Portuguese wants the full '
        'closure.</p></div>'
        '</div>'
        '<p class="vnote">The drill: <span class="pt" lang="pt-BR">cada</span> '
        '%s &middot; <span class="pt" lang="pt-BR">lado</span> %s &middot; '
        '<span class="pt" lang="pt-BR">fogo</span> %s &mdash; say each word, '
        'then a short phrase, then conversation speed.</p>'
        % (_track("A8.01"), _track("A8.02"), _track("A8.03"))
    )


def img13():
    days = ["0 study", "1", "3", "8", "27", "retire"]
    steps = "".join('<span class="vstep">%s</span>' % day for day in days)
    return (
        '<div class="vpath">%s</div>'
        '<p class="vnote en">Right away, and right: the card moves to the next day. '
        'A miss, or a hesitation, brings it back to day 1. About ten minutes a day.</p>'
        % steps
    )


def img14():
    """V-48: compact ear-training poster, chips AX.xx per word."""
    groups = [
        ("The puff", "voiceless first, voiced second",
         [("pato", "AX.01"), ("bato", "AX.02"), ("tom", "AX.03"),
          ("dom", "AX.04"), ("cola", "AX.05"), ("gola", "AX.06")]),
        ("Mid vowels", "closed against open",
         [("avô", "AX.07"), ("avó", "AX.08"), ("pôde", "AX.09"),
          ("pode", "AX.10"), ("sede", "AX.11"), ("sede", "AX.12")]),
        ("Nasal and oral", "the vowel, not a consonant",
         [("mão", "AX.13"), ("mau", "AX.14"), ("lã", "AX.15"),
          ("lá", "AX.16"), ("não", "AX.17")]),
    ]
    out = []
    for title, hint, pairs in groups:
        lines = "".join(
            '<p class="vposter-line"><span class="pt" lang="pt-BR">%s</span>'
            '%s</p>' % (word, _track(code))
            for word, code in pairs)
        out.append(
            '<div class="vcol vcol-poster"><p class="vlabel">%s</p>'
            '<p class="vposter-hint">%s</p>%s</div>' % (title, hint, lines))
    return ('<div class="vsplit vsplit-3" role="img" aria-label="Poster of '
            'pairs for the ear. The puff: pato, bato, tom, dom, cola, gola. '
            'Mid vowels: avô, avó, pôde, pode, sede, sede. Nasal and oral: '
            'mão, mau, lã, lá, and não, whose ão is nasal.">'
            + "".join(out) + "</div>")


FIGURES = {
    "IMG01": img01,
    "IMG02": img02,
    "IMG03": img03,
    "IMG04": img04,
    "IMG05": img05,
    "IMG06": img06,
    "IMG07": img07,
    "IMG08": img08,
    "IMG09": img09,
    "IMG10": img10,
    "IMG11": img11,
    "IMG12": img12,
    "IMG13": img13,
    "IMG14": img14,
}


def html_for(image_id):
    builder = FIGURES.get(image_id)
    if builder is None:
        return None
    return builder()
