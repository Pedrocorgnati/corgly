#!/usr/bin/env python3
"""Controlli ripetibili del libro italiano; non sostituiscono revisione umana o PDF QA."""

import html
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MANUSCRIPT = ROOT / "manuscript"
PAGES = ROOT / "layout" / "pages"
TAG_RE = re.compile(r"\[F(\d+)\]")
DEF_RE = re.compile(r"\*\*F(\d+)\.\*\*")
TABLE_RE = re.compile(r"<table\b[^>]*>.*?</table>", re.S)
TRACK_RE = re.compile(r"▶\s*(\d{2}-\d{2}|[FD]-\d{2})")
READING_CORRECTIONS = {
    5: "ma'tèiga",
    9: "cherìdu",
    10: "ja'tà",
    13: "espesialìsta",
    16: "marmìta",
    17: "oglià",
    24: "macahàu'",
    25: "pêsegu",
    37: "delisiòzu",
    40: "puscià",
}


def plain(fragment):
    return html.unescape(re.sub(r"<[^>]+>", " ", fragment)).strip()


def sale_paths(chapters):
    return list(chapters) + [
        MANUSCRIPT / "orientamento.md",
        MANUSCRIPT / "fondamenti.md",
        MANUSCRIPT / "anexos.md",
        MANUSCRIPT / "creditos.md",
    ]


def check_exercises(path, errors):
    text = path.read_text(encoding="utf-8")
    sections = re.split(r"(?m)^## ", text)
    for index, section in enumerate(sections):
        heading = section.splitlines()[0].strip().lower()
        if not heading.startswith(("esercizi", "diagnosi", "prova finale")):
            continue
        expected = [int(value) for value in re.findall(r"(?m)^(\d+)\.\s", section)]
        if heading.startswith("prova finale"):
            wanted = "chiave della prova"
        elif heading.startswith("diagnosi"):
            wanted = "chiave della diagnosi"
        else:
            wanted = "chiave"
        key = next((item for item in sections[index + 1:]
                    if item.splitlines()[0].strip().lower() == wanted), None)
        if key is None:
            errors.append("%s: chiave mancante per %s" % (path.name, heading))
            continue
        answers = [int(value) for value in re.findall(r"(?m)^(\d+)\.\s", key)]
        if expected != answers:
            errors.append("%s: %s esercizi %s, risposte %s" % (
                path.name, heading, expected, answers))
    if path.name.startswith("16-"):
        for label, count in (("Verifica 1", 5), ("Verifica 2", 6)):
            match = re.search(r"(?ms)^### %s[^\n]*\n(.*?)(?=^###? |\Z)" % label, text)
            values = re.findall(r"(?m)^(\d+)\.\s", match.group(1)) if match else []
            if len(values) != count:
                errors.append("cap. 16: %s con %d item, attesi %d" % (label, len(values), count))
        key_match = re.search(r"(?ms)^## Chiave delle verifiche\n(.*?)(?=^## |\Z)", text)
        key = key_match.group(1) if key_match else ""
        for label, count in (("Verifica 1", 5), ("Verifica 2", 6)):
            part = key.split(label, 1)[1] if label in key else ""
            for number in range(1, count + 1):
                if not re.search(r"(?:^|\s)%d\." % number, part):
                    errors.append("cap. 16: %s senza risposta %d" % (label, number))


def check_reading_columns(document, errors):
    for table in TABLE_RE.findall(document):
        header = re.search(r"<tr\b[^>]*>.*?</tr>", table, re.S)
        if not header:
            continue
        headings = [plain(value).lower() for value in re.findall(
            r"<th\b[^>]*>(.*?)</th>", header.group(0), re.S)]
        if "si legge" not in headings:
            continue
        reading_index = headings.index("si legge")
        rows = re.findall(r"<tr\b[^>]*>.*?</tr>", table, re.S)
        for row in rows:
            if "<th" in row:
                continue
            cells = re.findall(r"<td\b[^>]*>(.*?)</td>", row, re.S)
            if reading_index < len(cells) and 'class="tr"' not in cells[reading_index]:
                errors.append("colonna Si legge con cella senza span.tr: %s" % plain(cells[reading_index]))


