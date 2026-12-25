<!-- BEGIN:nextjs-agent-rules -->
# This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` before writing any code. Heed deprecation notices.
<!-- END:nextjs-agent-rules -->

<!-- BEGIN:ebooks-image-rules -->
# Imagens dos ebooks (content/ebooks/*)

- Nunca edite o PDF direto: corrija no Markdown do `manuscript/` e regenere o PDF (`python3 layout/compose_pages.py && python3 layout/build_pdf.py`, dentro do diretório do ebook).
- Diagramas didáticos: sempre HTML/CSS/SVG vivo em `layout/html_figures.py` (texto real, selecionável, ≥ 8 pt; WeasyPrint não aplica CSS externo a `<text>` de SVG — usar atributos de apresentação; evitar flexbox, usar `display: table`/inline-block; `role="img"`/`aria-label` não vazam no PDF 69, mas componentes novos preferem HTML/CSS inline no Markdown).
- Banco de objetos: `../corgly-desktop/public/` (milhares de PNG nomeados pela palavra PT, somente leitura). Exportações vão para `illustrations/objects/` via `layout/export_bank_objects.py` (fundo achatado em branco, ≤1024px); conferir o sentido da palavra antes de usar (`cachorro.png` do banco é filhote — não usar).
- Cenas/aberturas (R1): geradas por IA fora do Kimi — ver `~/.kimi-code/AGENTS.md` para o caminho do gerador (Codex CLI). Toda imagem gerada entra em `layout/imagens-log.csv` (obrigatório), é copiada intacta em `_originals/` e registrada em `_originals/provenance.json` (`layout/register_provenance.py`).
- O gerador legado `layout/render_figures.py` foi removido (figuras agora são HTML vivo); o `layout/build_pdf.py` é o wrapper de renderização (metadados corretos, PDF/UA-1, /Lang en-US) sobre o gerador em `../../ai-forge/tools/legacy-books-pdf-generator`.

Exceção — `portugues-brasileno-para-hispanohablantes` (ES): ainda usa o pipeline legado. Build: `python3 layout/render_figures.py && python3 layout/compose_pages.py && python3 layout/render_pdf.py` (WeasyPrint 69, PDF/UA-1). Diagramas por código em `layout/render_figures.py`; objetos em `illustrations/objetos/` (PT, não `objects/`); não existem `build_pdf.py`, `html_figures.py` nem `export_bank_objects.py` nesse diretório. Neste ebook o WeasyPrint vaza `aria-label` no PDF e flexbox quebra — usar `display: table`.
<!-- END:ebooks-image-rules -->
