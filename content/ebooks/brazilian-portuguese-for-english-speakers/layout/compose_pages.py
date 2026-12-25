#!/usr/bin/env python3
"""Compose the print pages of the ebook from the manuscript.

Reads the manuscript of "Brazilian Portuguese for English Speakers: A Strategy
Guide for False Beginners" and writes one self-contained HTML page per print
page into layout/pages/, plus layout/manifest.json. generate.py reads those
pages and renders the PDF with WeasyPrint; the pages are not edited by hand.

Pipeline of the visuals, per the art direction (three registers R1/R2/R3):
  - Chapter openers (R1 scenes) come from illustrations/openers/<anchor>.jpg;
    each file is named for the chapter whose brief its content actually
    matches, and OPENER_ALT below describes what the image really shows.
  - In-chapter figures are built by html_figures.py as live HTML/SVG with
    real, selectable text (register R3); the PNG files in illustrations/ are
    only the fallback for figures html_figures.py does not (yet) draw, plus
    the cover art (IMG00).
  - Vocabulary objects (R2) live in illustrations/objects/ as white-ground
    clay-style JPGs exported from the author's Corgly bank; cards that use
    them are composed in HTML.

Inputs (under the book directory, i.e. the parent of layout/):
  manuscript/0[1-9]-*.md     the nine chapters, in file-name order
  manuscript/appendix.md     the appendix
  manuscript/credits.md      credits and notices
  manuscript/images-plan.md  the image table (IMG00..IMG14)
  layout/ebook.css           the page furniture, inlined into every page
  illustrations/             cover PNG, opener JPGs, figure PNGs, objects

Dependencies: Python 3 standard library and the `markdown` package (3.5).
Deterministic: the same inputs always produce the same bytes.
"""

import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

try:
    import markdown
except ImportError:
    print("compose_pages.py: error: the 'markdown' package (3.5) is required",
          file=sys.stderr)
    sys.exit(1)


BOOK_ID = "brazilian-portuguese-for-english-speakers"
BOOK_TITLE = ("Brazilian Portuguese for English Speakers: "
              "A Strategy Guide for False Beginners")
BOOK_AUTHOR = "Pedro Corgnati"
BOOK_DESCRIPTION = ("A strategy guide to Brazilian Portuguese for English "
                    "speakers who studied before: cognates and false friends, "
                    "the sounds that change meaning, the grammar traps "
                    "English sets, and how Brazilians really talk.")
BOOK_KEYWORDS = ("Brazilian Portuguese, Portuguese for English speakers, "
                 "false beginners, cognates, false friends, pronunciation, "
                 "self-study")
BOOK_DATE = "2026-10-23"
COVER_TITLE = "Brazilian Portuguese for English Speakers"
COVER_SUBTITLE = "A Strategy Guide for False Beginners"
COVER_IMAGE_ID = "IMG00"
COVER_IMAGE_FILE = "img00-cover-strategy-guide-false-beginner.png"

IMG_IDS = ["IMG%02d" % n for n in range(15)]

# Image -> page that carries it, in the order the figures appear in the page.
CHAPTER_IMAGES = {
    "01": ["IMG01"],
    "02": ["IMG02", "IMG03"],
    "03": ["IMG04", "IMG05"],
    "04": ["IMG06", "IMG07"],
    "05": ["IMG08", "IMG09"],
    "06": ["IMG10"],
    "07": ["IMG11"],
    "08": ["IMG12"],
    "09": ["IMG13"],
}
APPENDIX_IMAGES = ["IMG14"]

H2_RE = re.compile(r"<h2")

# Visual boxes. The class is added to the h2 and, for the callouts, the
# whole block is wrapped so the PDF can show where to act.
SECTION_CLASSES = (
    ("If you speak Spanish", "section-spanish"),
    ("If your English is not North American", "section-variety"),
    ("If your English is British", "section-variety"),
    ("Self-test", "section-test"),
    ("Answer key", "section-key"),
    ("Come back to this chapter", "section-review"),
    ("Where to spend your time", "section-priority"),
)

HEADING_IDS = {
    "Sources": "sources",
    "What to do next": "what-next",
    "How to use the companion audio": "companion-audio",
}


# --- Visual-program polish (spec §7.4) --------------------------------------

HEADPHONE_SVG = (
    '<svg class="ticon" viewBox="0 0 12 12" aria-hidden="true" '
    'focusable="false">'
    '<path d="M1.8 10 V6.6 a4.2 4.2 0 0 1 8.4 0 V10" fill="none" '
    'stroke="#174B66" stroke-width="1.3"/>'
    '<rect x="0.7" y="6.4" width="2.3" height="3.4" rx="1" fill="#174B66"/>'
    '<rect x="9" y="6.4" width="2.3" height="3.4" rx="1" fill="#174B66"/>'
    '</svg>'
)

_CHECK_ICON = (
    '<svg viewBox="0 0 16 16" aria-hidden="true" focusable="false">'
    '<path d="M3 8.4 L6.6 12 L13 4.4" fill="none" stroke="#258A77" '
    'stroke-width="1.8"/></svg>'
)

_SVGI = '<svg class="secicon" viewBox="0 0 16 16" aria-hidden="true" focusable="false">%s</svg>'