def check_transcriptions(document, errors):
    check_reading_columns(document, errors)
    if re.search(r'<span class="tr"[^>]*>\s*<p\b', document):
        errors.append("span.tr non valido attorno a un paragrafo")
    spans = re.findall(r'<span class="tr" lang="it-x-trascr">(.*?)</span>', document, re.S)
    if len(spans) < 90:
        errors.append("poche trascrizioni marcate: %d" % len(spans))
    allowed_sc = {"càiscia", "eschìna", "fèscia", "puscià", "scegà", "sciovê", "sciàvi"}
    for span in spans:
        value = plain(span)
        tokens = re.findall(r"[^\s,;:!?().«»\"“”]+", value)
        for token in tokens:
            if len(re.findall(r"[àèìòù]", token)) > 1:
                errors.append("trascrizione con due accenti: %s" % token)
            if "ss" in token:
                errors.append("trascrizione con ss: %s" % token)
            if "rr" in token:
                errors.append("trascrizione con rr: %s" % token)
            if re.search(r"[aeiouàèìòù]n'", token):
                errors.append("nasale scritto con n': %s" % token)
            if re.search(r"qu[eèéiì]", token):
                errors.append("qu senza ch nella lettura: %s" % token)
            if re.search(r"sc[aou]", token):
                errors.append("sca/sco/scu nella lettura: %s" % token)
            if "sc" in token and token not in allowed_sc:
                errors.append("sci/sce non riconosciuto come /ʃ/: %s" % token)


def check_audio(chapters, anexos, copione, errors):
    def ids(text):
        return set(TRACK_RE.findall(text))

    teaching = "\n".join(path.read_text(encoding="utf-8") for path in chapters + [
        MANUSCRIPT / "orientamento.md", MANUSCRIPT / "fondamenti.md"])
    teaching += "\n" + anexos.split("## H. Audio complementare", 1)[0]
    script_ids = set(re.findall(r"(?m)^\| (\d{2}-\d{2}|[FD]-\d{2}) \|", copione))
    teaching_ids = ids(teaching)
    appendix_ids = ids(anexos.split("## H. Audio complementare", 1)[-1])
    for label, values in (("copione", script_ids), ("insegnamento", teaching_ids), ("Allegato H", appendix_ids)):
        if len(values) != 36:
            errors.append("audio %s: %d ID, attesi 36" % (label, len(values)))
    if script_ids != teaching_ids or script_ids != appendix_ids:
        errors.append("ID audio non allineati: copione/insegnamento/H = %s/%s/%s" % (
            sorted(script_ids), sorted(teaching_ids), sorted(appendix_ids)))
    if len(re.findall(r"Traccia ▶ 11-01", teaching)) < 2:
        errors.append("traccia 11-01 senza secondo marcatore")


def check_images(pages, errors):
    for page in pages:
        document = page.read_text(encoding="utf-8")
        for match in re.finditer(r'<img\s+src="([^"]+)"\s+alt="([^"]*)"\s*/?>', document):
            src, alt = match.groups()
            target = (page.parent / src).resolve()
            if not target.is_file():
                errors.append("%s: immagine assente %s" % (page.name, src))
                continue
            if not plain(alt):
                errors.append("%s: alt vuoto per %s" % (page.name, src))
        for src in re.findall(r'<image\b[^>]*\bhref="([^"]+)"', document):
            if not (page.parent / src).resolve().is_file():
                errors.append("%s: riferimento SVG assente %s" % (page.name, src))


