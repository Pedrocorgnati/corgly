#!/usr/bin/env python3
"""Export the active bank-backed vocabulary art without losing transparency."""

import argparse
import csv
import hashlib
import shutil
from collections import deque
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
BANK = ROOT.parents[3] / "corgly-desktop" / "public"
OUT_DIR = ROOT / "illustrations" / "vocab"
ARCHIVE = ROOT / "_originals" / "pre-m-final"
CANVAS = 720
MAX_DIM = 1024

ASSETS = {
    "academia": ("academia.png", "academia.png | erguer-peso-academia.png | segunda-feira-academia.png", "halteres e banco isolados; sem personagem"),
    "bolsa": ("bolsa.png", "bolsa.png | bolsa-de-viagem.png", "bolsa de mão, não mala"),
    "bolso": ("bolso.png", "bolso.png", "bolso com objetos, sentido concreto"),
    "burro": ("burro.png", "burro.png", "exportação legada preservada; o arquivo atual do banco tem camisa e não foi reexportado"),
    "calca": ("calça.png", "calça.png", "calça isolada, duas pernas legíveis"),
    "caldo": ("caldo.png", "caldo.png", "tigela de brodo"),
    "camera": ("camera-fotografica.png", "camera-fotografica.png | maquina-fotografica.png", "câmera fotográfica clássica"),
    "carro": ("carro.png", "carro.png", "automóvel isolado"),
    "cena": ("cena.png", "cena.png", "palco teatral, sentido português de cena"),
    "copo": ("copo.png", "copo.png", "copo americano sem haste"),
    "jantar": ("jantar.png", "jantar.png", "refeição noturna em prato"),
    "loja": ("loja.png", "loja.png", "fachada de loja sem letreiro legível"),
    "macarrao": ("macarrão.png", "macarrão.png", "prato de macarrão"),
    "macio": ("travesseiro.png", "travesseiro.png | macio-travesseiro.png | macio.png", "travesseiro fofo sem mão; substitui a cena com personagem"),
    "manteiga": ("manteiga.png", "manteiga.png", "manteiga na manteigueira"),
    "mao": ("mão.png", "mão.png | mao-aberta.png", "mão aberta isolada"),
    "maquina": ("maquina-costura-antiga.png", "maquina-costura-antiga.png | herdar-maquina-costura.png | maquina-cartao.png", "máquina de costura isolada; não é POS"),
    "marmita": ("marmita.png", "marmita.png | comer-marmita.png | preparar-marmitas.png", "marmita isolada"),
    "meia": ("meia.png", "meia.png", "par de meias"),
    "molho": ("molho-de-tomate.png", "molho-de-tomate.png", "tigela de molho de tomate"),
    "pao": ("pão.png", "pão.png", "pão isolado"),
    "pasta": ("pasta.png", "pasta.png", "pasta portadocumenti, não alimento"),
    "ponte": ("ponte-rio.png", "ponte-rio.png | ponte.png", "ponte arqueada em estilo de objeto; substitui ponte suspensa realista"),
    "prato": ("prato.png", "prato.png", "prato isolado"),
    "prego": ("prego.png", "prego.png", "chiodo, não unhas"),
    "presente": ("presente.png", "presente.png | embrulhar-presentes.png | embalar-presentes.png", "presente embrulhado com laço"),
    "presunto": ("presunto.png", "presunto.png", "presunto fatiado isolado"),
    "quarto": ("quarto-arejado.png", "quarto-arejado.png | quarto.png | quarto-mobiliado.png", "quarto com cama e janelas abertas; versão atual do banco"),
    "sair": ("saida-porta.png", "saida-porta.png | sair-casa.png", "porta aberta com seta de saída; sem personagem, relógio ou pseudotexto"),
    "salsa": ("salsa-tempero.png", "salsa-tempero.png", "maço de salsinha, não molho salsa"),
    "sede": ("agua.png", "agua.png | tomar-agua.png | sedento-sede.png", "copo de água com gotas, sem pessoa ou animais"),
    "subir": ("escada.png", "escada.png | subir-cena.png | subir-morro.png", "escada ascendente isolada, sem personagem"),
    "taca": ("taça.png", "taça.png", "calice com haste"),
    "toalha": ("toalha-de-banho.png", "toalha-de-banho.png", "toalha de banho"),
    "toalha-mesa": ("toalha-de-mesa.png", "toalha-de-mesa.png | toalha-mesa.png | toalha-xadrez.png", "mesa com toalha xadrez"),
    "vermelho": ("tomates.png", "tomates.png | vermelho.png | vermelho-semaforo.png", "tomates vermelhos comunicam a cor sem rótulo"),
}


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def md5(path):
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def archive_current(target):
    if not target.is_file():
        return
    archived = ARCHIVE / target.relative_to(ROOT)
    if archived.is_file():
        return
    archived.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(target, archived)
    if sha256(archived) != sha256(target):
        raise RuntimeError("archive hash mismatch: %s" % archived)


