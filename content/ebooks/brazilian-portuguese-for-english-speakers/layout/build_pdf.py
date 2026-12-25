#!/usr/bin/env python3
"""Build the PDF of the English ebook with correct metadata, language and tags.

The shared SystemForge generator (ai-forge/tools/legacy-books-pdf-generator)
wraps the concatenated pages in a hardcoded head — `<html lang="pt-BR">` plus
`<title>Livro restaurado</title>` — and offers no hook for metadata. Following
the precedent of the Italian sibling book (its layout/build_pdf.py and
PENDENZE.md), the shared generator is NOT modified. This wrapper reuses its
concatenation and asset-repair (build_document), then replaces only the outer
head with the head composed by compose_pages.py — real <title>, lang, author,
description, keywords and dcterms dates — and renders with PDF tags and the
pdf/ua-1 variant when the installed WeasyPrint supports it. A finisher pins
/Lang to en-US in the catalog.

WeasyPrint 69 does not write element-level /Lang into the structure tree, so
the tagged PDF cannot pass T-LANG on its own. After rendering, a pikepdf
pass walks the structure-tree leaves, reads each marked-content span's text
from its page content stream and pins /Lang (pt-BR) — or (und-fonipa) for
the IPA spans — on the Portuguese ones (spec §7.1). When pikepdf is not
installed the pass is skipped with a warning.

Usage:  python3 layout/build_pdf.py [output.pdf]
"""

import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "layout" / "pages"
GENERATOR = Path(
    "/home/pedro/Repositórios/systemForge/ai-forge/tools/legacy-books-pdf-generator"
)
sys.path.insert(0, str(GENERATOR))

from generate import BOOK_CSS, build_document, load_weasyprint  # noqa: E402

LANG = "en-US"

PT_MARK = re.compile(r"[\u00c0-\u00ff\u1ea0-\u1eff]")
FONIPA_MARK = re.compile(r"[ˈˌɐɑəɛɔɨʉɯɤʌɾʒʃɲʎβɣðθɦɹɻẽĩõũɐ̃]")
MCID_RE = re.compile(rb"/Span\s*<<\s*/MCID\s+(\d+)[^>]*>>\s*BDC")
BDC_EMC_RE = re.compile(rb"(/Span\s*<<[^>]*>>\s*BDC|EMC)")
TF_RE = re.compile(rb"/(\S+)\s+[\d.]+\s+Tf")
TJ_RE = re.compile(rb"\[(.*?)\]\s*TJ|Tj", re.DOTALL)
HEX_RE = re.compile(rb"<([0-9A-Fa-f]+)>")
LIT_RE = re.compile(rb"\(((?:[^()\\]|\\.)*)\)")
BFCHAR_RE = re.compile(
    rb"beginbfchar\s*(.*?)\s*endbfchar", re.DOTALL)
BFRANGE_RE = re.compile(
    rb"beginbfrange\s*(.*?)\s*endbfrange", re.DOTALL)