def main():
    errors = []
    chapters = sorted(MANUSCRIPT.glob("[0-9][0-9]-*.md"))
    if len(chapters) != 16:
        errors.append("capitoli: attesi 16, trovati %d" % len(chapters))
    paths = sale_paths(chapters)
    anexos = (MANUSCRIPT / "anexos.md").read_text(encoding="utf-8")
    defined = set(DEF_RE.findall(anexos))
    cited = set()
    for path in paths:
        if path.is_file():
            cited.update(TAG_RE.findall(path.read_text(encoding="utf-8")))
        else:
            errors.append("fonte mancante: %s" % path.name)
    missing = sorted(cited - defined, key=int)
    if missing:
        errors.append("marche senza riga negli allegati: " + ", ".join("F" + n for n in missing))
    for path in chapters + [MANUSCRIPT / "orientamento.md", MANUSCRIPT / "fondamenti.md"]:
        if path.is_file():
            check_exercises(path, errors)

    sale_text = "\n".join(path.read_text(encoding="utf-8") for path in paths if path.is_file())
    active_layout = (ROOT / "layout" / "compose_pages.py").read_text(encoding="utf-8") + "\n" + (
        ROOT / "layout" / "html_figures.py").read_text(encoding="utf-8")
    catalog_copy = (ROOT / "copy.ts").read_text(encoding="utf-8")
    lint_text = plain(sale_text + "\n" + active_layout + "\n" + catalog_copy)
    for forbidden in (
        "Colega", "Il punto verde", "Cambia solo il naso", "Il ne non ha pronome",
        "Non sono da coniugare", "Prima di uscire", "gèha", "fìglio", "sògno",
        "nè'", "esquìna", "aquì", "Ripresa",
    ):
        if forbidden in lint_text:
            errors.append("testo vietato/residuo: %s" % forbidden)
    for required in ("fìgliu", "ghèha", "gìa", "vièh", "Prima che usciamo", "delicioso", "fácil"):
        if required not in lint_text:
            errors.append("regressione: manca %s" % required)
    for number, reading in READING_CORRECTIONS.items():
        row = next((line for line in anexos.splitlines()
                    if re.match(r"^\|\s*%d\s*\|" % number, line)), "")
        if reading not in row:
            errors.append("Allegato B %d: manca %s" % (number, reading))
    if "## Precisazioni" not in (MANUSCRIPT / "07-falsi-amici-per-scene-di-vita.md").read_text(encoding="utf-8"):
        errors.append("F-11: sottotitolo Precisazioni mancante")

    pages = sorted(PAGES.glob("*.html"))
    if not pages:
        errors.append("nessuna pagina composta: eseguire compose_pages.py")
    documents = [page.read_text(encoding="utf-8") for page in pages]
    document = "\n".join(documents)
    check_transcriptions(document, errors)
    for href, label in re.findall(r'<a\s+href="([^"]+)">(.*?)</a>', document, re.S):
        if "corgly.app" in href and "https://" in plain(label):
            errors.append("URL corgly.app visibile nel corpo: %s" % plain(label))
    for page, source in zip(pages, documents):
        if '<section class="chapter">' in source and not re.search(
                r'<section class="chapter">\s*<figure class="opener"', source):
            errors.append("%s: apertura non è primo figlio di .chapter" % page.name)
    if document.count('<section class="chapter">') != 19:
        errors.append("sezioni .chapter: attese 19")
    if document.count('data-bookmark=') != 19:
        errors.append("bookmark espliciti: attesi 19")
    for name in ("svg-01", "svg-02", "svg-03", "svg-04", "svg-05", "svg-06", "svg-07", "svg-08"):
        if document.count('data-diagram="%s"' % name) != 1:
            errors.append("diagramma %s assente o duplicato" % name)
    for svg in re.findall(r"<svg\b[^>]*>.*?</svg>", document, re.S):
        if "<title>" not in svg or "aria-label=" not in svg:
            errors.append("SVG senza title/aria-label")
    if "diagram-slot" in document:
        errors.append("slot di diagramma non sostituito")
    check_images(pages, errors)
    copione_path = MANUSCRIPT / "COPIONE_AUDIO.md"
    if copione_path.is_file():
        check_audio(chapters, anexos, copione_path.read_text(encoding="utf-8"), errors)

    if errors:
        print("check_book.py: %d errori" % len(errors))
        for item in dict.fromkeys(errors):
            print(" -", item)
        return 1
    print("check_book.py: T1/T2/T3/T9, struttura, audio e riferimenti immagini ok")
    print("marche citate: %d; pagine HTML: %d; trascrizioni: %d" % (
        len(cited), len(pages), document.count('class="tr" lang="it-x-trascr"')))
    return 0


if __name__ == "__main__":
    sys.exit(main())
