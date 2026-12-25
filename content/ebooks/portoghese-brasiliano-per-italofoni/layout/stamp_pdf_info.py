#!/usr/bin/env python3
"""Aggiorna titolo e autore del PDF senza riscrivere le pagine.

Il generatore, che qui non si modifica, scrive «Livro restaurado». Questo
script aggiunge un aggiornamento incrementale con il titolo reale. Non
inventa una casa editrice.
"""

import re
import sys
from pathlib import Path

TITLE = "Portoghese brasiliano per italofoni"
AUTHOR = "Pedro Corgnati"
SUBJECT = "Portoghese brasiliano per chi parla italiano"


def pdf_string(value):
    escaped = value.replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")
    return "(%s)" % escaped


def stamp(path):
    data = path.read_bytes()
    marker = b"startxref\n"
    position = data.rfind(marker)
    if position < 0:
        sys.exit("startxref assente")
    line_end = data.find(b"\n", position + len(marker))
    previous = int(data[position + len(marker):line_end])

    window = data[max(0, position - 4000):position]
    sizes = list(re.finditer(br"/Size (\d+)", window))
    roots = list(re.finditer(br"/Root (\d+ \d+ R)", window))
    if not sizes or not roots:
        sys.exit("Size o Root assenti nell'ultimo xref")
    size = int(sizes[-1].group(1))
    root = roots[-1].group(1)
    new_id = size
    token = b"%d 0 obj" % new_id
    if token in data:
        sys.exit("oggetto %d gia presente: non timbro" % new_id)

    prefix = b"" if data.endswith(b"\n") else b"\n"
    object_at = len(data) + len(prefix)
    info = (
        b"%d 0 obj\n<< /Title " % new_id + pdf_string(TITLE).encode("ascii")
        + b" /Author " + pdf_string(AUTHOR).encode("ascii")
        + b" /Subject " + pdf_string(SUBJECT).encode("ascii")
        + b" >>\nendobj\n"
    )
    xref_at = object_at + len(info)
    xref = (
        b"xref\n0 1\n0000000000 65535 f \n%d 1\n%010d 00000 n \n" % (new_id, object_at)
        + b"trailer\n<< /Size %d /Root " % (new_id + 1) + root
        + b" /Info %d 0 R /Prev %d >>\n" % (new_id, previous)
        + b"startxref\n%d\n%%EOF\n" % xref_at
    )
    path.write_bytes(data + prefix + info + xref)
    print("timbrato", path, "oggetto", new_id)


if __name__ == "__main__":
    stamp(Path(sys.argv[1]))
