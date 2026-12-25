#!/usr/bin/env python3
"""Build and check the active raster manifest, contact boards, and pHash report."""

import argparse
import csv
import hashlib
import html
import json
import math
from html.parser import HTMLParser
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "assets" / "manifest.json"
LOG = ROOT / "layout" / "imagens-log.csv"
GENERATION_LOG = ROOT / "assets" / "generation_log.txt"
DATE = "2026-10-23"
APPROVED = {"IMG-00", "IMG-01", "IMG-02", "IMG-04", "IMG-05", "IMG-06", "IMG-07", "IMG-08", "IMG-09", "IMG-10", "IMG-11", "IMG-12", "IMG-13", "IMG-14", "IMG-15", "IMG-16", "IMG-17", "IMG-18", "IMG-19", "IMG-20", "IMG-21", "IMG-22", "IMG-23", "IMG-24", "IMG-27", "IMG-28", "IMG-29", "IMG-30", "IMG-32", "IMG-38"}


def plan(dest, style, brief, cast=(), kind="opener"):
    return {"dest": dest, "style": style, "brief": brief, "cast": list(cast), "kind": kind,
            "refs": ["assets/cast/ref-%s.png" % name.lower() for name in cast]}


PLAN = {
    "IMG-00": plan("illustrations/cover.png", "scene", "Ana and Luca talking at a small round café table on a São Paulo sidewalk terrace, two small cups of coffee and an open notebook on the table; behind them a flowering yellow ipê tree, low apartment buildings with balconies and a black-and-white wave-pattern Portuguese stone pavement; golden late-afternoon light. Portrait 1600x2560. Keep the top 30% calm, a plain dark forest-green sky area for the title, and the bottom 10% calm for the author name.", ("ANA", "LUCA"), "cover"),
    "IMG-01": plan("illustrations/openers/op-05.jpg", "scene", "Wide 2:1 at 2048x1024. A busy Brazilian padaria (bakery-café) counter at morning rush, people chatting quickly, rhythmic rows of cups, stools and pastries; Luca with a small coffee, listening attentively, a little overwhelmed.", ("LUCA",)),
    "IMG-02": plan("illustrations/openers/op-06.jpg", "scene", "Wide 2:1 at 2048x1024. Split composition with a soft vertical divide: left, Rio de Janeiro seaside promenade with black-and-white wave-pattern stone pavement, palm trees and green hills with no statue; right, a São Paulo street with tall apartment buildings and pink ipê trees. A small vintage car drives across the divide."),
    "IMG-04": plan("illustrations/openers/op-09.jpg", "scene", "Wide 2:1 at 2048x1024. Left two-thirds: Ana teaching in a classroom in front of a blank blackboard, confident. Right third, separated by a soft vertical edge: the same Ana tired on a sofa at night under a warm lamp.", ("ANA",)),
    "IMG-05": plan("illustrations/openers/op-10.jpg", "scene", "Wide 2:1 at 2048x1024. Left: an old printed photograph lying on a table showing a little girl in a small inland Brazilian town square with a white colonial church. Right: present day, Ana dancing joyfully in a living room while Luca studies at the table.", ("ANA", "LUCA")),
    "IMG-06": plan("illustrations/openers/op-11.jpg", "scene", "Wide 2:1 at 2048x1024. Luca standing at a large window holding his phone, looking at heavy rain over São Paulo rooftops; a closed umbrella leans by the door; thoughtful mood.", ("LUCA",)),
    "IMG-07": plan("illustrations/openers/op-12.jpg", "scene", "Wide 2:1 at 2048x1024. A wide view of a Brazilian street market (feira livre) under colourful awnings: stalls of mangoes, papayas, bananas and apples; Luca in the middle distance paying a vendor for three apples, a paper bag with bread under his arm.", ("LUCA",)),
    "IMG-08": plan("illustrations/openers/op-13.jpg", "scene", "Wide 2:1 at 2048x1024. Sunday lunch on a family veranda with plants: Ana hugs Dona Lúcia; Luca shakes hands respectfully with Sr. Antônio; a set table in the background.", ("ANA", "LUCA", "LUCIA", "ANTONIO")),
    "IMG-09": plan("illustrations/openers/op-14.jpg", "scene", "Wide 2:1 at 2048x1024. Three friends laughing at an outdoor table of a corner boteco (small bar) on a São Paulo street at late afternoon, casual gestures, glasses of guaraná and coffee.", ("ANA", "BRUNO", "LUCA")),
    "IMG-10": plan("illustrations/openers/op-15.jpg", "scene", "Wide 2:1 at 2048x1024. Inside a Brazilian bar counter seen from the side: Luca seated on a stool raises one hand politely; Rafael, behind the counter, prepares a small cafezinho at an espresso machine.", ("RAFAEL", "LUCA")),
    "IMG-11": plan("illustrations/openers/op-16.jpg", "scene", "Wide 2:1 at 2048x1024. Top-down view of a tidy wooden desk: a small box of blank flashcards, a kitchen timer, an open notebook with blank pages, a phone with wired earbuds, a pencil, a cup of coffee."),
    "IMG-12": plan("illustrations/openers/op-ALL.jpg", "scene", "Wide 2:1 at 2048x1024. Flat lay on a cream desk: two closed books, a small stack of blank flashcards, reading glasses, a pencil and a coffee cup, generous empty space on the right."),
    "IMG-13": plan("illustrations/scenes/sc-03a.jpg", "scene", "3:2 at 1536x1024. Ana waving in front of her São Paulo apartment building in the morning, a work bag on her shoulder; her office building is visible two blocks away.", ("ANA",), "scene"),
    "IMG-14": plan("illustrations/scenes/sc-03b.jpg", "scene", "3:2 at 1536x1024. Ana and her mother (late 50s, similar features, grey-streaked hair, cardigan) at a kitchen table; the mother, a teacher, corrects school notebooks with blank pages; a family photo on the wall.", ("ANA",), "scene"),
    "IMG-15": plan("illustrations/scenes/sc-07a.jpg", "object", "3:2 at 1536x1024. Two objects side by side: slices of cooked ham neatly placed ON a white plate, and next to it a ribbed Brazilian \"copo americano\" drinking glass with clearly visible fingerprints and a dried coffee stain (dirty).", (), "object_scene"),
    "IMG-16": plan("illustrations/scenes/sc-07b.jpg", "object", "3:2 at 1536x1024. An open wooden drawer seen from above at three-quarter angle with a pair of neatly folded beige trousers inside, the waistband and two legs clearly recognisable.", (), "object_scene"),
    "IMG-17": plan("illustrations/scenes/sc-10.jpg", "scene", "3:2 at 1536x1024. Living room: Ana dancing to music on the left, Luca studying the open book at a table on the right, warm afternoon light.", ("ANA", "LUCA"), "scene"),
    "IMG-18": plan("illustrations/scenes/sc-12.jpg", "scene", "3:2 at 1536x1024. Luca and Ana walking away from the market chatting; Luca carries a paper bag with a baguette and a wedge of cheese; fruit stalls blurred in the background.", ("ANA", "LUCA"), "scene"),
    "IMG-19": plan("illustrations/scenes/sc-13.jpg", "scene", "3:2 at 1536x1024. On a sunny São Paulo sidewalk Luca politely asks Sr. Antônio for directions; Sr. Antônio points to the corner where a pharmacy is marked only by a green cross sign with no text. No window frame, no curtains.", ("LUCA", "ANTONIO"), "scene"),
    "IMG-20": plan("illustrations/scenes/sc-14.jpg", "scene", "3:2 at 1536x1024. Ana and Bruno meet on the street and look toward a small corner café where Luca waits at an outdoor table and waves.", ("ANA", "BRUNO", "LUCA"), "scene"),
    "IMG-21": plan("illustrations/scenes/sc-15a.jpg", "scene", "3:2 at 1536x1024. At a bar table Luca raises his hand toward Rafael, who approaches carrying a bottle of mineral water and a glass on a tray.", ("RAFAEL", "LUCA"), "scene"),
    "IMG-22": plan("illustrations/scenes/sc-15b.jpg", "scene", "3:2 at 1536x1024. Open-plan office: Luca stands by Ana's desk and asks for help, pointing at a stack of report pages with only abstract bars and lines, no readable text; a desk calendar with blank squares.", ("LUCA", "ANA"), "scene"),
    "IMG-23": plan("illustrations/vocab/guardar.png", "object", "1024x1024. a lidded storage box with neatly folded clothes inside, lid half open", (), "object"),
    "IMG-24": plan("illustrations/vocab/olhar.png", "object", "1024x1024. a pair of binoculars", (), "object"),
    "IMG-27": plan("illustrations/vocab/pesca.png", "object", "1024x1024. a fishing rod with a reel and a coiled line", (), "object"),
    "IMG-28": plan("illustrations/vocab/pessego.png", "object", "1024x1024. a single ripe peach with a small leaf", (), "object"),
    "IMG-29": plan("illustrations/vocab/lenco.png", "object", "1024x1024. a neatly folded white cotton handkerchief with a thin blue border", (), "object"),
    "IMG-30": plan("illustrations/vocab/lencol.png", "object", "1024x1024. a small single bed made with a smooth white bed sheet folded back at the top", (), "object"),
    "IMG-32": plan("illustrations/vocab/palestra.png", "object", "1024x1024. a wooden lectern with a microphone on a small stage", (), "object"),
    "IMG-38": plan("illustrations/vocab/figa.png", "object", "1024x1024. a small carved dark-wood Brazilian figa amulet pendant on a brown cord: a closed fist with the THUMB TIP CLEARLY PROTRUDING BETWEEN THE INDEX AND MIDDLE FINGERS, wrist ending in a carved band", (), "object"),
}