SECTION_ICONS = {
    "section-spanish": _SVGI % (
        '<rect x="1" y="2" width="6.4" height="4.6" rx="1.4" fill="none" '
        'stroke="#174B66" stroke-width="1.4"/>'
        '<path d="M3 6.6 L3 8 L4.6 6.6" fill="none" stroke="#174B66" '
        'stroke-width="1.4"/>'
        '<rect x="8.6" y="8.4" width="6.4" height="4.6" rx="1.4" fill="none" '
        'stroke="#174B66" stroke-width="1.4"/>'
        '<path d="M13 13 L13 14.4 L11.6 13" fill="none" stroke="#174B66" '
        'stroke-width="1.4"/>'
        '<path d="M7.4 5 H8.6 M8 4.2 L8.6 5 L8 5.8" fill="none" '
        'stroke="#174B66" stroke-width="1.2"/>'),
    "section-variety": _SVGI % (
        '<circle cx="8" cy="8" r="6" fill="none" stroke="#174B66" '
        'stroke-width="1.4"/>'
        '<ellipse cx="8" cy="8" rx="2.6" ry="6" fill="none" '
        'stroke="#174B66" stroke-width="1.2"/>'
        '<path d="M2.2 8 H13.8" fill="none" stroke="#174B66" '
        'stroke-width="1.2"/>'),
    "section-test": _SVGI % (
        '<path d="M3.2 12.8 L4.2 9.6 L10.4 3.4 L12.6 5.6 L6.4 11.8 Z" '
        'fill="none" stroke="#174B66" stroke-width="1.4"/>'
        '<path d="M9.4 4.4 L11.6 6.6" fill="none" stroke="#174B66" '
        'stroke-width="1.2"/>'),
    "section-key": _SVGI % (
        '<circle cx="8" cy="8" r="6" fill="none" stroke="#174B66" '
        'stroke-width="1.4"/>'
        '<path d="M5 8.4 L7.4 10.8 L11.4 5.4" fill="none" stroke="#174B66" '
        'stroke-width="1.4"/>'),
    "section-review": _SVGI % (
        '<path d="M12.8 8 a4.8 4.8 0 1 1 -1.6 -3.6" fill="none" '
        'stroke="#174B66" stroke-width="1.4"/>'
        '<path d="M13.4 2.4 V5.4 H10.4" fill="none" stroke="#174B66" '
        'stroke-width="1.4"/>'),
    "section-priority": _SVGI % (
        '<circle cx="8" cy="8" r="6" fill="none" stroke="#174B66" '
        'stroke-width="1.4"/>'
        '<path d="M10.6 5.4 L9 9 L5.4 10.6 L7 7 Z" fill="#174B66"/>'),
}

LISTENING_ICON = _SVGI % (
    '<path d="M2.5 12 V8.4 a5.5 5.5 0 0 1 11 0 V12" fill="none" '
    'stroke="#174B66" stroke-width="1.4"/>'
    '<rect x="1.2" y="8" width="2.6" height="4" rx="1" fill="#174B66"/>'
    '<rect x="12.2" y="8" width="2.6" height="4" rx="1" fill="#174B66"/>')

TRACK_RE = re.compile(
    r'(<span class="track" role="img" aria-label="Audio track">)'
    r'(?:&#9654;|\u25b6)\s*')
LI_BOLD_RE = re.compile(r"(<li>)<strong>(.*?)</strong>", re.DOTALL)
PRIORITY_RE = re.compile(
    r'(<section class="section-priority-block">\s*)(<h2[^>]*>.*?</h2>)\s*<p>(.*?)</p>',
    re.DOTALL)
LISTENING_H3 = "<h3>Listening check</h3>"
LISTENING_RE = re.compile(
    r"(<h3 class=\"listening-check\">.*?</h3>\s*<p>.*?</p>)", re.DOTALL)
WRITELINES = (
    '<div class="writelines" role="img" '
    'aria-label="Five ruled lines for writing your answers">'
    "<i></i><i></i><i></i><i></i><i></i></div>"
)
CITE_RE = re.compile(r'(<a href="#src-\d+">\d+</a>)')


# --- Portuguese language marking (spec §7.1) --------------------------------

# Seed words bootstrap the lexicon; the rest is collected from the
# manuscript's own Portuguese spans (bold examples and .pt blocks).
PT_SEED = set("""
vou vai vamos vamo ele ela eles elas eu tu gente pra pro estou sou ser estar
ter tem tinha teve falo fala falam ir falar chegar chega morar moro mora
ajudar ajuda
""".split())

# Tokens that may sit inside a Portuguese run without being proof of one.
PT_JOINER = set("""
a o as os de do da dos das em no na nos nas um uma uns umas e ou se que por
para com sem ao à aos às pelo pela pelos pelas num numa me te lhe lhes seu
sua meu minha teu nossa nossos nossas dele dela deles delas isso isto aqui
ali onde quando como porque quem qual cujo muito muita pouco poucos cada vez
vezes fim ontem hoje depois antes assim também tambem
""".split())

