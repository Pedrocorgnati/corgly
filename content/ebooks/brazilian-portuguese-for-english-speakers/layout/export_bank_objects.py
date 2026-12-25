#!/usr/bin/env python3
"""Export Corgly bank icons into illustrations/objects/ (R2 register).

Reads PNG icons from the read-only Corgly desktop bank (clay-style 3D
vocabulary art), flattens their alpha onto a white ground to match the
existing objects/*.jpg set, downsizes anything larger than 1024 px, and
writes JPEG q=87 next to the existing objects.

The mapping below was verified image by image against contact sheets on
2026-10-23 (see _originals/provenance.json and
illustrations/objects/MISSING.md). Sources with accents in the bank keep
their original file names here; destination names are ASCII so the figure
pipeline and provenance keys stay simple.

Usage:  python3 layout/export_bank_objects.py
"""

from pathlib import Path

from PIL import Image

BANK = Path("/home/pedro/Repositórios/systemForge/corgly/corgly-desktop/public")
BOOK_ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = BOOK_ROOT / "illustrations" / "objects"

MAX_DIM = 1024
JPEG_QUALITY = 87

# concept -> bank file (verified 2026-10-23)
COPY_MAP = {
    "avo": "avo-senhora.png",               # grandmother, single figure
    "avo-homem": "senhor-idoso.png",        # grandfather, single figure
    "polegar": "polegar.png",               # thumb
    "predio": "prédio.png",                 # office building
    "nota-musical": "música.png",           # floating music notes (tom/dom pair)
    "relogio": "relógio.png",               # clock
    "televisao": "televisao.png",           # TV set
    "familia": "família.png",               # family group (two adults, two children)
    "escola": "escola.png",                 # school building
    "jornal": "jornal.png",                 # newspaper
    "trofeu": "trofeu-premio.png",          # gold trophy cup
    "fabrica": "fabrica.png",               # factory building
    "lua": "lua.png",                       # moon
    "sol": "sol.png",                       # sun
    "mala": "mala.png",                     # rolling suitcase
    "farmacia": "farmacia-aberta.png",      # pharmacy storefront
    "onibus": "onibus.png",                 # bus
    "taxi": "taxi.png",                     # taxi
    "guarda-chuva": "guarda-chuva.png",     # umbrella
    "chave": "chave.png",                   # key
    "ingresso": "ingresso.png",             # ticket
    "celular": "celular.png",               # smartphone, blank screen
    "mapa": "mapa.png",                     # folded map
    "porta": "porta.png",                   # wooden door
    "xicara": "xícara.png",                 # cup and saucer
    "sofa": "sofá.png",                     # sofa
    "mascara": "mascara-teatro.png",        # theatre mask (pretend)
    "lista": "lista-compras.png",           # checklist clipboard
    "recibo": "recibo.png",                 # receipt
    "aluno": "estudante.png",               # adult student with backpack
    "tecido": "tecido.png",                 # fabric roll
    "fantasia": "fantasia.png",             # jester costume on hanger
    "agenda": "agenda.png",                 # desk agenda/planner
    "moeda": "moeda.png",                   # coins
    "envelope": "envelope.png",             # envelope
    "lenco": "lenco-de-mao.png",            # woman holding a handkerchief
    "medico": "médico.png",                 # male doctor, stethoscope
    "cansado": "estar-cansado.png",         # tired man
    "aeroporto": "aeroporto.png",           # airport with plane
    "reuniao": "reuniao.png",               # people at a meeting table
    "raio": "trovao.png",                   # storm cloud with lightning
    "calendario": "data-calendario.png",    # desk calendar, one day circled
    "fones": "fone.png",                    # headphones
    "lapis": "lápis.png",                   # pencil
    "canario": "canario.png",               # canary (stand-in for sabiá, see MISSING.md)
}


def flatten_on_white(image):
    """Composite an RGBA icon onto a white ground (JPEG has no alpha)."""
    rgba = image.convert("RGBA")
    ground = Image.new("RGBA", rgba.size, (255, 255, 255, 255))
    ground.alpha_composite(rgba)
    return ground.convert("RGB")


def export(concept, bank_name):
    source = BANK / bank_name
    if not source.is_file():
        raise SystemExit("export_bank_objects.py: bank file missing: %s" % source)
    target = OUT_DIR / (concept + ".jpg")
    with Image.open(source) as im:
        flat = flatten_on_white(im)
    if max(flat.size) > MAX_DIM:
        flat.thumbnail((MAX_DIM, MAX_DIM), Image.LANCZOS)
    flat.save(target, "JPEG", quality=JPEG_QUALITY, optimize=True)
    print("%s -> %s (%dx%d)" % (source.name, target.name, flat.width, flat.height))


def main():
    if not BANK.is_dir():
        raise SystemExit("export_bank_objects.py: bank not found: %s" % BANK)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for concept in sorted(COPY_MAP):
        export(concept, COPY_MAP[concept])
    print("export_bank_objects.py: exported %d objects to %s"
          % (len(COPY_MAP), OUT_DIR))


if __name__ == "__main__":
    main()