ORIGINAL_OVERRIDES = {"IMG-19": "_originals/IMG-sc13.png"}
PROMPT_FROM_LOG = {"IMG-19"}

SPECIAL_IDS = {
    "illustrations/openers/op-08.jpg": "IMG-03",
    "illustrations/vocab/la.png": "IMG-25",
    "illustrations/vocab/gramado.png": "IMG-26",
    "illustrations/vocab/estancia.png": "IMG-31",
    "illustrations/vocab/subir.png": "IMG-33",
    "illustrations/vocab/sair.png": "IMG-34",
    "illustrations/vocab/roxo.png": "IMG-35",
    "illustrations/vocab/sede.png": "IMG-36",
    "illustrations/vocab/macio.png": "IMG-37",
    "illustrations/vocab/maquina.png": "IMG-39",
    "illustrations/vocab/ponte.png": "IMG-40",
    "illustrations/scenes/sc-07c.jpg": "SC-07C",
    "illustrations/scenes/sc-09.jpg": "SC-09",
}

ALT_OVERRIDES = {
    "illustrations/openers/op-13.jpg": "Pranzo in famiglia: Ana abbraccia Dona Lúcia e Luca stringe la mano a Sr. Antônio.",
    "illustrations/scenes/sc-14.jpg": "Ana e Bruno guardano verso Luca, che li saluta dal tavolo di un caffè.",
    "illustrations/vocab/guardar.png": "Una donna ripone i vestiti in un baule.",
    "illustrations/vocab/olhar.png": "Una donna guarda un libro aperto.",
    "illustrations/vocab/pesca.png": "Un uomo con la canna da pesca.",
    "illustrations/vocab/pessego.png": "Una bambina che coglie una pesca.",
    "illustrations/vocab/lenco.png": "Un fazzoletto di cotone bianco piegato, con un bordo blu.",
    "illustrations/vocab/lencol.png": "Un lenzuolo azzurro piegato.",
    "illustrations/vocab/palestra.png": "Un uomo in giacca che parla al microfono.",
    "illustrations/vocab/subir.png": "Una breve scala di legno che sale verso destra.",
    "illustrations/vocab/sair.png": "Una porta aperta con una freccia verde di uscita.",
    "illustrations/vocab/sede.png": "Un bicchiere di acqua fredda con gocce all'esterno.",
    "illustrations/vocab/macio.png": "Un cuscino morbido e soffice.",
    "illustrations/vocab/figa.png": "Un amuleto figa di legno, con il pollice tra indice e medio.",
    "illustrations/vocab/ponte.png": "Un piccolo ponte di pietra ad arco.",
}

PAGES = {
    "illustrations/cover.png": 1,
    "illustrations/scenes/sc-03a.jpg": 23, "illustrations/scenes/sc-03b.jpg": 24,
    "illustrations/scenes/sc-07a.jpg": 52, "illustrations/scenes/sc-07b.jpg": 55,
    "illustrations/scenes/sc-07c.jpg": 61, "illustrations/scenes/sc-09.jpg": 72,
    "illustrations/scenes/sc-10.jpg": 79, "illustrations/scenes/sc-12.jpg": 92,
    "illustrations/scenes/sc-13.jpg": 98, "illustrations/scenes/sc-14.jpg": 105,
    "illustrations/scenes/sc-15a.jpg": 111, "illustrations/scenes/sc-15b.jpg": 112,
}
for key, page in {"00": 4, "01": 8, "02": 12, "03": 18, "F": 27, "04": 33, "05": 38, "06": 43, "07": 48, "08": 63, "09": 68, "10": 74, "11": 82, "12": 88, "13": 94, "14": 100, "15": 107, "16": 115, "ALL": 125}.items():
    PAGES["illustrations/openers/op-%s.jpg" % key] = page
for name in ["guardar", "olhar", "maquina", "ponte"]:
    PAGES["illustrations/vocab/%s.png" % name] = 15
PAGES["illustrations/vocab/la.png"] = 36
for name, page in {"gramado": 51, "pesca": 51, "pessego": 51, "lenco": 54, "lencol": 54, "estancia": 55, "palestra": 57, "subir": 59, "sair": 59, "roxo": 59, "sede": 59, "macio": 59, "figa": 59}.items():
    PAGES["illustrations/vocab/%s.png" % name] = page

CAST_APPEARANCES = {
    "ana": ["illustrations/cover.png", "illustrations/openers/op-01.jpg", "illustrations/openers/op-03.jpg", "illustrations/openers/op-07.jpg", "illustrations/openers/op-08.jpg", "illustrations/openers/op-09.jpg", "illustrations/openers/op-10.jpg", "illustrations/openers/op-13.jpg", "illustrations/openers/op-14.jpg", "illustrations/openers/op-F.jpg", "illustrations/scenes/sc-03a.jpg", "illustrations/scenes/sc-03b.jpg", "illustrations/scenes/sc-07c.jpg", "illustrations/scenes/sc-10.jpg", "illustrations/scenes/sc-12.jpg", "illustrations/scenes/sc-14.jpg", "illustrations/scenes/sc-15b.jpg"],
    "luca": ["illustrations/cover.png", "illustrations/openers/op-00.jpg", "illustrations/openers/op-01.jpg", "illustrations/openers/op-02.jpg", "illustrations/openers/op-03.jpg", "illustrations/openers/op-04.jpg", "illustrations/openers/op-05.jpg", "illustrations/openers/op-07.jpg", "illustrations/openers/op-10.jpg", "illustrations/openers/op-11.jpg", "illustrations/openers/op-12.jpg", "illustrations/openers/op-13.jpg", "illustrations/openers/op-14.jpg", "illustrations/openers/op-15.jpg", "illustrations/openers/op-F.jpg", "illustrations/scenes/sc-07c.jpg", "illustrations/scenes/sc-10.jpg", "illustrations/scenes/sc-12.jpg", "illustrations/scenes/sc-13.jpg", "illustrations/scenes/sc-14.jpg", "illustrations/scenes/sc-15a.jpg", "illustrations/scenes/sc-15b.jpg"],
    "bruno": ["illustrations/openers/op-07.jpg", "illustrations/openers/op-08.jpg", "illustrations/openers/op-14.jpg", "illustrations/openers/op-F.jpg", "illustrations/scenes/sc-14.jpg"],
}