# Common English words: never evidence of Portuguese, even when they appear
# inside a bold span that mixes the two languages ("avô or avó?").
EN_BLOCK = set("""
the be to of and a in that have i it for not on with he as you do at this but
his by from they we say her she or an will my one all would there their what
so up out if about who get which go me when make can like time no just him
know take people into year your good some could them see other than then now
look only come its over think also back after use two how our work first well
way even new want because any these give day most us is are was were been has
had did said each many more much very still own same tell set under while
last might great old off never right big high such why men part end against
three small put another between front answer wise knew bird stress stop
manage managed open letter word sound pair chapter question write cover table
book page line key test check listening example sentence phrase meaning form
full english speaker brazilian brazil doing does done
""".split())

ACCENTED = re.compile(r"[\u00c0-\u00ff\u1ea0-\u1eff]")
PT_SPAN_RE = re.compile(
    r'<span[^>]*?(?:lang="pt-BR"|class="[^"]*")[^>]*>(.*?)</span>',
    re.DOTALL)
CLASS_RE = re.compile(r'class="([^"]*)"')
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
WORD_RE = re.compile(r"[^\W\d_]+(?:[-'’/][^\W\d_]+)*", re.UNICODE)


def _pt_spans(md):
    for match in PT_SPAN_RE.finditer(md):
        tag = match.group(0)
        class_match = CLASS_RE.search(tag)
        classes = class_match.group(1).split() if class_match else []
        if "pt" in classes or 'lang="pt-BR"' in tag:
            yield re.sub(r"<[^>]+>", " ", match.group(1))


def build_pt_lexicon(md_texts):
    """Collect the ASCII Portuguese words used in PT-marked spans."""
    lexicon = set()
    for md in md_texts:
        candidates = list(_pt_spans(md))
        candidates.extend(BOLD_RE.findall(md))
        for text in candidates:
            if ACCENTED.search(text) or any(
                    word.lower() in PT_SEED for word in WORD_RE.findall(text)):
                for word in WORD_RE.findall(text):
                    w = word.lower()
                    if len(w) > 1 and not ACCENTED.search(w) \
                            and w not in EN_BLOCK:
                        lexicon.add(w)
    lexicon.update(PT_SEED)
    return lexicon


_TOKEN_RE = re.compile(r"""
    (?P<word>[^\W\d_]+(?:[-'’/][^\W\d_]+)*)
    | (?P<space>\s+)
    | (?P<other>.)
""", re.VERBOSE | re.UNICODE)


def _wrap_pt_text(text, lexicon):
    """Wrap maximal Portuguese runs of a text node in lang spans."""
    tokens = []
    for match in _TOKEN_RE.finditer(text):
        kind = ("word" if match.lastgroup == "word"
                else "space" if match.lastgroup == "space" else "other")
        tokens.append((kind, match.group(0)))
    out = []
    index = 0
    size = len(tokens)
    while index < size:
        kind, value = tokens[index]
        if kind != "word" or not _word_ptish(value, lexicon):
            out.append(html.escape(value))
            index += 1
            continue
        # Grow a run across spaces while the next word can still be
        # Portuguese (lexicon, joiner, accented, or a Capitalized name
        # riding along, such as the "Paulo" of "São Paulo").
        run = [value]
        strong = _token_is_pt(value, lexicon)
        cursor = index + 1
        while cursor + 1 < size and tokens[cursor][0] == "space" \
                and tokens[cursor + 1][0] == "word" \
                and _word_ptish(tokens[cursor + 1][1], lexicon):
            run.append(" ")
            run.append(tokens[cursor + 1][1])
            if not strong:
                strong = _token_is_pt(tokens[cursor + 1][1], lexicon)
            cursor += 2
        joined = "".join(run)
        if strong:
            out.append('<span lang="pt-BR">%s</span>' % html.escape(joined))
        else:
            out.append(html.escape(joined))
        index = cursor
    return "".join(out)


def _word_ptish(word, lexicon):
    if ACCENTED.search(word):
        return True
    lowered = word.lower()
    if lowered in PT_JOINER or lowered in lexicon:
        return True
    # A Capitalized token may be a proper name riding along with a
    # Portuguese phrase ("São Paulo", "Onde fica a clínica?").
    return word[0].isupper() and not word.isupper()


def _token_is_pt(word, lexicon):
    if ACCENTED.search(word):
        return True
    lowered = word.lower()
    return lowered in lexicon and lowered not in PT_JOINER


class _PtLangParser(HTMLParser):
    """Rewrite text nodes, skipping elements that already carry a lang."""

    SKIP_CLASSES = {"track", "ipa", "resp"}

    def __init__(self, lexicon):
        super().__init__(convert_charrefs=True)
        self.lexicon = lexicon
        self.parts = []
        self._skip_depth = 0

    def handle_starttag(self, tag, attrs):
        self.parts.append(self.get_starttag_text())
        attr = dict(attrs)
        if self._skip_depth:
            self._skip_depth += 1
            return
        if attr.get("lang") or tag in ("style", "script"):
            self._skip_depth = 1
            return
        classes = (attr.get("class") or "").split()
        if any(cls in self.SKIP_CLASSES for cls in classes):
            self._skip_depth = 1

    def handle_startendtag(self, tag, attrs):
        self.parts.append(self.get_starttag_text())

    def handle_endtag(self, tag):
        self.parts.append("</%s>" % tag)
        if self._skip_depth:
            self._skip_depth -= 1

    def handle_data(self, data):
        if self._skip_depth:
            self.parts.append(html.escape(data))
        else:
            self.parts.append(_wrap_pt_text(data, self.lexicon))

    def handle_entityref(self, name):
        self.parts.append("&%s;" % name)

    def handle_charref(self, name):
        self.parts.append("&#%s;" % name)

    def handle_comment(self, data):
        self.parts.append("<!--%s-->" % data)


