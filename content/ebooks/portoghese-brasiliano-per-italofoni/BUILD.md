# Build do ebook italiano

A fonte editorial é `manuscript/`. Os diagramas vivos saem de `layout/html_figures.py`; a base vetorial do mapa está em `layout/data/brazil_states.json`, com origem Natural Earth documentada no próprio JSON. `layout/compose_pages.py` gera os HTMLs e o manifesto de seções. Não edite `layout/pages/*.html` nem o PDF diretamente.

Execute a partir de `content/ebooks/portoghese-brasiliano-per-italofoni`:

```bash
python3 layout/compose_pages.py
python3 layout/check_book.py
python3 layout/build_pdf.py /home/pedro/Downloads/portoghese-brasiliano-per-italofoni.pdf
python3 layout/validate_pdf.py /home/pedro/Downloads/portoghese-brasiliano-per-italofoni.pdf
python3 layout/render_qa.py /home/pedro/Downloads/portoghese-brasiliano-per-italofoni.pdf
```

- `check_book.py`: T1/T2/T3/T9, referências, IDs de áudio, estrutura dos diagramas e imagens.
- `validate_pdf.py`: T4/T8/T9, bookmarks, metadados, `/Lang (it)`, tags, PDF/UA-1 declarado, links, dimensões e ocupação das páginas.
- `render_qa.py`: todas as páginas a 60 dpi, páginas com imagem a 110 dpi e pranchas em `layout/qa/`. A renderização não substitui a inspeção visual.
- Páginas abaixo de 40% de ocupação exigem revisão. Somente exceções inspecionadas podem ser registradas, com motivo e número de página, em `layout/qa/sparse-allowlist.json`.

`layout/build_pdf.py` usa WeasyPrint 69 e o gerador SystemForge, grava Title, Author e Subject corretos, `/Lang (it)`, tags e PDF/UA-1. Uma falha de PDF/UA interrompe o build; não existe fallback silencioso para uma versão inferior. O limite de 35 MB também é verificado no build. `stamp_pdf_info.py` não faz parte da sequência normal.

Se `qpdf` estiver instalado, `validate_pdf.py` executa `qpdf --check`. Caso contrário, usa Ghostscript `nullpage` e registra a limitação, sem declarar equivalência. veraPDF e PAC são validações independentes: sua ausência deve permanecer em `PENDENZE.md` e `RELAZIONE_FINALE.md`; a declaração PDF/UA-1 não significa conformidade validada.

O PDF de leitura fica em Downloads e não entra no repositório. A cópia de venda em `EBOOKS_PRIVATE_DIR` é uma etapa separada de publicação.
