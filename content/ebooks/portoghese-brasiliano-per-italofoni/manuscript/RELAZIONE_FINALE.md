# Relação da passagem v3 — 2026-10-23

Fonte: `docs/ebooks/it/05-it-PROMPT_MESTRE_FINAL_v3.md`. PDF gerado de novo em Downloads depois destas mudanças.

## Feito

- **Texto.** T-01…T-10 (acento tônico com grave nas vogais tônicas). F-07, F-08, F-10, F-11, F-12 (frase de carga dos verbos; cartão *figa* com nota de registro e sezione Precisazioni; verbos de Fondamenti completos; 8 links `corgly.app`; posição de Fondamenti e `ripasso` no copy). H-01: 78 adagas removidas só de equivalentes confirmados; restam 51 com fonte (Aulete/Dicio/Priberam → F87). Três afirmações absolutas corrigidas (*máquina*, *pronto*, *súbito*).
- **Q-01/Q-02.** Fontes de carga relidas na íntegra ou no PDF oficial: F19, F41, F59, F60, F61, F63, F65, F67; F83, F84, F85 acrescentadas com limite de leitura declarado. «Giustificazione falsa» restaurada com os números da Tabela 1 de F59. F41+F86 corrigem o mapa do *tu*.
- **Diagramas.** SVG-01…SVG-08 vivos (HTML/SVG, texto real ≥ 8 pt), com base vetorial Natural Earth documentada para o mapa. O mapa do *tu* (SVG-06) foi redesenhado conforme F41+F86: prevalência só em muitas localidades do RS, variação por localidade nas demais regiões, «quasi assente» apenas na cidade de São Paulo, com ressalva explícita.
- **Áudio.** Manuscrito, Allegato H e `COPIONE_AUDIO.md` sincronizados: 36 IDs nos três; 06-02/08-02/09-01 completos; 11-01 repetido junto de *Antes de sairmos*; promessa de transcrição limitada a «dove presente»; notas de produção separadas.
- **Imagens.** Programa M.4 completo: 19 aberturas 2:1, 12 cenas 3:2, 52 objetos PNG RGBA, capa 1600×2560 regenerada com zona de título calma, capa de venda 1200×1800 WEBP nova. Manifesto bidirecional: 80 assets ativos, 80 aprovados. Registros em `layout/imagens-log.csv` e `_originals/provenance.json`. sc-07a/b convertidas para JPEG 3:2; sc-13 regenerada em 3:2 (Codex, referências de elenco anexadas); `figa` com alfa e 1024²; alts finais sincronizados entre manuscrito, manifesto e PDF.
- **Validação.** `check_book.py` (T1/T2/T3/T9, áudio, referências, imagens): ok. `qa_images.py check`: 0 erros. `validate_pdf.py` (T4/T8/T9): ok — 139 páginas (≤139), 33.049.139 bytes (≤35 MB), bookmarks corretos, `/Lang (it)`, `/StructTreeRoot`, `/Marked true`, declaração PDF/UA-1, links `corgly.app` e F61 presentes, integridade Ghostscript. Ocupação: nenhuma página abaixo de 40% na medição final. Pranchas e páginas a 110 dpi inspecionadas visualmente.

## Verificações externas

- F61: percentuais 83,5% e 98,1% relidos e confirmados na Tabela 5 do PDF oficial (Lunati & Santoro, *Italiano LinguaDue* 12/1, 2020). URL oficial registrada na scheda.
- Testes do site (vitest): catálogo 17/17, página de venda 11/11, lista de ebooks 2/2, e2e-fixture 4/4.

## Não feito (limitações)

- **Revisão editorial italiana:** não ocorreu; o pacote `REVISIONE_EDITORIALE_IT.md` e o crédito do livro dizem que ela ainda não aconteceu. A **revisão nativa (português do Brasil)** ocorreu em 2026-10-23; o crédito, o copy de venda e o copione já refletem isso. O nome do revisor fica em `REVISIONE_MADRELINGUA_PB.md`, a preencher pelo autor.
- **Áudio:** as 36 faixas não foram gravadas; URL, acesso, vozes e disponibilidade não decididos.
- **veraPDF/PAC:** não instalados; a declaração PDF/UA-1 não foi validada por verificador independente. `qpdf` ausente (Ghostscript usado, sem equivalência declarada).
- **Reauditoria completa** de todas as fontes, frase a frase: Q-01/Q-02 cobriram as fontes de carga; o restante continua em `PENDENZE.md`.
- **Meta visual 130–135 páginas:** não atingida (139); o limite rígido ≤139 foi respeitado.

## Arquivos-chave desta passagem

`manuscript/` (16 capítulos, anexos, copione, research.md, pacotes de revisão, PENDENZE, CHANGELOG), `copy.ts`, `layout/html_figures.py`, `layout/compose_pages.py`, `layout/check_book.py`, `layout/validate_pdf.py`, `layout/qa_images.py`, `layout/imagens-log.csv`, `assets/manifest.json`, `assets/cast/`, `illustrations/`, `_originals/provenance.json`, `IMAGENS_QA.md`.