def wrap_pt_lang(body, lexicon):
    """Mark Portuguese runs with lang="pt-BR" (spec §7.1)."""
    parser = _PtLangParser(lexicon)
    parser.feed(body)
    parser.close()
    return "".join(parser.parts)


def priority_ladder(paragraph_html):
    """Turn the running paragraph into a numbered priority ladder (§7.4.4).

    Inline markup (citation links, spans) is preserved: the split happens on
    sentence boundaries in the HTML string, never inside a tag.
    """
    text = paragraph_html.strip()
    sentences = [s.strip() for s in re.split(
        r'(?<=[.!?])\s+(?=[A-Z"\u201c(\[])', text) if s.strip()]
    if len(sentences) < 2:
        return "<p>%s</p>" % text
    items = "".join(
        '<li><span class="vladder-n">%d</span><p>%s</p></li>'
        % (number, sentence)
        for number, sentence in enumerate(sentences, start=1)
    )
    return '<ol class="vladder">%s</ol>' % items


def polish(body):
    """Post-processing for the whole converted chapter (figures included).

    - audio chips: headphone SVG icon in place of the triangle glyph (§7.4.2);
    - leading bold inside a list item is Portuguese (M5): wrap in .pt;
    - Listening check boxes get five write-in lines (§7.4.10);
    - "Where to spend your time" becomes a numbered ladder (§7.4.4);
    - citation numbers become raised, still linked (spec §5.6).
    """
    body = TRACK_RE.sub(lambda m: m.group(1) + HEADPHONE_SVG + " ", body)
    body = LI_BOLD_RE.sub(
        r'\1<span class="pt" lang="pt-BR"><strong>\2</strong></span>', body)
    body = body.replace(
        LISTENING_H3,
        '<h3 class="listening-check">' + LISTENING_ICON + "Listening check</h3>")
    body = LISTENING_RE.sub(lambda m: m.group(1) + WRITELINES, body)
    body = PRIORITY_RE.sub(
        lambda m: m.group(1) + m.group(2) + priority_ladder(m.group(3)),
        body)
    body = CITE_RE.sub(r'<sup class="cite">\1</sup>', body)
    return body


def fail(message):
    print("compose_pages.py: error: %s" % message, file=sys.stderr)
    sys.exit(1)


def book_root():
    return Path(__file__).resolve().parent.parent


def rel(root, path):
    return str(path.relative_to(root))


def read_text(root, path):
    try:
        return path.read_text(encoding="utf-8")
    except OSError as exc:
        fail("cannot read %s: %s" % (rel(root, path), exc))


def write_text(root, path, text):
    try:
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
    except OSError as exc:
        fail("cannot write %s: %s" % (rel(root, path), exc))


def collect_chapters(root):
    """Return the nine chapter files ordered by name."""
    manuscript = root / "manuscript"
    if not manuscript.is_dir():
        fail("missing directory manuscript/")
    chapters = sorted(manuscript.glob("0[1-9]-*.md"))
    if len(chapters) != 9:
        fail("expected exactly 9 chapter files matching manuscript/0[1-9]-*.md, found %d"
             % len(chapters))
    for number, path in enumerate(chapters, start=1):
        if path.name[:2] != "%02d" % number:
            fail("chapter files must be numbered 01..09 in order, got %s" % rel(root, path))
    return chapters


def parse_images_plan(text):
    """Parse the markdown table of images-plan.md into {id: entry}."""
    plan = {}
    for line in text.splitlines():
        if not line.startswith("| IMG"):
            continue
        cells = [cell.strip() for cell in line.split("|")]
        if len(cells) != 7 or cells[0] != "" or cells[-1] != "":
            fail("manuscript/images-plan.md: cannot parse row: %s" % line)
        image_id, chapter, purpose, ratio, filename = cells[1:6]
        if image_id in plan:
            fail("manuscript/images-plan.md: duplicated row for %s" % image_id)
        plan[image_id] = {"chapter": chapter, "purpose": purpose,
                          "ratio": ratio, "file": filename}
    missing = [image_id for image_id in IMG_IDS if image_id not in plan]
    extra = sorted(image_id for image_id in plan if image_id not in IMG_IDS)
    if missing or extra:
        fail("manuscript/images-plan.md: expected exactly IMG00..IMG14; missing: %s; unexpected: %s"
             % (", ".join(missing) or "none", ", ".join(extra) or "none"))
    return plan