class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.items = []

    def handle_starttag(self, tag, attrs):
        if tag != "img":
            return
        values = dict(attrs)
        src = values.get("src", "")
        if "illustrations/" in src:
            self.items.append((src[src.index("illustrations/"):], html.unescape(values.get("alt", ""))))


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


REFERENCE_RENAMES = {
    "illustrations/scenes/sc-07a.png": "illustrations/scenes/sc-07a.jpg",
    "illustrations/scenes/sc-07b.png": "illustrations/scenes/sc-07b.jpg",
}


def active_refs():
    refs = {}
    for path in sorted((ROOT / "layout" / "pages").glob("*.html")):
        parser = Images()
        parser.feed(path.read_text(encoding="utf-8"))
        for src, alt in parser.items:
            src = REFERENCE_RENAMES.get(src, src)
            if src in refs and refs[src] != alt:
                raise RuntimeError("conflicting alt for %s" % src)
            refs[src] = alt
    return refs


def style_vars():
    values = {}
    for line in (ROOT / "assets" / "style" / "style_vars.sh").read_text(encoding="utf-8").splitlines():
        if line.startswith(("STYLE_SCENE=", "STYLE_OBJECT=", "ANA=", "LUCA=", "BRUNO=", "LUCIA=", "RAFAEL=", "ANTONIO=")):
            key, value = line.split("=", 1)
            values[key] = value.strip().removeprefix('"').removesuffix('"')
    return values


def core_prompt(item):
    values = style_vars()
    parts = [values["STYLE_SCENE" if item["style"] == "scene" else "STYLE_OBJECT"]]
    parts += [values[name] for name in item["cast"]]
    parts.append(item["brief"])
    return " ".join(parts)


PROMPT_SUFFIXES = {
    "IMG-27": " Include a clearly visible neat spiral coil of fishing line lying on the ground beside the reel, separate from the line running to the rod tip.",
}


def final_prompt(asset_id):
    item = PLAN[asset_id]
    prompt = "Generate exactly one image, with no variants and no retries: " + core_prompt(item) + PROMPT_SUFFIXES.get(asset_id, "")
    if item["refs"]:
        if len(item["refs"]) == 1:
            prompt += " The attached image is a character-only identity reference; do not reuse its background or composition."
        else:
            prompt += " The attached images are character-only identity references; do not reuse their backgrounds or composition."
    raw = ROOT / "_originals" / (asset_id + ".png")
    prompt += " Save exactly one unmodified raw image as %s and report that path. Do not resize, crop, or process the raw file. Do not modify any other project file, do not run git, and stop after one generated image even if you notice a flaw; I will review it." % raw
    return prompt


def recovered_prompts():
    prompts = {}
    if not LOG.is_file():
        return prompts
    with LOG.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("prompt"):
                prompts[row["dest"]] = row["prompt"]
    return prompts


def asset_identifier(path):
    if path in SPECIAL_IDS:
        return SPECIAL_IDS[path]
    for candidate, item in PLAN.items():
        if item["dest"] == path:
            return candidate
    if path.startswith("illustrations/openers/op-"):
        return "OP-" + Path(path).stem[3:]
    if path.startswith("illustrations/scenes/sc-"):
        return "SC-" + Path(path).stem[3:]
    return "VOCAB-" + Path(path).stem.upper()


def bank_assets():
    from export_bank_objects import ASSETS, BANK
    return ASSETS, BANK


def expected_format(asset_id, path):
    if asset_id in PLAN:
        kind = PLAN[asset_id]["kind"]
        return {
            "cover": (1600, 2560, "PNG"),
            "opener": (2048, 1024, "JPEG"),
            "scene": (1536, 1024, "JPEG"),
            "object_scene": (1536, 1024, "JPEG"),
            "object": (1024, 1024, "PNG"),
        }[kind]
    if path == "illustrations/cover.png":
        return 1600, 2560, "PNG"
    if "/openers/" in path:
        return 1280, 640, "JPEG"
    if path == "illustrations/scenes/sc-07c.jpg":
        return 832, 555, "JPEG"
    if path == "illustrations/scenes/sc-09.jpg":
        return 1536, 1024, "JPEG"
    if "/vocab/" in path:
        return None, None, "PNG"
    return None, None, None


def make_entry(path, source_alt):
    asset_id = asset_identifier(path)
    target = ROOT / path
    with Image.open(target) as image:
        actual_format = image.format
        width, height, mode = image.width, image.height, image.mode
    approved = asset_id not in PLAN or asset_id in APPROVED
    source = "legacy"
    prompt = None
    model = None
    references = []
    original = None
    original_hash = None
    additional = []
    edits = "legacy active artwork retained; exact generation prompt/session was not recorded"
    bank_path = None
    bank_hash = None
    if asset_id in PLAN:
        source = "codex"
        prompt = recovered_prompts().get(path) if asset_id in PROMPT_FROM_LOG else final_prompt(asset_id)
        model = "built-in image_gen (gpt-image-2 default documented)"
        references = PLAN[asset_id]["refs"]
        original = ORIGINAL_OVERRIDES.get(asset_id, "_originals/%s.png" % asset_id)
        edits = "raw generator output preserved; final fitted to target and exported per M.4"
        if asset_id == "IMG-00":
            original = "_originals/cover-cafe-ana-luca.png"
            prompt = "Generate exactly one edited image. Use the attached image as the edit target, not merely as a style reference. Change only the upper background: extend the existing plain dark forest-green, lightly painterly sky so the entire top 32% of the portrait is calm and free of trees, buildings, people, or other objects, suitable for a live-text title. Preserve Ana, Luca, the yellow ipê below that zone, the café table, two cups, notebook, pavement, all anatomy, and the bottom 70% exactly as in the input. No text, letters, numbers, logos, watermark, curtains, or striped awning. Output portrait 1600x2560."
            additional = [
                {"file": "_originals/cover-title-edit-1.png", "role": "rejected edit output 1"},
                {"file": "_originals/cover-title-edit-2.png", "role": "title-zone edit output 2"},
                {"file": "_originals/cover-title-zone-v2.png", "role": "rejected hard-seam composite"},
            ]
            edits = "base prompt M.5 plus targeted title-zone edit; final blends rows 0–767 from the title-zone edit with the first scene over rows 768–839; all raw outputs preserved"
        if asset_id == "IMG-27" and (ROOT / "_originals" / "IMG-27-v1-no-coil.png").is_file():
            additional.append({"file": "_originals/IMG-27-v1-no-coil.png", "role": "rejected: no visible spiral coil of fishing line"})
    elif path in {"illustrations/vocab/la.png", "illustrations/vocab/roxo.png", "illustrations/vocab/estancia.png", "illustrations/scenes/sc-09.jpg"}: 
        source = "codex"
        model = "built-in image_gen (model unrecorded)"
        prompt = recovered_prompts().get(path)
        if path == "illustrations/scenes/sc-09.jpg":
            original = "_originals/recovered/sc-09.png"
            edits = "recovered raw original; retained JPEG q85; visually confirmed without a hilltop statue"
        else:
            original = "_originals/recovered/%s.png" % Path(path).stem
            edits = "recovered generated content retained; robust border-fitted matte, connected-component cleanup, hole fill and edge feather; true 1024x1024 RGBA output"
            if Path(path).stem in {"la", "roxo"}:
                edits += "; broad studio shadow removed with the reviewed clean spatial/color mask; alpha-v1 preserved"
    elif path == "illustrations/vocab/gramado.png":
        original = "_originals/pre-m-final/illustrations/vocab/gramado.png"
        edits = "legacy artwork of unrecorded origin; no model or prompt inferred; robust border-fitted matte, connected-component cleanup, hole fill and edge feather; broad studio shadow removed with the reviewed clean color mask; alpha-v1 preserved; true 1024x1024 RGBA output"
    elif path.startswith("illustrations/vocab/"): 
        assets, bank = bank_assets()
        name = Path(path).stem
        if name in assets:
            source = "bank"
            bank_name = assets[name][0]
            bank_path = "public/" + bank_name
            bank_hash = sha256(bank / bank_name)
            archived = ROOT / "_originals" / "pre-m-final" / path
            if archived.is_file():
                original = str(archived.relative_to(ROOT))
            edits = "bank source hashed in INVENTARIO_BANCO; transparent RGBA card retained or re-exported at 720x720; no bank file modified"
            if name == "burro":
                edits += "; legacy donkey retained because the current bank version adds a shirt"
    if "/openers/" in path and asset_id not in PLAN:
        archived = ROOT / "_originals" / "pre-m-final" / path
        if archived.is_file():
            original = str(archived.relative_to(ROOT))
        edits = "approved legacy art retained; crop (0,40,1280,680), JPEG q85"
    if asset_id == "SC-07C":
        original = "_originals/pre-m-final/illustrations/scenes/sc-07c.jpg"
        edits = "approved legacy art retained; proposed y400 crop rejected for cutting Ana's hair; final crop (0,320,832,875), JPEG q85"
    if original and not (ROOT / original).is_file():
        original = None
    if original:
        original_hash = sha256(ROOT / original)
    alt = ALT_OVERRIDES.get(path, source_alt)
    criteria = {
        "sentido": approved,
        "sem_texto": approved,
        "elenco": approved if (asset_id in PLAN and PLAN[asset_id]["cast"]) or asset_id in {"OP-00", "OP-01", "OP-02", "OP-03", "OP-04", "OP-07", "OP-08", "OP-F", "SC-07C"} else "n/a",
        "estilo": approved,
        "variedade": approved,
        "anatomia": approved if "/vocab/" not in path and asset_id not in {"IMG-11", "IMG-12", "IMG-15", "IMG-16"} else "n/a",
        "cultura": approved,
        "formato": approved,
        "alt": True,
    }
    notes = []
    if alt != source_alt:
        notes.append("manifest alt updated for the new content; manuscript/compose alt still needs parent synchronization")
    if asset_id in PLAN and not approved:
        notes.append("awaiting reviewed regeneration; current or missing asset is not approved")
    if "/vocab/" in path and (width, height) == (720, 720):
        notes.append("retained bank card at 720x720, within the 1024 px maximum")
    if asset_id == "SC-07C":
        notes.append("retained crop accepted at 832x555 without upscaling")
    origin = "regenerada" if asset_id in PLAN else "mantida"
    if asset_id in {"IMG-33", "IMG-34", "IMG-36", "IMG-37", "IMG-40"}:
        origin = "nova"
    entry = {
        "id": asset_id,
        "file": path,
        "origin": origin,
        "source": source,
        "prompt": prompt,
        "date": DATE,
        "page_v3": PAGES.get(path),
        "alt": alt,
        "source_alt": source_alt,
        "alt_sync_required": alt != source_alt,
        "QA": {
            "status": "aprovado" if approved else "pendente",
            "reviewer": "visual inspection plus qa_images.py",
            "criteria": criteria,
            "notes": " ".join(notes),
        },
        "width": width,
        "height": height,
        "mode": mode,
        "format": actual_format,
        "sha256": sha256(target),
        "model": model,
        "reference_images": references,
        "original": original,
        "original_sha256": original_hash,
        "additional_originals": additional,
        "bank_path": bank_path,
        "bank_sha256": bank_hash,
        "edits": edits,
    }
    return entry