def black_knockout(image):
    rgba = image.convert("RGBA")
    width, height = rgba.size
    pixels = rgba.load()
    background = [bytearray(width) for _ in range(height)]
    queue = deque()

    def push(x, y):
        if background[y][x] or max(pixels[x, y][:3]) >= 48:
            return
        background[y][x] = 1
        queue.append((x, y))

    for x in range(width):
        push(x, 0)
        push(x, height - 1)
    for y in range(height):
        push(0, y)
        push(width - 1, y)
    while queue:
        x, y = queue.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < width and 0 <= ny < height:
                push(nx, ny)
    for y in range(height):
        for x in range(width):
            if background[y][x]:
                pixels[x, y] = (0, 0, 0, 0)
    return rgba


def normalized_object(source):
    with Image.open(source) as opened:
        rgba = opened.convert("RGBA")
    alpha = rgba.getchannel("A")
    corners = [alpha.getpixel((0, 0)), alpha.getpixel((rgba.width - 1, 0)),
               alpha.getpixel((0, rgba.height - 1)), alpha.getpixel((rgba.width - 1, rgba.height - 1))]
    if min(corners) > 250:
        if all(max(rgba.getpixel(point)[:3]) < 48 for point in
               ((0, 0), (rgba.width - 1, 0), (0, rgba.height - 1), (rgba.width - 1, rgba.height - 1))):
            rgba = black_knockout(rgba)
        else:
            raise RuntimeError("opaque bank source needs a reviewed matte: %s" % source)
    alpha = rgba.getchannel("A").point(lambda value: 0 if value < 12 else value)
    rgba.putalpha(alpha)
    bbox = alpha.getbbox()
    if not bbox:
        raise RuntimeError("empty alpha after processing: %s" % source)
    obj = rgba.crop(bbox)
    if max(obj.size) > MAX_DIM:
        obj.thumbnail((MAX_DIM, MAX_DIM), Image.Resampling.LANCZOS)
    pad = int(max(obj.size) * 0.08) + 8
    side = max(obj.size) + 2 * pad
    square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    square.alpha_composite(obj, ((side - obj.width) // 2, (side - obj.height) // 2))
    return square.resize((CANVAS, CANVAS), Image.Resampling.LANCZOS)


def export(concept):
    bank_name = ASSETS[concept][0]
    source = BANK / bank_name
    target = OUT_DIR / (concept + ".png")
    if not source.is_file():
        raise FileNotFoundError(source)
    result = normalized_object(source)
    if result.mode != "RGBA" or result.getchannel("A").getextrema()[0] != 0:
        raise RuntimeError("alpha was not preserved: %s" % source)
    archive_current(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(".tmp.png")
    result.save(temporary, "PNG", optimize=True)
    temporary.replace(target)
    print("%s -> %s; sha256=%s" % (bank_name, target.relative_to(ROOT), sha256(target)))


def write_inventory():
    rows = []
    for concept in sorted(ASSETS):
        bank_name, candidates, reason = ASSETS[concept]
        source = BANK / bank_name
        target = OUT_DIR / (concept + ".png")
        with Image.open(source) as image:
            dimensions = "%dx%d" % image.size
        rows.append({
            "palavra": concept,
            "arquivo_escolhido": "banco:" + bank_name,
            "dimensoes": dimensions,
            "tamanho_bytes": source.stat().st_size,
            "md5": md5(source),
            "sha256": sha256(source),
            "destino": str(target.relative_to(ROOT)),
            "destino_sha256": sha256(target) if target.is_file() else "AUSENTE",
            "candidatos": candidates,
            "motivo": reason,
        })
    fields = ["palavra", "arquivo_escolhido", "dimensoes", "tamanho_bytes", "md5", "sha256", "destino", "destino_sha256", "candidatos", "motivo"]
    with (ROOT / "INVENTARIO_BANCO.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    lines = [
        "# Inventário do banco de imagens — ativos do PDF",
        "",
        "Banco somente leitura: `%s`." % BANK,
        "",
        "Os hashes MD5 e SHA-256 abaixo foram recalculados sobre os arquivos atuais do banco em 2026-10-23. O CSV também contém o SHA-256 de cada exportação ativa. Apenas os 36 vocábulos realmente satisfeitos pelo banco constam aqui; os objetos gerados por Codex estão no manifest e no log de geração.",
        "",
        "A exportação preserva o canal alfa, limpa alfa residual abaixo de 12, recorta pelo bbox, aplica margem de aproximadamente 8%% + 8 px e grava PNG RGBA de 720×720 (máximo de objeto antes da margem: 1024 px). O bege dos cartões vem do CSS, não da imagem.",
        "",
        "| Palavra | Fonte atual | Dimensões | SHA-256 da fonte | Decisão |",
        "|---|---|---:|---|---|",
    ]
    for row in rows:
        lines.append("| %s | `%s` | %s | `%s` | %s |" % (row["palavra"], row["arquivo_escolhido"], row["dimensoes"], row["sha256"], row["motivo"]))
    lines += [
        "",
        "## Substituições sem geração",
        "",
        "- `escada.png` → `subir.png`: escada isolada, sem idoso.",
        "- `agua.png` → `sede.png`: copo com gotas, sem pessoa.",
        "- `travesseiro.png` → `macio.png`: travesseiro sem mão.",
        "- `ponte-rio.png` → `ponte.png`: diorama coeso com o estilo clay.",
        "- `quarto-arejado.png` → `quarto.png`: versão atual com cama e janelas.",
        "- `saida-porta.png` → `sair.png`: porta e seta de saída, sem relógio ou personagem.",
        "",
        "`guardar-casaco.png`, `olhar.png`, `pescador.png`, `pessego.png`, `lenco-de-mao.png`, `lençol.png` e `palestra.png` foram avaliados, mas não satisfazem M.4 para os cartões atuais: trazem personagens, ação ambígua ou objeto pouco claro. `vara-de-pescar.png` também inclui cais e água; por isso não substitui a vara isolada pedida em IMG-27.",
        "",
        "A revisão atual do banco também avaliou `binoculo.png` (mochila e pássaro junto ao binóculo), `palco.png` e `microfone.png` (sem púlpito), `cenários/palestra.png` (palestrante e plateia) e `cama.png` (cobertor, não lençol branco). Esses candidatos não eliminam IMG-24, IMG-30 ou IMG-32.",
        "",
        "`bau-de-madeira.png` tem tecidos sobre o baú, não roupas dobradas dentro de uma caixa com tampa entreaberta; `caixa-de-costura.png` contém material de costura. `maduro-fruta.png` mostra banana e manga, e `fruta.png` mostra maçã, não pêssego. Não há `figa*.png` no banco.",
        "",
    ]
    (ROOT / "INVENTARIO_BANCO.md").write_text("\n".join(lines), encoding="utf-8")
    print("inventory: %d active bank assets" % len(rows))


REVIEWED_REPLACEMENTS = ["macio", "ponte", "quarto", "sair", "sede", "subir"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="+", choices=sorted(ASSETS))
    parser.add_argument("--all", action="store_true", help="re-export every active bank asset, including retained legacy art")
    parser.add_argument("--inventory-only", action="store_true")
    args = parser.parse_args()
    if not BANK.is_dir():
        raise SystemExit("bank not found: %s" % BANK)
    selected = args.only or (sorted(ASSETS) if args.all else REVIEWED_REPLACEMENTS)
    if not args.inventory_only:
        for concept in selected:
            export(concept)
    write_inventory()


if __name__ == "__main__":
    main()