def check_image_map(plan):
    """The image map must use IMG01..IMG14 once each and match the table."""
    used = []
    for image_ids in CHAPTER_IMAGES.values():
        used.extend(image_ids)
    used.extend(APPENDIX_IMAGES)
    if sorted(used) != sorted(IMG_IDS[1:]):
        fail("image map must use IMG01..IMG14 exactly once")

    expected = {}
    for number, image_ids in CHAPTER_IMAGES.items():
        for image_id in image_ids:
            expected[image_id] = str(int(number))
    for image_id in APPENDIX_IMAGES:
        expected[image_id] = "appendix"
    for image_id in sorted(expected):
        found = plan[image_id]["chapter"]
        if found != expected[image_id]:
            fail("manuscript/images-plan.md: %s is mapped to chapter %s but the table says '%s'"
                 % (image_id, expected[image_id], found))

    cover = plan[COVER_IMAGE_ID]
    if cover["chapter"] != "cover":
        fail("manuscript/images-plan.md: IMG00 must have chapter 'cover', got '%s'"
             % cover["chapter"])
    if cover["file"] != COVER_IMAGE_FILE:
        fail("manuscript/images-plan.md: IMG00 file name must be %s, got %s"
             % (COVER_IMAGE_FILE, cover["file"]))


def check_illustrations(root, plan):
    missing = []
    for image_id in IMG_IDS:
        path = "illustrations/" + plan[image_id]["file"]
        if not (root / path).is_file():
            missing.append(path)
    if missing:
        fail("missing illustration file(s): %s" % ", ".join(missing))


def heading_text(md_text, name):
    """Text of the first '# ' line of the markdown, without the '# '."""
    for line in md_text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    fail("%s: no '# ' heading found" % name)
    return ""


RESPELLING = re.compile(
    r"(?<![\wÀ-ÿ])((?:[\wÀ-ÿ]+-){1,}[\wÀ-ÿ]+)(?![\wÀ-ÿ])")


def protect_respellings(md_text):
    """Keep a respelling such as KAH-zah on one line.

    Ordinary hyphens stay ordinary hyphens. A nowrap span stops the
    line break. URLs are hidden first so a hyphen inside an address
    is never treated as a respelling.
    """
    urls = []

    def hide(match):
        urls.append(match.group(0))
        return "\x00URL%d\x00" % (len(urls) - 1)

    hidden = re.sub(r"https?://[^\s)>\]]+", hide, md_text)
    tags = []

    def hide_tag(match):
        tags.append(match.group(0))
        return "\x00TAG%d\x00" % (len(tags) - 1)

    hidden = re.sub(r"<[^>]+>", hide_tag, hidden)

    def repl(match):
        token = match.group(1)
        if "http" in token or "%" in token:
            return token
        if re.search(r"[A-ZÀ-Ý]{2}|[êéôóãõÊÉÔÓÃÕĩĨ]", token):
            return '<span class="resp">%s</span>' % token
        return token

    wrapped = RESPELLING.sub(repl, hidden)

    def restore_tag(match):
        return tags[int(match.group(1))]

    wrapped = re.sub(r"\x00TAG(\d+)\x00", restore_tag, wrapped)

    def restore(match):
        return urls[int(match.group(1))]

    return re.sub(r"\x00URL(\d+)\x00", restore, wrapped)


IPA_MARK = re.compile(r"[ˈˌɐɑəɛɔɨʉɯɤʌɾʒʃɲʎβɣðθɦɹɻẽĩõũ]")


def wrap_ipa(html_text):
    """Put phonetic brackets in a span the IPA font can see. Skip tags."""
    parts = re.split(r"(<[^>]+>)", html_text)
    token = re.compile(r"\[([^\[\]<>]{1,60})\]")

    def repl(match):
        inner = match.group(1)
        if IPA_MARK.search(inner):
            return '<span class="ipa" lang="und-fonipa">[%s]</span>' % inner
        return match.group(0)

    out = []
    for part in parts:
        if part.startswith("<"):
            out.append(part)
        else:
            out.append(token.sub(repl, part))
    return "".join(out)


def convert(md_text):
    return wrap_ipa(markdown.markdown(
        protect_respellings(md_text), extensions=["tables", "sane_lists"]))


def present_title(body, anchor, title, name):
    """Anchor the h1 and split a chapter or appendix title into kicker plus name.

    The words stay the manuscript heading. Only the visual structure changes,
    so the contents entry and the running head can use the same title.
    """
    if "<h1>" not in body:
        fail("%s: converted HTML has no <h1> to anchor" % name)
    match = re.match(r"(Chapter \d+|Appendix): (.+)$", title)
    if not match:
        return body.replace(
            "<h1>", '<h1 id="%s" class="chapter-title">' % anchor, 1)
    kicker, rest = match.group(1), match.group(2)
    # The visible title is two blocks. A text separator between them would
    # become its own line. The bookmark label carries the separator instead.
    label = "%s — %s" % (kicker, rest)
    inner = ('<span class="ch-kicker">%s</span>'
             '<span class="ch-name">%s</span>'
             % (html.escape(kicker), html.escape(rest)))
    new_h1 = ('<h1 id="%s" class="chapter-title" data-bookmark="%s">%s</h1>'
              % (anchor, html.escape(label, quote=True), inner))
    body = re.sub(r"<h1>.*?</h1>", new_h1, body, count=1, flags=re.DOTALL)
    return apply_opener(body, anchor, root_for_opener())