BFCHAR_PAIR_RE = re.compile(rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>")
BFRANGE_TRIPLE_RE = re.compile(
    rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>")
BFRANGE_ARRAY_RE = re.compile(
    rb"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*\[(.*?)\]", re.DOTALL)


def cover_head(pages):
    """Return the <head> inner block of the cover page (title + meta tags)."""
    source = pages[0].read_text(encoding="utf-8")
    match = re.search(r"<head>(.*?)</head>", source, re.DOTALL | re.IGNORECASE)
    if not match:
        sys.exit("build_pdf.py: cover page has no <head>; run compose_pages.py")
    return match.group(1).strip()


def _parse_tounicode(stream_bytes):
    """Parse a /ToUnicode CMap into {hexcode: unicode char}."""
    cmap = {}
    for body in BFCHAR_RE.findall(stream_bytes):
        for src, dst in BFCHAR_PAIR_RE.findall(body):
            try:
                cmap[src.decode("ascii").lower()] = bytes.fromhex(
                    dst.decode("ascii")).decode("utf-16-be")
            except Exception:
                continue
    for body in BFRANGE_RE.findall(stream_bytes):
        for start, end, dst in BFRANGE_TRIPLE_RE.findall(body):
            try:
                a, b = int(start, 16), int(end, 16)
                base = int(dst, 16)
                width = len(start)
                for i, code in enumerate(range(a, b + 1)):
                    cmap[("%0" + str(width) + "x") % code] = chr(base + i)
            except Exception:
                continue
        for start, end, array in BFRANGE_ARRAY_RE.findall(body):
            try:
                a = int(start, 16)
                width = len(start)
                for i, tgt in enumerate(
                        re.findall(rb"<([0-9A-Fa-f]+)>", array)):
                    cmap[("%0" + str(width) + "x") % (a + i)] = \
                        bytes.fromhex(tgt.decode("ascii")).decode("utf-16-be")
            except Exception:
                continue
    return cmap


def _decode_hex(hexstr, cmap):
    """Decode a CID hex string through the font's ToUnicode map."""
    text = []
    step = 4 if len(hexstr) % 4 == 0 else 2
    for i in range(0, len(hexstr), step):
        code = hexstr[i:i + step].decode("ascii").lower()
        char = cmap.get(code)
        if char is None and step == 4:
            char = cmap.get(code[2:]) or cmap.get(code[:2])
        text.append(char if char is not None else "")
    return "".join(text)


def _page_fonts(page, cache):
    """Return {font resource name: tounicode cmap} for a page."""
    fonts = {}
    try:
        resources = page.get("/Resources", {})
        font_dict = resources.get("/Font", {})
        for name, ref in font_dict.items():
            key = getattr(ref, "objgen", None)
            if key in cache:
                fonts[str(name)] = cache[key]
                continue
            cmap = {}
            try:
                tu = ref.get("/ToUnicode")
                if tu is not None:
                    cmap = _parse_tounicode(bytes(tu.read_bytes()))
            except Exception:
                pass
            cache[key] = cmap
            fonts[str(name)] = cmap
    except Exception:
        pass
    return fonts


def _page_mcid_texts(page):
    """Map MCID -> decoded text for one page's content stream."""
    texts = {}
    contents = page.get("/Contents")
    if contents is None:
        return texts
    if not isinstance(contents, list):
        contents = [contents]
    raw = b""
    for ref in contents:
        try:
            raw += bytes(ref.read_bytes()) + b"\n"
        except Exception:
            continue
    font_cache = getattr(_page_mcid_texts, "_font_cache", None)
    if font_cache is None:
        font_cache = {}
        _page_mcid_texts._font_cache = font_cache
    fonts = _page_fonts(page, font_cache)
    current_font = None
    current_mcid = None
    for block in BDC_EMC_RE.split(raw):
        m = MCID_RE.match(block)
        if m:
            current_mcid = int(m.group(1))
            continue
        if block == b"EMC":
            current_mcid = None
            continue
        if current_mcid is None:
            continue
        # Walk the text-showing operators in order, tracking font switches.
        events = []
        for m in TF_RE.finditer(block):
            events.append((m.start(), "font", m.group(1).decode("latin-1")))
        for m in TJ_RE.finditer(block):
            events.append((m.start(), "text", m.group(1)))
        events.sort()
        for _pos, kind, payload in events:
            if kind == "font":
                current_font = payload
                continue
            cmap = fonts.get("/" + (current_font or ""), {})
            chunk = ""
            for hx in HEX_RE.findall(payload or b""):
                chunk += _decode_hex(hx, cmap)
            if not chunk:
                for lit in LIT_RE.findall(payload or b""):
                    try:
                        chunk += lit.decode("latin-1")
                    except Exception:
                        pass
            if chunk:
                texts.setdefault(current_mcid, "")
                texts[current_mcid] += chunk
    return texts


def mark_span_languages(pdf_path):
    """Pin /Lang on structure-tree Span leaves whose text is Portuguese."""
    import pikepdf
    pdf = pikepdf.open(str(pdf_path), allow_overwriting_input=True)
    pages = list(pdf.pages)
    mcid_cache = {}
    tagged = 0

    def texts_for(page_ref):
        key = getattr(page_ref, "objgen", None)
        if key in mcid_cache:
            return mcid_cache[key]
        found = None
        for i, page in enumerate(pages):
            try:
                if page.objgen == key:
                    found = i
                    break
            except Exception:
                continue
        texts = _page_mcid_texts(pages[found]) if found is not None else {}
        mcid_cache[key] = texts
        return texts

    def walk(obj):
        nonlocal tagged
        try:
            if isinstance(obj, pikepdf.Dictionary):
                if obj.get("/S") == "/Span" and "/Lang" not in obj:
                    mcids = []
                    k = obj.get("/K")
                    if isinstance(k, int):
                        mcids.append(k)
                    elif isinstance(k, pikepdf.Array):
                        mcids.extend(
                            item for item in k if isinstance(item, int))
                    if mcids and "/Pg" in obj:
                        texts = texts_for(obj["/Pg"])
                        text = "".join(texts.get(m, "") for m in mcids)
                        if text:
                            if text.lstrip().startswith("[") \
                                    and FONIPA_MARK.search(text):
                                obj["/Lang"] = pikepdf.String("und-fonipa")
                                tagged += 1
                            elif PT_MARK.search(text):
                                obj["/Lang"] = pikepdf.String("pt-BR")
                                tagged += 1
                for key in obj.keys():
                    if key not in ("/P", "/Pg", "/Ref"):
                        try:
                            walk(obj[key])
                        except Exception:
                            continue
            elif isinstance(obj, pikepdf.Array):
                for item in obj:
                    try:
                        walk(item)
                    except Exception:
                        continue
        except Exception:
            return

    walk(pdf.Root["/StructTreeRoot"])
    pdf.save(str(pdf_path))
    pdf.close()
    # Verify what actually landed in the tree.
    check = pikepdf.open(str(pdf_path))
    verify = 0
    def recount(obj):
        nonlocal verify
        try:
            if isinstance(obj, pikepdf.Dictionary):
                if obj.get("/S") == "/Span" and "/Lang" in obj:
                    verify += 1
                for key in obj.keys():
                    if key not in ("/P", "/Pg", "/Ref"):
                        try:
                            recount(obj[key])
                        except Exception:
                            continue
            elif isinstance(obj, pikepdf.Array):
                for item in obj:
                    try:
                        recount(item)
                    except Exception:
                        continue
        except Exception:
            return
    recount(check.Root["/StructTreeRoot"])
    check.close()
    return verify


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "layout" / "book.pdf"
    pages = sorted(PAGES.glob("*.html"))
    if not pages:
        sys.exit("build_pdf.py: no pages in layout/pages; run compose_pages.py first")

    document = build_document([str(path) for path in pages])
    head = cover_head(pages)
    swapped = re.sub(
        r'<html lang="pt-BR">\s*<head>.*?</head>',
        '<html lang="%s">\n<head>\n%s\n</head>' % (LANG, head),
        document, count=1, flags=re.DOTALL)
    if swapped == document:
        sys.exit("build_pdf.py: could not swap the generator's hardcoded head")
    document = swapped

    HTML, CSS = load_weasyprint()
    html = HTML(string=document, base_url=str(pages[0]))
    stylesheets = [CSS(filename=BOOK_CSS)]

    def set_lang(_doc, pdf):
        # /Lang herda o lang do <html>; o finisher fixa en-US explicitamente.
        import pydyf
        pdf.catalog["Lang"] = pydyf.String(LANG)

    try:
        html.write_pdf(
            str(output), stylesheets=stylesheets,
            pdf_tags=True, pdf_variant="pdf/ua-1", finisher=set_lang)
        print("build_pdf.py: pdf_variant pdf/ua-1 (tagged), /Lang %s" % LANG)
    except Exception as exc:  # noqa: BLE001 - fallback pedido pelo projeto
        print("build_pdf.py: pdf/ua-1 failed (%s); falling back to tags only" % exc)
        html.write_pdf(str(output), stylesheets=stylesheets,
                       pdf_tags=True, finisher=set_lang)
        print("build_pdf.py: pdf_tags yes (untagged variant), /Lang %s" % LANG)

    try:
        tagged = mark_span_languages(output)
        print("build_pdf.py: pinned /Lang on %d tagged Span leaves" % tagged)
    except ImportError:
        print("build_pdf.py: WARNING pikepdf not installed; "
              "Span /Lang pass skipped (T-LANG will fail)")
    print("build_pdf.py: wrote %s" % output)


if __name__ == "__main__":
    main()
