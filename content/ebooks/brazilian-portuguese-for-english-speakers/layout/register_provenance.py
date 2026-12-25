#!/usr/bin/env python3
"""Register provenance for every illustration in the book (spec §7.6).

Rebuilds the opener (R1) and object (R2) sections of _originals/provenance.json
from the files that actually exist today, and keeps the historical IMG00..IMG14
entries untouched. Idempotent: re-running replaces entries with the same id.

Honesty rules: nothing is invented. Bank exports cite the exact bank file.
Images generated in this pass cite codex with the prompt used. Images whose
origin predates this pass (the twelve 2026-10-21/22 opener scenes, the sixteen
pre-existing objects) keep null model/prompt and an explicit note in `edits`.

Usage:  python3 layout/register_provenance.py
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROVENANCE = ROOT / "_originals" / "provenance.json"
OPENERS = ROOT / "illustrations" / "openers"
OBJECTS = ROOT / "illustrations" / "objects"
DATE = "2026-10-23"
QA = "gap-implementation pass 2026-10-23"
BANK_ROOT = "/home/pedro/Repositórios/systemForge/corgly/corgly-desktop/public"

sys.path.insert(0, str(ROOT / "layout"))
from compose_pages import OPENER_ALT  # noqa: E402
from export_bank_objects import COPY_MAP  # noqa: E402

# Pre-existing objects exported before this pass; the exact bank source file
# was never recorded, so bank_path stays null instead of being guessed.
LEGACY_OBJECTS = [
    "bird", "book", "car", "collar", "cup", "door", "duck", "gift", "glue",
    "hand", "mango", "price", "shopdoor", "water", "wrench", "yarn",
]

OBJECT_ALT = {
    "aeroporto": "A small airport terminal with a control tower and a plane.",
    "agenda": "A purple desk agenda with a calendar grid.",
    "aluno": "A young adult student with a backpack holding a book.",
    "avo": "An elderly grandmother with white hair in a purple dress.",
    "avo-homem": "An elderly grandfather with glasses in a plaid shirt.",
    "bird": "A small brown bird standing on the ground.",
    "book": "An open book with blank pages.",
    "calendario": "A desk calendar with one day circled.",
    "canario": "A yellow canary standing on the ground.",
    "car": "A small grey car.",
    "cansado": "A tired man in a yellow shirt rubbing his eyes.",
    "celular": "A black smartphone with a blank screen.",
    "chave": "A golden key.",
    "collar": "A shirt collar.",
    "cup": "A small cup of coffee on a saucer.",
    "door": "A wooden door.",
    "duck": "A duck.",
    "envelope": "A closed envelope with a seal.",
    "escola": "A school building with a yard.",
    "fabrica": "A colorful factory building with chimneys.",
    "familia": "A family group: two adults and two children.",
    "fantasia": "A jester costume hanging on a hanger.",
    "farmacia": "A pharmacy storefront with a green cross sign.",
    "fone": "Grey over-ear headphones.",
    "fones": "Grey over-ear headphones.",
    "gift": "A gift box with a ribbon.",
    "glue": "A glue stick.",
    "guarda-chuva": "A yellow umbrella.",
    "hand": "An open hand.",
    "ingresso": "A paper ticket.",
    "jornal": "A folded newspaper.",
    "lapis": "A yellow pencil.",
    "lua": "A full moon.",
    "lenco": "A woman holding a white handkerchief.",
    "lista": "A clipboard with a checklist and a pencil.",
    "mala": "A blue rolling suitcase.",
    "mapa": "A folded map.",
    "mascara": "A white theatre mask with ribbons.",
    "medico": "A male doctor in a white coat with a stethoscope.",
    "moeda": "A small pile of coins.",
    "mango": "A mango.",
    "nota-musical": "Colorful floating musical notes.",
    "onibus": "A red bus.",
    "passaro": "A small bird.",
    "polegar": "A hand showing the thumb.",
    "porta": "A wooden door with a frame.",
    "predio": "A multi-storey office building.",
    "presente": "A gift box with a ribbon.",
    "price": "A blank price tag on a string.",
    "raio": "A storm cloud with lightning over a small house.",
    "recibo": "A paper receipt with a pencil.",
    "relogio": "A round wall clock.",
    "reuniao": "Three people talking at a meeting table.",
    "sabia": "A sabiá, an orange-brown thrush, standing on a white ground.",
    "shopdoor": "A shop door with a push bar.",
    "sofa": "An orange sofa.",
    "sol": "A yellow sun with rays.",
    "taxi": "A yellow taxi.",
    "tecido": "A roll of floral fabric.",
    "televisao": "A flat television set with a blank screen.",
    "trofeu": "A gold trophy cup.",
    "water": "A glass of water.",
    "wrench": "An adjustable wrench.",
    "xicara": "A cup and saucer.",
    "yarn": "A ball of yarn.",
}

SABIA_PROMPT = (
    "Single object, soft clay-like 3D render, rounded forms, gentle studio "
    "lighting from upper left, subtle contact shadow, centered, three-quarter "
    "view, isolated on a pure white background. Subject: a sabiá, the "
    "orange-brown thrush, national bird of Brazil: warm rusty-orange breast "
    "and crown, olive-brown back and wings, slender dark pointed beak, small "
    "dark eye, slim legs. Standing upright and alert on the white ground, "
    "facing slightly left. No text, no letters, no numbers, no logos.")

PANEL_PRICE_PROMPT = (
    "Gouache editorial illustration matching a reference padaria scene: at "
    "the counter, the attendant holds up a small blank paper slip (the bill) "
    "between two fingers while Daniel, holding a small wallet, listens. No "
    "readable text anywhere.")

PANEL_REPEAT_PROMPT = (
    "Gouache editorial illustration matching a reference padaria scene: at "
    "the counter, Daniel cups one hand behind his ear and leans slightly "
    "forward with a polite, puzzled smile, asking the attendant to repeat; "
    "the attendant smiles mid-sentence, patient and friendly. No readable "
    "text anywhere.")

CH03_RADIO_PROMPT = (
    "Editorial gouache chapter opener matching illustrations/openers/ch03.jpg "
    "as a style reference: a close, warm Brazilian interior with one adult "
    "hand turning the round tuning knob of a vintage wooden radio on a wooden "
    "desk by a sunlit window. The dial has plain unlabeled tick marks only. "
    "Beside it are exactly two short blank-cover book stacks, one coral and "
    "one deep teal, plus an open cream notebook with blank pages. Gentle "
    "morning light, flat painterly shapes, visible brush texture, no black "
    "outlines. Landscape 1536x1024. No text, letters, numbers, logos, brands, "
    "flags, watermarks, children, faces, extra hands, or malformed fingers.")


def opener_entries():
    entries = []
    for path in sorted(OPENERS.glob("*.jpg")):
        name = path.stem
        alt = OPENER_ALT.get(name, "")
        key = "appendix" if name == "appendix" else name
        if name == "padaria-chapa":
            alt = ("A man toasts a buttered bread roll on a flat griddle in a "
                   "padaria kitchen.")
        entry = {
            "id": "opener-%s" % key,
            "file": "illustrations/openers/%s.jpg" % name,
            "register": "r1",
            "source": "codex",
            "bank_path": None,
            "license": "unverified",
            "model": None,
            "prompt": None,
            "reference_images": [],
            "date": DATE,
            "qa_by": QA,
            "alt": alt,
        }
        if name == "ch03-radio":
            entry.update({
                "model": "codex-imagegen-nativo",
                "prompt": CH03_RADIO_PROMPT,
                "reference_images": ["illustrations/openers/ch03.jpg"],
                "license": "generated by the author via Codex built-in image generation",
                "alt": ("An adult hand tunes a vintage wooden radio beside "
                        "coral and teal books and an open blank notebook in "
                        "warm morning light."),
                "edits": ("generated at 1536x1024; intact PNG preserved as "
                          "_originals/ch03-radio.png; exported as JPEG q92"),
            })
        elif name == "bakery-2":
            entry.update({
                "model": "codex-imagegen-nativo",
                "prompt": PANEL_PRICE_PROMPT,
                "reference_images": ["illustrations/openers/ch06.jpg"],
                "license": "generated by the author via Codex CLI",
                "edits": "generated 1448x1086, saved as JPEG q82",
            })
        elif name == "bakery-3":
            entry.update({
                "model": "codex-imagegen-nativo",
                "prompt": PANEL_REPEAT_PROMPT,
                "reference_images": ["illustrations/openers/ch06.jpg"],
                "license": "generated by the author via Codex CLI",
                "edits": "generated 1448x1086, saved as JPEG q82",
            })
        elif name == "bakery-1":
            entry["edits"] = ("copy of ch06.jpg so the ch06 comic panel matches "
                              "its caption; the original headless scene was "
                              "quarantined to illustrations/_rejected/")
        elif name == "bakery-4":
            entry["edits"] = ("copy of padaria-chapa.jpg so the ch06 comic "
                              "panel matches its caption")
        else:
            entry["edits"] = ("content verified against the chapter brief and "
                              "renamed to the content-matching chapter on "
                              "2026-10-23; generation session predates this pass")
        entries.append(entry)
    return entries


def object_entries():
    entries = []
    for path in sorted(OBJECTS.glob("*.jpg")):
        name = path.stem
        alt = OBJECT_ALT.get(name, name)
        entry = {
            "id": "obj-%s" % name,
            "file": "illustrations/objects/%s.jpg" % name,
            "register": "r2",
            "source": "bank",
            "bank_path": None,
            "license": "author's own Corgly bank art",
            "model": None,
            "prompt": None,
            "reference_images": [],
            "date": DATE,
            "qa_by": QA,
            "alt": alt,
        }
        if name == "sabia":
            entry.update({
                "source": "codex",
                "model": "codex-imagegen-nativo",
                "prompt": SABIA_PROMPT,
                "license": "generated by the author via Codex CLI",
                "edits": "generated 1024x1024 on a white ground, saved as JPEG",
            })
        elif name in COPY_MAP:
            entry["bank_path"] = "public/%s" % COPY_MAP[name]
            entry["edits"] = ("flattened alpha onto a white ground; "
                              "downscaled to at most 1024 px; saved as JPEG q87")
        else:
            entry["edits"] = ("pre-existing bank export from before "
                              "2026-10-23; exact bank file unrecorded")
        entries.append(entry)
    return entries


def main():
    data = json.loads(PROVENANCE.read_text(encoding="utf-8"))
    keep = [e for e in data if e.get("id", "").startswith("IMG")]
    new = opener_entries() + object_entries()
    by_id = {e["id"]: e for e in keep}
    for entry in new:
        by_id[entry["id"]] = entry
    ordered = keep + [e for e in new if e["id"] not in {k for k in (x["id"] for x in keep)}]
    PROVENANCE.write_text(
        json.dumps(ordered, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("register_provenance.py: %d kept (IMG), %d registered -> %d entries"
          % (len(keep), len(new), len(ordered)))


if __name__ == "__main__":
    main()