# Chapter opener art (spec §9.3). New 4:3 scenes live in illustrations/scenes/;
# the earlier openers stay in illustrations/openers/. ALT describes what the
# image really shows; the ch02 sign word PUXE is composed in type on top of
# the blank sign in the painting.
OPENER_ART = {
    "ch01": ("scenes/ch01-opener-page-vs-chat.jpg",
             "Daniel reads a museum label with ease on one side, and looks "
             "lost in a fast conversation at a Brazilian bus stop on the "
             "other."),
    "ch02": ("scenes/ch02-opener-bookstore-door.jpg", ""),
    "ch03": ("openers/ch03.jpg",
             "Daniel greets Marina's grandmother at Sunday lunch. Her "
             "grandfather sits beside her."),
    "ch04": ("openers/ch04.jpg",
             "Daniel is surprised by the price of a small car while Marina "
             "laughs."),
    "ch05": ("openers/ch05.jpg",
             "Daniel waits in an airport arrivals hall and waves to Marina."),
    "ch06": ("scenes/ch06-opener-padaria-street.jpg",
             "Morning outside a neighborhood bakery: Daniel listens as "
             "Marina talks fast and laughs."),
    "ch07": ("openers/ch07.jpg",
             "In an office, Marina and two colleagues go over a report "
             "around a table covered with papers, a city view behind them."),
    "ch08": ("scenes/ch08-opener-retune.jpg",
             "A hand tunes an old radio between two stacks of books: "
             "retuning Spanish habits for Portuguese."),
    "ch09": ("scenes/ch09-opener-study-desk.jpg",
             "A study desk with flashcards, a calendar with a few days "
             "circled, headphones and coffee."),
    "appendix": ("openers/appendix.jpg",
                 "At a street market, Daniel checks a pocket card while a "
                 "vendor points to mangoes."),
}

OPENER_ALT_CH02 = ("Daniel pushes a bookstore door labeled PUXE (pull) while "
                   "the assistant mimes pulling it toward her.")


def root_for_opener():
    return Path(__file__).resolve().parent.parent


def after_checklist(text):
    """The opener goal as 3-4+ checklist items with check icons (§7.4.1)."""
    plain = re.sub(r"<[^>]+>", "", text).strip()
    items = [re.sub(r"^and\s+", "", item.strip())
             for item in plain.split(";") if item.strip()]
    if not items:
        return ""
    lis = "".join(
        "<li>%s<span>%s</span></li>" % (_CHECK_ICON, html.escape(item))
        for item in items
    )
    return ('<div class="after-can%s">'
            '<p class="after-label">After this chapter you can</p>'
            '<ul class="after-list">%s</ul></div>' % (
                " after-can-tall" if len(items) >= 4 else "", lis))


def apply_opener(body, anchor, root):
    """Abertura ilustrada: a imagem, o titulo, o objetivo e o chip de audio.

    The audio chip moves inside the "After this chapter you can" box, as its
    last line, so the opener never spills a chip-only page (spec §6). The
    ch02 sign word PUXE is set in type over the blank sign in the painting.
    """
    entry = OPENER_ART.get(anchor)
    if entry is None:
        return body
    rel_path, alt = entry
    path = root / "illustrations" / rel_path
    if not path.is_file():
        return body
    if anchor == "ch02":
        alt = OPENER_ALT_CH02
    audio = ""
    match = re.search(r'<p class="chapter-audio">.*?</p>', body, re.DOTALL)
    if match:
        audio = match.group(0)
        body = body[:match.start()] + body[match.end():]
    after = ""
    match = re.search(
        r"<p><strong>After this chapter you can:</strong>(.*?)</p>",
        body, re.DOTALL)
    if match:
        after = after_checklist(match.group(1))
        body = body[:match.start()] + body[match.end():]
    heading = ""
    match = re.search(r"<h1\b.*?</h1>", body, re.DOTALL)
    if match:
        heading = match.group(0)
        body = body[:match.start()] + body[match.end():]
    if after and audio:
        audio_inner = re.sub(r"^<p class=\"chapter-audio\">(.*)</p>$",
                             r"\1", audio, flags=re.DOTALL)
        after = after.replace(
            "</ul></div>",
            '</ul><p class="after-audio">%s</p></div>' % audio_inner)
        audio = ""
    tall = " chapter-opener-tall" if "after-can-tall" in after else ""
    if anchor == "ch02":
        figure = (
            '<div class="opener-fig"><img src="../../illustrations/%s" '
            'alt="%s" /><span class="opener-puxe" lang="pt-BR">PUXE</span>'
            '</div>' % (rel_path, html.escape(alt)))
    else:
        figure = ('<img src="../../illustrations/%s" alt="%s" />'
                  % (rel_path, html.escape(alt)))
    opener = (
        '<section class="chapter-opener%s">'
        "%s%s%s%s</section>"
        % (tall, figure, heading, after, audio)
    )
    return opener + body


def figure_html(image_id, plan):
    entry = plan[image_id]
    caption = entry["purpose"]
    from html_figures import html_for
    drawn = html_for(image_id)
    if drawn:
        return ('<figure class="ebook-figure ebook-diagram" id="%s">'
                '%s<figcaption>%s</figcaption></figure>'
                % (image_id.lower(), drawn, html.escape(caption)))
    return ('<figure class="ebook-figure" id="%s">'
            '<img src="../../illustrations/%s" alt="%s" />'
            '<figcaption>%s</figcaption>'
            '</figure>'
            % (image_id.lower(), entry["file"],
               html.escape(entry["purpose"]), html.escape(caption)))