def sync_generation_log(images):
    existing = []
    if LOG.is_file():
        with LOG.open(encoding="utf-8", newline="") as handle:
            reader = csv.DictReader(handle)
            fields = reader.fieldnames
            existing = list(reader)
    else:
        fields = ["date", "file", "original_sha256", "register", "generator", "model", "prompt", "reference_images", "dest", "qa"]
    seen = {(row.get("file"), row.get("dest")) for row in existing}
    for entry in images:
        if entry["source"] != "codex" or not entry["original"]:
            continue
        key = (entry["original"], entry["file"])
        if key not in seen:
            existing.append({
                "date": entry["date"], "file": entry["original"], "original_sha256": entry["original_sha256"],
                "register": "r2" if "/vocab/" in entry["file"] else "r1", "generator": "codex",
                "model": entry["model"], "prompt": entry["prompt"],
                "reference_images": "; ".join(entry["reference_images"]), "dest": entry["file"],
                "qa": entry["QA"]["status"] + "; " + entry["edits"],
            })
        for extra in entry.get("additional_originals", []):
            raw = ROOT / extra["file"]
            if not raw.is_file() or (extra["file"], extra["file"]) in seen:
                continue
            existing.append({
                "date": entry["date"], "file": extra["file"], "original_sha256": sha256(raw),
                "register": "r1", "generator": "codex", "model": entry["model"], "prompt": entry["prompt"],
                "reference_images": entry["original"], "dest": extra["file"], "qa": extra["role"],
            })
    temporary = LOG.with_suffix(".tmp.csv")
    with temporary.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(existing)
    temporary.replace(LOG)


def sync_raw_logs():
    entries = load_manifest() if MANIFEST.is_file() else []
    for asset_id, item in PLAN.items():
        raw = ROOT / "_originals" / (asset_id + ".png")
        if not raw.is_file():
            continue
        entries.append({
            "source": "codex", "original": str(raw.relative_to(ROOT)), "file": item["dest"],
            "date": DATE, "original_sha256": sha256(raw),
            "model": "built-in image_gen (gpt-image-2 default documented)",
            "prompt": final_prompt(asset_id), "reference_images": item["refs"],
            "QA": {"status": "aprovado" if asset_id in APPROVED else "pendente"},
            "edits": "raw preserved and logged before final manifest", "additional_originals": [],
        })
    sync_generation_log(entries)
    with LOG.open(encoding="utf-8", newline="") as handle:
        count = sum(1 for _ in csv.DictReader(handle))
    print("imagens-log.csv: %d rows after raw synchronization" % count)


def build_manifest():
    refs = active_refs()
    images = [make_entry(path, refs[path]) for path in sorted(refs)]
    order = {"IMG-00": 0}
    images.sort(key=lambda entry: (order.get(entry["id"], 1), entry["id"], entry["file"]))
    data = {
        "schema_version": "1.0.0",
        "book_id": "portoghese-brasiliano-per-italofoni",
        "date_basis": "2026-10-23 asset processing/QA; page_v3 is populated only where stated in M.3, null means unverified",
        "active_reference_count": len(refs),
        "reference_renames": json.loads((ROOT / "assets" / "reference_renames.json").read_text(encoding="utf-8")),
        "images": images,
    }
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    temporary = MANIFEST.with_suffix(".tmp.json")
    temporary.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temporary.replace(MANIFEST)
    sync_generation_log(images)
    print("manifest: %d active assets; %d approved; %d pending" % (len(images), sum(e["QA"]["status"] == "aprovado" for e in images), sum(e["QA"]["status"] != "aprovado" for e in images)))


def load_manifest():
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    return data["images"] if isinstance(data, dict) else data


def phash(image):
    grey = ImageOps.fit(image.convert("L"), (32, 32), Image.Resampling.LANCZOS)
    pixels = np.asarray(grey, dtype=float)
    n = np.arange(32)
    k = np.arange(8)[:, None]
    basis = np.cos(np.pi * (2 * n[None, :] + 1) * k / 64)
    basis[0] *= 1 / math.sqrt(2)
    basis *= math.sqrt(2 / 32)
    low = basis @ pixels @ basis.T
    values = low.flatten()
    return values > np.median(values[1:])