def section_class(h2_html):
    text = re.sub(r"<[^>]+>", "", h2_html)
    for prefix, css_class in SECTION_CLASSES:
        if text.startswith(prefix):
            return css_class
    return "section-teach"


def wrap_sections(body):
    """Give each h2 a class, and wrap the callout blocks."""
    parts = re.split(r"(?=<h2[ >])", body)
    out = [parts[0]]
    for part in parts[1:]:
        css_class = section_class(part)
        heading_match = re.match(r"<h2[^>]*>(.*?)</h2>", part, re.DOTALL)
        heading = re.sub(r"<[^>]+>", "", heading_match.group(1)) if heading_match else ""
        element_id = HEADING_IDS.get(heading.strip(), "")
        id_attr = ' id="%s"' % element_id if element_id else ""
        part = re.sub(
            r"^<h2>", '<h2%s class="%s">' % (id_attr, css_class), part, count=1)
        icon = SECTION_ICONS.get(css_class)
        if icon:
            part = re.sub(r"^(<h2[^>]*>)", r"\1" + icon, part, count=1)
        if css_class != "section-teach":
            part = '<section class="%s-block">\n%s</section>\n' % (css_class, part)
        out.append(part)
    return "".join(out)


def insert_figures(body, figures):
    """Insert the k-th figure just before the (k+1)-th <h2, else at the end."""
    positions = [match.start() for match in H2_RE.finditer(body)]
    inserts = {}
    tail = []
    for index, figure in enumerate(figures):
        position = index + 1  # 0-based index of the (k+1)-th <h2
        if position < len(positions):
            inserts.setdefault(positions[position], []).append(figure)
        else:
            tail.append(figure)
    for position in sorted(inserts, reverse=True):
        body = body[:position] + "".join(inserts[position]) + body[position:]
    if tail:
        body = body + "".join(tail)
    return body


def cover_body(plan):
    purpose = plan[COVER_IMAGE_ID]["purpose"]
    alt = ("%s: %s. %s" % (COVER_TITLE, COVER_SUBTITLE, purpose))
    return (
        '<p class="cover-kicker">False beginners</p>\n'
        '<p class="cover-title">Brazilian Portuguese<br>for English Speakers</p>\n'
        '<p class="cover-subtitle">%s</p>\n'
        '<hr class="cover-rule" />\n'
        '<p class="cover-foot">Cognates and false friends, the sounds that '
        'change meaning, the grammar traps English sets, and how Brazilians '
        'really talk.</p>\n'
        '<div class="cover-art"><img src="../../illustrations/%s" alt="%s" /></div>\n'
        '<p class="cover-author">Pedro Corgnati</p>'
        % (html.escape(COVER_SUBTITLE), COVER_IMAGE_FILE, html.escape(alt))
    )


def contents_body(chapter_meta, appendix_title):
    lines = [
        '<h1 id="contents" class="chapter-title" data-bookmark="Contents">Contents</h1>',
        "<ol>",
        '<li><a href="#howto">How to use this book</a></li>',
    ]
    for number, title in chapter_meta:
        lines.append('<li><a href="#ch%s">%s</a></li>' % (number, html.escape(title)))
    lines.append('<li><a href="#appendix">%s</a></li>' % html.escape(appendix_title))
    lines.append('<li><a href="#what-next">What to do next</a></li>')
    lines.append('<li><a href="#sources">Sources</a></li>')
    lines.append("</ol>")
    return "\n".join(lines)


def title_page():
    return (
        '<p class="title-kicker">False beginners</p>\n'
        '<h1 id="title-page" class="chapter-title" data-bookmark="Title page">'
        'Brazilian Portuguese<br>for English Speakers</h1>\n'
        '<p class="title-sub">A Strategy Guide for False Beginners</p>\n'
        '<p class="title-author">Pedro Corgnati</p>\n'
    )


def copyright_page():
    return (
        '<h1 id="copyright" class="chapter-title" data-bookmark="Copyright">Copyright</h1>\n'
        '<p>© 2026 Pedro Corgnati. All rights reserved.</p>\n'
        '<p>Edition 1.0, October 2026.</p>\n'
        '<p>This book is educational material for adults who want to understand '
        'and use Brazilian Portuguese. It does not prepare you for an exam.</p>\n'
        '<p>Cover illustration: a generated café scene. The only word painted '
        'into it is PADARIA. Diagrams: created by the author and set in type.</p>\n'
        '<p>Fonts: EB Garamond, SIL Open Font License. Fig UI is Liberation Sans, '
        'SIL Open Font License. Phonetic symbols are set in Charis, '
        'SIL Open Font License. DejaVu Sans (audio symbol), Bitstream Vera fonts, '
        'DejaVu license.</p>\n'
        '<p>Celpe-Bras is a name belonging to its owner. It is mentioned only '
        'as a proficiency exam in Brazilian Portuguese.</p>\n'
        '<p>Companion audio recorded by native speakers of Brazilian Portuguese, '
        'available at corgly.app.</p>\n'
    )