def variants(image):
    width, height = image.size
    result = {"full": image, "center80": ImageOps.crop(image, (width * .1, height * .1, width * .1, height * .1)), "center60": ImageOps.crop(image, (width * .2, height * .2, width * .2, height * .2))}
    for name, ratio in (("crop2x1", 2), ("crop3x2", 1.5), ("crop5x8", .625)):
        current = width / height
        if current > ratio:
            crop_width = int(height * ratio)
            box = ((width - crop_width) // 2, 0, (width + crop_width) // 2, height)
        else:
            crop_height = int(width / ratio)
            box = (0, (height - crop_height) // 2, width, (height + crop_height) // 2)
        result[name] = image.crop(box)
    return result


DUPLICATE_REVIEW = {}


def duplicates():
    refs = active_refs()
    paths = sorted(path for path in refs if "/openers/" in path or "/scenes/" in path or path == "illustrations/cover.png")
    hashes = {}
    for path in paths:
        with Image.open(ROOT / path) as image:
            hashes[path] = {name: phash(variant) for name, variant in variants(image).items()}
    pairs = []
    for index, left in enumerate(paths):
        for right in paths[index + 1:]:
            comparisons = []
            for left_name, left_hash in hashes[left].items():
                for right_name, right_hash in hashes[right].items():
                    comparisons.append((int(np.count_nonzero(left_hash != right_hash)), left_name, right_name))
            best = min(comparisons)
            full = next(item[0] for item in comparisons if item[1] == "full" and item[2] == "full")
            if best[0] < 10 or full < 10:
                justification = DUPLICATE_REVIEW.get((left, right))
                pairs.append({"left": left, "right": right, "full_distance": full, "crop_distance": best[0], "left_variant": best[1], "right_variant": best[2], "requires_visual_justification": justification is None, "justification": justification})
    result = {
        "method": "64-bit pHash, DCT 32x32 with 8x8 low frequencies; full, center 80/60, and center aspect crops 2:1, 3:2, 5:8; every pair and every variant compared",
        "threshold": 10,
        "scene_count": len(paths),
        "scene_sha256": {path: sha256(ROOT / path) for path in paths},
        "pairs": pairs,
    }
    out = ROOT / "assets" / "qa" / "duplicates.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("pHash: %d scenes; %d pairs below threshold -> %s" % (len(paths), len(pairs), out.relative_to(ROOT)))
    return result


def check():
    refs = active_refs()
    errors = []
    if len(refs) != 80:
        errors.append("expected 80 active raster references, found %d" % len(refs))
    for path in sorted(refs):
        target = ROOT / path
        if not target.is_file():
            errors.append("missing %s" % path)
            continue
        try:
            with Image.open(target) as image:
                image.verify()
            with Image.open(target) as image:
                actual_format, width, height, mode = image.format, image.width, image.height, image.mode
                current_id = asset_identifier(path)
                expected_width, expected_height, expected_type = expected_format(current_id, path)
                if expected_type and actual_format != expected_type:
                    errors.append("%s: format %s, expected %s" % (path, actual_format, expected_type))
                if expected_width and (width, height) != (expected_width, expected_height):
                    errors.append("%s: %dx%d, expected %dx%d" % (path, width, height, expected_width, expected_height))
                if "/vocab/" in path:
                    if mode != "RGBA":
                        errors.append("%s: mode %s, expected RGBA" % (path, mode))
                    elif image.getchannel("A").getextrema()[0] != 0:
                        errors.append("%s: no fully transparent pixels" % path)
                    if max(width, height) > 1024:
                        errors.append("%s: dimension above 1024" % path)
        except Exception as exc:
            errors.append("%s: %s" % (path, exc))
    if MANIFEST.is_file():
        images = load_manifest()
        manifest_files = {entry["file"] for entry in images}
        if manifest_files != set(refs):
            errors.append("manifest/reference mismatch: manifest-only %s; reference-only %s" % (sorted(manifest_files - set(refs)), sorted(set(refs) - manifest_files)))
        for entry in images:
            target = ROOT / entry["file"]
            if target.is_file() and entry.get("sha256") != sha256(target):
                errors.append("manifest hash mismatch: %s" % entry["file"])
            if entry["QA"]["status"] != "aprovado":
                errors.append("visual QA not approved: %s" % entry["id"])
            if not entry.get("alt", "").strip():
                errors.append("empty Italian alt: %s" % entry["id"])
    import io
    cast_index = json.loads((ROOT / "assets" / "cast" / "index.json").read_text(encoding="utf-8"))
    for item in cast_index:
        try:
            with Image.open(ROOT / item["source"]) as opened:
                crop = opened.convert("RGB").crop(tuple(item["crop"]))
            buffer = io.BytesIO()
            crop.save(buffer, "PNG", optimize=True)
            reproduced = hashlib.sha256(buffer.getvalue()).hexdigest()
            actual = sha256(ROOT / item["file"])
            if reproduced != item["sha256"] or actual != item["sha256"]:
                errors.append("cast reference is not reproducible: %s" % item["id"])
        except Exception as exc:
            errors.append("cast reference %s: %s" % (item["id"], exc))
    sales = ROOT / "sales" / "cover.webp"
    try:
        with Image.open(sales) as image:
            if image.format != "WEBP" or image.size != (1200, 1800):
                errors.append("sales/cover.webp: expected WEBP 1200x1800, got %s %s" % (image.format, image.size))
        if not (ROOT / "_originals" / "pre-m-final" / "sales" / "cover.webp").is_file():
            errors.append("previous sales cover was not preserved")
    except Exception as exc:
        errors.append("sales/cover.webp: %s" % exc)
    duplicate_result = duplicates()
    for pair in duplicate_result["pairs"]:
        if pair["requires_visual_justification"]:
            errors.append("unresolved pHash pair: %s / %s, crop distance %d" % (pair["left"], pair["right"], pair["crop_distance"]))
    print("check: %d active references; %d errors" % (len(refs), len(errors)))
    for error in errors:
        print("ERROR", error)
    return 1 if errors else 0


def board(paths, out, columns=3, cell=(400, 280)):
    font = ImageFont.load_default(size=18)
    width, height = cell
    rows = math.ceil(len(paths) / columns)
    image = Image.new("RGB", (columns * width, rows * (height + 34)), (232, 228, 220))
    draw = ImageDraw.Draw(image)
    for index, path in enumerate(paths):
        with Image.open(ROOT / path) as opened:
            tile = ImageOps.contain(opened.convert("RGB"), (width - 12, height - 12), Image.Resampling.LANCZOS)
        x = (index % columns) * width + (width - tile.width) // 2
        y = (index // columns) * (height + 34) + (height - tile.height) // 2
        image.paste(tile, (x, y))
        draw.text(((index % columns) * width + 8, (index // columns) * (height + 34) + height + 4), Path(path).name, fill=(20, 20, 20), font=font)
    out.parent.mkdir(parents=True, exist_ok=True)
    image.save(out, "JPEG", quality=92, optimize=True)


def boards():
    qa = ROOT / "assets" / "qa"
    for name, appearances in CAST_APPEARANCES.items():
        paths = ["assets/cast/ref-%s.png" % name] + appearances
        board(paths, qa / ("cast-%s.jpg" % name))
    refs = active_refs()
    board(["assets/cast/ref-ana.png", "assets/cast/ref-luca.png", "assets/cast/ref-bruno.png"], qa / "cast-comparison.jpg")
    board(sorted(path for path in refs if "/openers/" in path), qa / "final-openers.jpg", columns=3, cell=(480, 280))
    scene_paths = sorted(path for path in refs if "/scenes/" in path)
    board(scene_paths, qa / "final-scenes.jpg", columns=3, cell=(480, 320))
    vocab = sorted(path for path in refs if "/vocab/" in path)
    board(vocab[:24], qa / "final-vocab-1.jpg", columns=4, cell=(300, 300))
    board(vocab[24:], qa / "final-vocab-2.jpg", columns=4, cell=(300, 300))
    print("boards: cast references, all Ana/Luca/Bruno appearances, openers, scenes and vocab written to assets/qa")


def generation_text(images):
    marker = "\n## Ativos gerados ou recuperados\n"
    base = GENERATION_LOG.read_text(encoding="utf-8") if GENERATION_LOG.is_file() else "Registro de geração e recuperação — 2026-10-23\n"
    base = base.split(marker)[0].rstrip() + "\n"
    lines = [marker.strip(), "", "Uma imagem solicitada por chamada Codex e inspeção antes da seguinte; a edição 01a169cd da capa produziu duas saídas no mesmo fluxo, ambas preservadas e revisadas. Originais preservados antes de qualquer processamento. Hashes abaixo são SHA-256.", ""]
    for entry in images:
        if entry["source"] != "codex":
            continue
        lines.append("%s | %s | raw %s | raw sha256 %s | final sha256 %s | QA %s" % (
            entry["id"], entry["file"], entry.get("original"), entry.get("original_sha256"), entry["sha256"], entry["QA"]["status"]))
        for extra in entry.get("additional_originals", []):
            raw = ROOT / extra["file"]
            if raw.is_file():
                lines.append("  original adicional | %s | %s | sha256 %s" % (extra["role"], extra["file"], sha256(raw)))
    sales = ROOT / "sales" / "cover.webp"
    if sales.is_file():
        lines.append("SALES-COVER-DERIVATIVE | sales/cover.webp | 1200x1800 WebP q90 | sha256 %s | derivada de illustrations/cover.png; anterior em _originals/pre-m-final/sales/cover.webp" % sha256(sales))
    lines += [
        "", "## Tentativas sem asset", "",
        "IMG-02 | sessão 01a169d6-c992-7fe1-a0a4-e147938d0c20 | limite de uso antes da geração; nenhuma imagem produzida; nova tentativa autorizada pelo serviço a partir das 15:27 de 2026-10-23; concluída depois na sessão 01a16a74-5a0d-70e3-9806-0f5b28133571.",
        "IMG-15 | sessão 01a16a8e-5aeb-7150-a843-960385cb6cec | limite de uso antes da geração; nenhuma imagem produzida; nova tentativa autorizada pelo serviço a partir das 19:47 de 2026-10-23.",
        "",
    ]
    GENERATION_LOG.write_text(base + marker + "\n".join(lines[2:]), encoding="utf-8")


def mark(value, pending):
    if pending:
        return "PEND."
    if value is True:
        return "OK"
    if value is False:
        return "FALHA"
    return "n/a"


def report():
    images = load_manifest()
    duplicate_result = duplicates()
    check_status = check()
    approved = sum(entry["QA"]["status"] == "aprovado" for entry in images)
    lines = [
        "# QA de imagens — Portoghese brasiliano per italofoni",
        "",
        "Escopo: os **80 arquivos raster realmente referenciados** pelas páginas ativas. O manifest contém exatamente esse conjunto; capítulos vetoriais antigos, conceitos de capa, referências de elenco e pranchas de QA não são assets ativos do PDF. Inspeção e processamento: 2026-10-23.",
        "",
        "Resultado desta execução: **%d aprovados, %d pendentes**. `qa_images.py check`: **%s**." % (approved, len(images) - approved, "0 erros" if check_status == 0 else "falhas listadas na execução"),
        "",
        "Os status visuais foram atribuídos após inspeção individual ou em prancha ampliada; existência de arquivo nunca foi tratada como aprovação. `page_v3` no manifest é a página da auditoria de 139 páginas, não uma promessa sobre a paginação final.",
        "",
        "## Checklist M.4 — todos os assets ativos",
        "",
        "Critérios na ordem M.4: sentido português/cena; ausência de texto e pseudotexto; identidade do elenco; estilo; variedade; anatomia; plausibilidade cultural e ausência de Cristo Redentor; formato; alt em italiano. `n/a` significa que não há pessoa/elenco recorrente ou anatomia a avaliar. `PEND.` não é aprovação.",
        "",
        "| ID | Arquivo / origem / formato | Sentido | Sem texto | Elenco | Estilo | Variedade | Anatomia | Cultura | Formato | Alt | Status |",
        "|---|---|---|---|---|---|---|---|---|---|---|---|",
    ]
    for entry in images:
        criteria = entry["QA"]["criteria"]
        pending = entry["QA"]["status"] != "aprovado"
        lines.append("| %s | `%s` · %s · %dx%d %s %s | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |" % (
            entry["id"], entry["file"], entry["origin"], entry["width"], entry["height"], entry["format"], entry["mode"],
            mark(criteria["sentido"], pending), mark(criteria["sem_texto"], pending), mark(criteria["elenco"], pending),
            mark(criteria["estilo"], pending), mark(criteria["variedade"], pending), mark(criteria["anatomia"], pending),
            mark(criteria["cultura"], pending), mark(criteria["formato"], pending), mark(criteria["alt"], pending), entry["QA"]["status"]))
    lines += [
        "",
        "As justificativas de processamento, prompts finais, fontes, hashes e observações individuais estão em `assets/manifest.json`. Objetos de banco legados permanecem em 720×720 RGBA, dentro do máximo de 1024 px. Objetos gerados nesta rodada usam 1024×1024 RGBA; cenas e as composições de objetos SC-07a/b usam 1536×1024 JPEG q85; aberturas novas usam 2048×1024 JPEG q85.",
        "",
        "Os mattes legados são reproduzíveis por `python3 layout/qa_images.py matte NOME`; la, roxo, estancia e gramado repetiram byte por byte na validação. As versões finais de la, roxo e gramado usam `--clean` para retirar sombras de estúdio amplas, com a primeira versão alfa preservada em `_originals/alpha-v1/` e inspeção em creme, xadrez e verde escuro.",
        "",
        "## Elenco — T5",
        "",
        "Referências limpas de cabeça e ombros, sem usar o fundo da capa como referência de geração:",
        "",
        "| Referência | Dimensões | Fonte e recorte |",
        "|---|---:|---|",
    ]
    cast_index = json.loads((ROOT / "assets" / "cast" / "index.json").read_text(encoding="utf-8"))
    for item in cast_index:
        lines.append("| `%s` | %dx%d | `%s`, crop %s |" % (item["file"], item["width"], item["height"], item["source"], item["crop"]))
    lines += [
        "",
        "Pranchas: `assets/qa/cast-references.jpg`, `assets/qa/cast-comparison.jpg` e as comparações completas `cast-ana.jpg`, `cast-luca.jpg`, `cast-bruno.jpg`. Estas últimas colocam a ficha ao lado de **todas as cenas ativas** em que cada personagem recorrente aparece. Rafael, Lúcia e Antônio têm fichas em `assets/cast/` para as gerações correspondentes.",
        "",
        "A versão anterior de SC-15b foi reprovada por Ana e Luca fora do modelo e não foi aprovada como substituto. A versão anterior de OP-08 já estava corrigida e foi mantida com crop 2:1. O resultado dos novos compares deve ser lido junto com as linhas de elenco da tabela M.4 acima.",
        "",
        "## Duplicatas — T6",
        "",
        "Método: pHash de 64 bits sobre DCT 32×32 (bloco 8×8), comparando imagem inteira, crops centrais 80%%/60%% e crops centrais nas proporções 2:1, 3:2 e 5:8. Foram comparados todos os pares entre capa, 19 aberturas e 12 cenas (%d assets). Qualquer distância abaixo de 10 exige justificativa visual, inclusive quando aparece só num crop." % duplicate_result["scene_count"],
        "",
    ]
    if not duplicate_result["pairs"]:
        lines.append("**Nenhum par com distância < 10.** Não há duplicata pendente nem exceção injustificada.")
    else:
        lines += ["| Par | Distância full | Melhor distância crop | Revisão |", "|---|---:|---:|---|"]
        for pair in duplicate_result["pairs"]:
            review = pair.get("justification") or "PENDENTE: exige inspeção/nova geração; não aprovado automaticamente"
            lines.append("| `%s` ↔ `%s` | %d | %d (%s/%s) | %s |" % (pair["left"], pair["right"], pair["full_distance"], pair["crop_distance"], pair["left_variant"], pair["right_variant"], review))
    lines += [
        "",
        "O par legado OP-15/SC-15a tinha distância 0 no teste crop-aware e foi tratado como duplicata real, não como exceção. O relatório de duplicatas é sempre recalculado pelo `check`, evitando resultado obsoleto depois de substituir um arquivo.",
        "",
        "As normalizações locais de formato feitas em PIL foram mantidas apenas como histórico, nunca como aprovação de conteúdo: os 14 casos com personagens, duplicatas, anatomia ou sentido inadequados foram gerados novamente e revisados. As linhas locais do CSV apontam para derivados preservados e explicam a substituição.",
        "",
        "## Alt e integração",
        "",
        "O campo `alt` do manifest é o texto italiano aprovado para o conteúdo atual. `source_alt` preserva o texto encontrado no manuscript/compose. As linhas abaixo exigem sincronização pelo agente responsável pela integração; nenhum manuscript foi alterado neste workstream.",
        "",
        "| Arquivo | Alt atual na fonte | Alt aprovado no manifest |",
        "|---|---|---|",
    ]
    for entry in images:
        if entry["alt_sync_required"]:
            lines.append("| `%s` | %s | %s |" % (entry["file"], entry["source_alt"], entry["alt"]))
    lines += [
        "",
        "## Renomeações para integração",
        "",
        "- `illustrations/scenes/sc-07a.png` → `illustrations/scenes/sc-07a.jpg`: referência antiga em `manuscript/07-falsi-amici-per-scene-di-vita.md:63` e na página gerada `layout/pages/11.html`.",
        "- `illustrations/scenes/sc-07b.png` → `illustrations/scenes/sc-07b.jpg`: referência antiga em `manuscript/07-falsi-amici-per-scene-di-vita.md:107` e na página gerada `layout/pages/11.html`.",
        "Os manuscritos e as páginas HTML não foram editados; o pai deve sincronizar essas duas extensões ao integrar. Os PNG antigos ficam preservados em `_originals/`.",
        "",
        "## Evidências e limites",
        "",
        "- Pranchas finais: `assets/qa/final-openers.jpg`, `final-scenes.jpg`, `final-vocab-1.jpg`, `final-vocab-2.jpg`; alpha em creme, xadrez e fundo escuro: `legacy-alpha.jpg` e `clean-alpha-review.jpg`; capa antiga/nova/vendas: `cover-comparison.jpg`. Renomeações legíveis por máquina: `assets/reference_renames.json`.",
        "- Inventário do banco com hashes atuais: `INVENTARIO_BANCO.md` e `.csv`. O banco `../corgly-desktop/public` permaneceu somente leitura.",
        "- `sales/cover.webp` foi derivada da IMG-00 em 1200×1800 WebP q90, com tipografia determinística e versão anterior preservada; é registrada como derivada na proveniência, não como imagem ativa do PDF.",
        "- Originais brutos e hashes: `_originals/`; registro: `layout/imagens-log.csv`, `assets/generation_log.txt` e `_originals/provenance.json`.",
        "- Não houve build nem inspeção de um novo PDF neste workstream. T4, T7, T8, paginação final e a verificação bidirecional depois da integração ficam para o agente principal. Nenhum `manuscript/*.md`, CSS, `compose_pages.py`, `build_pdf.py` ou `ebook.ts` foi alterado.",
        "",
    ]
    (ROOT / "IMAGENS_QA.md").write_text("\n".join(lines), encoding="utf-8")
    generation_text(images)
    print("report: IMAGENS_QA.md and assets/generation_log.txt updated")


def matte_distance(rgb, degree, border_fraction, fit_iterations, fit_threshold):
    from scipy import ndimage
    height, width = rgb.shape[:2]
    yy, xx = np.mgrid[0:height, 0:width]
    x = (xx / (width - 1)) * 2 - 1
    y = (yy / (height - 1)) * 2 - 1
    border = (xx < width * border_fraction) | (xx >= width * (1 - border_fraction)) | (yy < height * border_fraction) | (yy >= height * (1 - border_fraction))
    terms = [np.ones_like(x), x, y, x * x, y * y, x * y]
    if degree == 3:
        terms += [x * x * x, y * y * y, x * x * y, x * y * y]
    features = np.stack(terms, axis=-1)
    fit = border.copy()
    for _ in range(fit_iterations):
        coeff = np.linalg.lstsq(features[fit], rgb[fit], rcond=None)[0]
        background = features @ coeff
        distance = np.sqrt(np.sum((rgb - background) ** 2, axis=-1))
        fit = border & (distance < fit_threshold)
    return distance


def matte_alpha(mask):
    from scipy import ndimage
    signed = ndimage.distance_transform_edt(mask) - ndimage.distance_transform_edt(~mask)
    return np.clip((signed + 1.25) / 2.5, 0, 1)


def matte_crop(rgb, alpha, mask, adjust):
    height, width = mask.shape
    ys, xs = np.where(mask)
    x0, x1 = xs.min(), xs.max() + 1
    y0, y1 = ys.min(), ys.max() + 1
    pad = max(12, int(max(x1 - x0, y1 - y0) * .12))
    side = max(x1 - x0, y1 - y0) + 2 * pad
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    left, top = max(0, cx - side // 2), max(0, cy - side // 2)
    right, bottom = min(width, left + side), min(height, top + side)
    if adjust:
        left = right - side if right - left < side else left
        top = bottom - side if bottom - top < side else top
        left, top = max(0, left), max(0, top)
        right, bottom = min(width, left + side), min(height, top + side)
    rgb_image = Image.fromarray(np.uint8(np.clip(rgb, 0, 255)), "RGB").crop((left, top, right, bottom))
    alpha_image = Image.fromarray(np.uint8(alpha * 255), "L").crop((left, top, right, bottom))
    out = Image.new("RGBA", (right - left, bottom - top), (0, 0, 0, 0))
    out.paste(rgb_image, (0, 0))
    out.putalpha(alpha_image)
    canvas = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    canvas.alpha_composite(out, ((side - out.width) // 2, (side - out.height) // 2))
    return canvas.resize((1024, 1024), Image.Resampling.LANCZOS), (left, top, right, bottom)


def legacy_matte(name, clean=False):
    from scipy import ndimage
    if name == "gramado":
        source = ROOT / "_originals/pre-m-final/illustrations/vocab/gramado.png"
        rgb = np.asarray(Image.open(source).convert("RGB"), dtype=float)
        height, width = rgb.shape[:2]
        yy, xx = np.mgrid[0:height, 0:width]
        distance = matte_distance(rgb, 2, .04, 3, 20)
        core = (distance > 35) & (xx >= 100) & (xx < 924) & (yy >= 200) & (yy < 850)
        labels, count = ndimage.label(core)
        sizes = np.bincount(labels.ravel())
        sizes[0] = 0
        main_label = sizes.argmax()
        mask = labels == main_label
        ys, xs = np.where(mask)
        box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
        for label in range(1, count + 1):
            if sizes[label] < 30 or label == main_label:
                continue
            ly, lx = np.where(labels == label)
            cx, cy = lx.mean(), ly.mean()
            if box[0] - 40 <= cx < box[2] + 40 and box[1] - 40 <= cy < box[3] + 40:
                mask |= labels == label
        mask = ndimage.binary_closing(mask, structure=np.ones((3, 3)), iterations=2)
        mask = ndimage.binary_fill_holes(mask)
        if clean:
            red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
            grass = (green > red * .92) & (green > blue * 1.05)
            flower = (xx >= 600) & (xx <= 810) & (yy >= 370) & (yy <= 560)
            mask &= grass | flower
            mask = ndimage.binary_closing(mask, structure=np.ones((3, 3)), iterations=2)
            mask = ndimage.binary_fill_holes(mask)
        return matte_crop(rgb, matte_alpha(mask), mask, False)
    thresholds = {"la": 16, "roxo": 45, "estancia": 45}
    if name not in thresholds:
        raise SystemExit("matte name must be la, roxo, estancia or gramado")
    source = ROOT / "_originals" / "recovered" / (name + ".png")
    rgb = np.asarray(Image.open(source).convert("RGB"), dtype=float)
    height, width = rgb.shape[:2]
    distance = matte_distance(rgb, 3, .06, 4, 18)
    core = distance > thresholds[name]
    labels, count = ndimage.label(core)
    sizes = np.bincount(labels.ravel())
    keep = np.zeros(count + 1, dtype=bool)
    for label in range(1, count + 1):
        if sizes[label] < 18:
            continue
        ys, xs = np.where(labels == label)
        if xs.min() == 0 or ys.min() == 0 or xs.max() == width - 1 or ys.max() == height - 1:
            continue
        keep[label] = True
    mask = keep[labels]
    mask = ndimage.binary_closing(mask, structure=np.ones((3, 3)), iterations=2)
    mask = ndimage.binary_fill_holes(mask)
    labels, count = ndimage.label(mask)
    sizes = np.bincount(labels.ravel())
    keep = np.zeros(count + 1, dtype=bool)
    keep[1:] = sizes[1:] >= 18
    mask = keep[labels]
    if clean and name == "roxo":
        red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        purple = (blue > red * 1.03) & (red > green * 1.12) & (blue > green * 1.25)
        mask &= purple
        mask = ndimage.binary_closing(mask, structure=np.ones((3, 3)), iterations=2)
        mask = ndimage.binary_fill_holes(mask)
    if clean and name == "la":
        yy, xx = np.mgrid[0:height, 0:width]
        allowed = ((xx - 585) / 390) ** 2 + ((yy - 585) / 365) ** 2 <= 1
        points = [(870, 780), (900, 860), (950, 900), (1040, 920), (1080, 960), (1050, 990), (950, 1005), (800, 1000), (720, 1015), (700, 1050), (710, 1085), (735, 1095)]
        for start, end in zip(points, points[1:]):
            x1, y1 = start
            x2, y2 = end
            dx, dy = x2 - x1, y2 - y1
            ratio = np.clip(((xx - x1) * dx + (yy - y1) * dy) / (dx * dx + dy * dy), 0, 1)
            distance_to_segment = np.sqrt((xx - (x1 + ratio * dx)) ** 2 + (yy - (y1 + ratio * dy)) ** 2)
            allowed |= distance_to_segment <= 35
        mask &= allowed
        mask = ndimage.binary_closing(mask, structure=np.ones((11, 11)), iterations=2)
        mask = ndimage.binary_fill_holes(mask)
    return matte_crop(rgb, matte_alpha(mask), mask, True)


def reproduce_matte(name, apply=False, clean=False):
    import shutil
    result, crop = legacy_matte(name, clean=clean)
    target = ROOT / "illustrations" / "vocab" / (name + ".png")
    if apply:
        archive = ROOT / "_originals" / "pre-m-final" / "illustrations" / "vocab" / (name + ".png")
        if target.is_file() and not archive.is_file():
            archive.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, archive)
    else:
        target = ROOT / "assets" / "qa" / (("clean-" if clean else "repro-") + name + ".png")
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".tmp.png")
    result.save(temporary, "PNG", optimize=True)
    temporary.replace(target)
    active = ROOT / "illustrations" / "vocab" / (name + ".png")
    print("matte %s | crop %s | output %s | active match %s | sha256 %s" % (name, crop, target.relative_to(ROOT), sha256(target) == sha256(active), sha256(target)))


def fit_image(image, size):
    target_width, target_height = size
    scale = max(target_width / image.width, target_height / image.height)
    resized = image.resize((math.ceil(image.width * scale), math.ceil(image.height * scale)), Image.Resampling.LANCZOS)
    left = (resized.width - target_width) // 2
    top = (resized.height - target_height) // 2
    return resized.crop((left, top, left + target_width, top + target_height))


def process_asset(asset_id):
    import shutil
    import subprocess
    if asset_id == "IMG-00":
        raise SystemExit("IMG-00 uses the reviewed blended cover; do not overwrite it from the base raw")
    item = PLAN[asset_id]
    raw = ROOT / ORIGINAL_OVERRIDES.get(asset_id, "_originals/%s.png" % asset_id)
    target = ROOT / item["dest"]
    if not raw.is_file():
        raise SystemExit("raw missing: %s" % raw)
    archive = ROOT / "_originals" / "pre-m-final" / item["dest"]
    if target.is_file() and not archive.is_file():
        archive.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(target, archive)
    kind = item["kind"]
    expected_width, expected_height, file_format = expected_format(asset_id, item["dest"])
    size = (expected_width, expected_height)
    target.parent.mkdir(parents=True, exist_ok=True)
    if kind in {"object", "object_scene"}:
        matte = target.with_suffix(".matte.png")
        subprocess.run([
            "python3", str(Path.home() / ".codex/skills/.system/imagegen/scripts/remove_chroma_key.py"),
            "--input", str(raw), "--out", str(matte), "--auto-key", "border", "--soft-matte",
            "--transparent-threshold", "12", "--opaque-threshold", "220", "--despill", "--force",
        ], check=True)
        with Image.open(matte) as opened:
            result = fit_image(opened.convert("RGBA"), size)
        if result.getchannel("A").getextrema()[0] != 0:
            raise RuntimeError("chroma removal left no transparent pixels: %s" % raw)
        if kind == "object_scene":
            ground = Image.new("RGBA", result.size, (244, 239, 230, 255))
            ground.alpha_composite(result)
            result = ground.convert("RGB")
            temporary = target.with_suffix(".tmp.jpg")
            result.save(temporary, "JPEG", quality=85, optimize=True, subsampling=0)
        else:
            temporary = target.with_suffix(".tmp.png")
            result.save(temporary, "PNG", optimize=True)
        matte.unlink()
    else:
        with Image.open(raw) as opened:
            result = fit_image(opened.convert("RGB"), size)
        temporary = target.with_suffix(".tmp.jpg" if file_format == "JPEG" else ".tmp.png")
        if file_format == "JPEG":
            result.save(temporary, "JPEG", quality=85, optimize=True, subsampling=0)
        else:
            result.save(temporary, "PNG", optimize=True)
    temporary.replace(target)
    print("processed %s | raw sha256 %s | final %s | final sha256 %s" % (asset_id, sha256(raw), item["dest"], sha256(target)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["manifest", "check", "duplicates", "boards", "report", "spec", "process", "matte", "sync-logs", "all"])
    parser.add_argument("value", nargs="?", help="IMG id for spec/process or matte name")
    parser.add_argument("--approve", nargs="*", help="explicitly mark reviewed IMG ids approved before rebuilding")
    parser.add_argument("--apply", action="store_true", help="replace the active matte only after comparing the reproduction")
    parser.add_argument("--clean", action="store_true", help="remove broad studio shadows from legacy mattes")
    args = parser.parse_args()
    if args.approve:
        unknown = set(args.approve) - set(PLAN)
        if unknown:
            raise SystemExit("unknown planned ids: %s" % sorted(unknown))
        APPROVED.update(args.approve)
    if args.command == "sync-logs":
        sync_raw_logs()
        return 0
    if args.command == "matte":
        reproduce_matte(args.value, apply=args.apply, clean=args.clean)
        return 0
    if args.command in {"spec", "process"}:
        if args.value not in PLAN:
            raise SystemExit("a planned IMG id is required")
        if args.command == "spec":
            item = PLAN[args.value]
            print(json.dumps({"id": args.value, "prompt": final_prompt(args.value), "refs": item["refs"], "raw": "_originals/%s.png" % args.value, "dest": item["dest"]}, ensure_ascii=False))
        else:
            process_asset(args.value)
        return 0
    if args.command in {"manifest", "all"}:
        build_manifest()
    if args.command in {"duplicates", "all"}:
        duplicates()
    if args.command in {"boards", "all"}:
        boards()
    if args.command in {"report", "all"}:
        report()
    if args.command in {"check", "all"}:
        return check()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