def page_document(title, css, page_class, content):
    return (
        "<!DOCTYPE html>\n"
        '<html lang="en">\n'
        "<head>\n"
        '<meta charset="utf-8" />\n'
        "<title>%s</title>\n"
        '<meta name="author" content="%s" />\n'
        '<meta name="description" content="%s" />\n'
        '<meta name="keywords" content="%s" />\n'
        '<meta name="dcterms.created" content="%s" />\n'
        '<meta name="dcterms.modified" content="%s" />\n'
        "</head>\n"
        "<body>\n"
        "<style>\n"
        "%s"
        "</style>\n"
        '<div lang="en" class="ebook-page %s">\n'
        "%s\n"
        "</div>\n"
        "</body>\n"
        "</html>\n"
        % (html.escape(title), html.escape(BOOK_AUTHOR),
           html.escape(BOOK_DESCRIPTION), html.escape(BOOK_KEYWORDS),
           BOOK_DATE, BOOK_DATE, css, page_class, content)
    )


def manifest_body():
    page_types = ["cover", "text", "text", "text", "text"] + ["chapter"] * 10
    pages = [{"number": number, "type": page_type}
             for number, page_type in enumerate(page_types, start=1)]
    data = {
        "schema_version": "1.0.0",
        "book_id": BOOK_ID,
        "title": BOOK_TITLE,
        "language": "en",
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
    appendix_path = manuscript / "appendix.md"
    credits_path = manuscript / "00-how-to-use-this-book.md"
    if not credits_path.is_file():
        credits_path = manuscript / "credits.md"
    plan_path = manuscript / "images-plan.md"
    css_path = root / "layout" / "ebook.css"
    for path in (appendix_path, credits_path, plan_path, css_path):
        if not path.is_file():
            fail("missing input file: %s" % rel(root, path))

    css = read_text(root, css_path)
    if not css.endswith("\n"):
        css += "\n"
    plan = parse_images_plan(read_text(root, plan_path))
    check_image_map(plan)
    check_illustrations(root, plan)

    credits_md = read_text(root, credits_path)
    appendix_md = read_text(root, appendix_path)
    md_texts = [read_text(root, path) for path in chapters]
    md_texts.append(credits_md)
    md_texts.append(appendix_md)
    pt_lexicon = build_pt_lexicon(md_texts)
    howto_html = wrap_sections(convert(credits_md))
    howto_html = howto_html.replace(
        "<h1>",
        '<h1 id="howto" class="chapter-title" data-bookmark="How to use this book">',
        1)
    howto_html = wrap_pt_lang(polish(howto_html), pt_lexicon)

    chapter_meta = []
    chapter_pages = []
    figures_total = 0
    for index, path in enumerate(chapters, start=1):
        number = path.name[:2]
        name = "manuscript/" + path.name
        md_text = read_text(root, path)
        title = heading_text(md_text, name)
        body = present_title(convert(md_text), "ch" + number, title, name)
        figures = [figure_html(image_id, plan) for image_id in CHAPTER_IMAGES[number]]
        body = wrap_pt_lang(polish(wrap_sections(insert_figures(body, figures))),
                            pt_lexicon)
        figures_total += len(figures)
        chapter_meta.append((number, title))
        chapter_pages.append(("%02d-ch%s.html" % (index + 4, number),
                              title, "ebook-chapter", body))

    appendix_title = heading_text(appendix_md, "manuscript/appendix.md")
    appendix_html = present_title(convert(appendix_md), "appendix",
                                  appendix_title, "manuscript/appendix.md")
    appendix_figures = [figure_html(image_id, plan) for image_id in APPENDIX_IMAGES]
    appendix_html = wrap_pt_lang(
        polish(wrap_sections(insert_figures(appendix_html, appendix_figures))),
        pt_lexicon)
    figures_total += len(appendix_figures)

    pages = [
        ("00-cover.html", BOOK_TITLE, "ebook-cover", cover_body(plan)),
        ("01-title.html", BOOK_TITLE, "ebook-front", title_page()),
        ("02-copyright.html", "Copyright", "ebook-front", copyright_page()),
        ("03-contents.html", "Contents", "ebook-contents",
         contents_body(chapter_meta, appendix_title)),
        ("04-howto.html", heading_text(credits_md, rel(root, credits_path)),
         "ebook-credits", howto_html),
    ] + chapter_pages + [
        ("14-appendix.html", appendix_title, "ebook-chapter", appendix_html),
    ]

    pages_dir = root / "layout" / "pages"
    try:
        pages_dir.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail("cannot create %s: %s" % (rel(root, pages_dir), exc))
    for old in sorted(pages_dir.glob("*.html")):
        try:
            old.unlink()
        except OSError as exc:
            fail("cannot remove old page %s: %s" % (rel(root, old), exc))

    for filename, title, page_class, body in pages:
        write_text(root, pages_dir / filename,
                   page_document(title, css, page_class, body))
    write_text(root, root / "layout" / "manifest.json", manifest_body())

    print("compose_pages.py: wrote %d pages (%d figures) to layout/pages/ and layout/manifest.json"
          % (len(pages), figures_total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
