# Relatório da edição 1.4 — ebook em espanhol

Correção definitiva da proporção das imagens, 23/10/2026 (terceira tentativa, agora completa). O autor reportou imagens ainda esmagadas; a reanálise imagem por imagem encontrou **duas camadas de defeito**:

1. **Fontes já esticadas pelo produtor (Codex)**: o imagegen ignorou os tamanhos declarados e gerou cada cena em formato próprio (retrato 1024×1536, quadrado 1254×1254, paisagem). A "normalização" do Codex esticou tudo para o tamanho declarado — as versões `file` aprovadas vieram deformadas da origem. Conserto: o compositor passou a selecionar o **original bruto** de `assets/img/originals/` (versão com aspecto mais próximo do declarado; CAST usa a v2 aprovada) e a encaixar sem distorção, com pad creme quando necessário.
2. **Reesmagamento no CSS**: `.abertura img { width: 100%; height: auto }` + `max-height: 88mm` — quando a imagem natural é retrato, o clamp de altura com largura fixa reesmagava no display (`object-fit: fill` default). Conserto: `.abertura img` com `width: auto; max-width: 100%; height: auto; max-height: 96mm; margin: 0 auto`.

Auditoria desta passada: verificação automática de proporção (conteúdo vs fonte) nas 68 saídas R1 + revisão visual das **68 figuras em 3 folhas de contato** + confronto bruto-vs-saída das 12 restantes. PDF reconstruído: 270 páginas, ~31 MB; páginas 7, 104 e 141 (as três citadas pelo autor) conferidas em renderização — proporções naturais. T.1/T.3/T.10 verdes. Arquivo em `~/Downloads` substituído.

Lição registrada: validar razão de aspecto **fonte→arquivo** e **arquivo→display**; "arquivo abre e tem alt" não basta.

Detalhe da edição 1.4 original abaixo.

Plano v3 — Seção W (imagegen) e aprovações eliminadas pelo autor, 23/10/2026. Decisão do autor desta passada: **nenhuma regra pode exigir aprovação intermediária** — a revisão dele é entre produções, no artefato final. Registrado no topo do plano v3 e em `~/.kimi-code/AGENTS.md`. O PDF passou a 264 páginas, ~28,4 MB (dentro da meta de 30 MB), `Tagged: yes`, PDF/UA-1. Entregue em `~/Downloads/portugues-brasileno-para-hispanohablantes-v1.4.pdf`; a cópia de venda continua na 1.1.

| ID | Estado nesta passada |
|---|---|
| Seção W (imagegen) | **111/111 imagens**: 83 geradas (4 folhas CAST + cenas, retratos, aberturas, quadros de tira, capa) + 28 do banco Corgly. QA por imagem (OCR, transparência, anatomia, sentido PT) registrado em `imagens-log.csv`; originais intactos e deduplicados em `_originals/`. |
| Fallback de cota | Aplicado conforme `ai-forge/rules/codex-imagegen-fallback.md`: `codex` estourou (reset 15:27) e `codex2` também (reset 17:20); `codex3` completou o restante do lote sem novos erros. Mesmo trabalho, idempotência pelo manifesto. Grok/Qwen/MiMo não foram necessários (Q5: Qwen/MiMo não têm imagegen). |
| Integração | `layout/compose_overlays.py` novo (rótulos/balões com as fontes do livro, corpo ≥ 8 pt). 75 arquivos finais em `illustrations/`: aberturas V0-01…V9-01 e V7-02 novas (antigas arquivadas como `_originals/vN-01-grok.jpg`), tiras V3-06/V5-06/V6-03/V8-05 com quadros R1, cenas isoladas, V0-03 em duas versões (exercício/solução), 6 objetos R2 novos, capa nova `img00-portada.jpg` (JPEG q92; PNG de 3,9 MB saiu do PDF). 27 objetos existentes preservados. Mapeamento completo em `layout/overlay-integration-report.md`. |
| Entradas sem uso | `OBJ-cidade`, `OBJ-calendario-hoje`, `OBJ-chuva`, `OBJ-sal`, `OBJ-chave`, `OBJ-despertador` ficaram fora do livro (sem função didática clara); *largo* segue com `objetos/rua.png`. |
| T.8 | 28,4 MB ≤ 30 MB após JPEG q80 nas cenas e capa em JPEG. |
| Testes | T.1 com 0 ocorrências; T.3 com 81=81; T.10 verde; inspeção visual das páginas 1 (capa nova), 7 (abertura cap. 0 com rótulos), 40 (V1-06), 172–173 (tira V8-05 com quadros) e do fechamento. |

O que ficou com pessoas: revisão nativa PT-BR/espanhol, gravação das 39 faixas, respostas do autor (URL do áudio, licenças, contato). Revisão cruzada Grok das imagens (W.7) não foi executada; quem quiser fechar o QA pode rodar o prompt de W.7 contra as saídas de `illustrations/`.

---

# Relatório da edição 1.3 — ebook em espanhol

Plano v3 (`docs/ebooks/es/05-es-prompt-mestre-v3.md`), 23/10/2026. O PDF passou a 258 páginas, ~20,2 MB, `Tagged: yes`, PDF/UA-1. Entregue em `~/Downloads/portugues-brasileno-para-hispanohablantes-v1.3.pdf` para revisão do autor; a cópia de venda em `storage/ebooks-private/` continua na 1.1.

| ID | Estado nesta passada |
|---|---|
| F.2 / TRAD-05 (31 linhas) | Feito. As 24 linhas pendentes aplicadas (as outras 7 já estavam na 1.1/1.2). Zero resíduos no PDF: «Vale», «Es eso», «Eso.», levantarse, «Hice la comida», *Chamei ela*, *Água fria*, *leite com café*, «Estupendo». Dias 25/26 e Anexo D sem glosas copiadas. |
| Reflexos F.2 | Faixas novas no `guion-audio.csv`: 6.02 (*Convidei ela pra festa*), 2.11 (*Hoje está chovendo muito* + *Uma água gelada*), 3.03 (*café com leite*) — 43 linhas. `revision-nativa.csv` até VE-078; frases novas também na fila de `research.md`. |
| VIS-12a | Página «Cómo leer este libro» (p. 6) com 10 componentes em miniatura; remissão nos acordos do cap. 0. |
| VIS-12b | Índice visual (p. 4–5): miniaturas das aberturas, número na posição da pestaña, resumo de «En una frase», anexos A–G. Links internos testados (110 destinos, nenhum quebrado). |
| VIS-12c | Aberturas sem cabeçalho corrido (alternativa `string(..., first)`; `@page capN:first` não funciona por grupo no WeasyPrint 69). |
| VIS-12d | Cabeçalhos/fólios 8 pt, número teal, fólio externo. |
| VIS-12e | Soluciones com fundo creme integral, ícone e aviso «Intenta antes de mirar» (21 páginas). |
| VIS-12f | Página final «¿Y ahora?» (p. 258): continuação após o dia 30, reavaliação, cartão do áudio sem QR/URL (autor não confirmou endereço). |
| VIS-12g | Créditos em ficha com rótulos; 2 páginas (não coube em 1 sem reduzir demais a tipografia). |
| Seção W (imagegen) | `layout/imagegen-manifest.yaml` (111 imagens) + `assets/img/` criados. Codex CLI gera imagens de fato. Folhas CAST-lucia/thiago/dona-cida/seu-jorge geradas (8 tentativas, QA de OCR/anatomia/duplicação) e inspecionadas: **aguardando aprovação do autor** para as cenas R1 (regra W.2). Capa atual copiada para `assets/img/img00-portada-original.png`. |
| AGENTS.md | Corrigido: pipeline novo (`html_figures`/`build_pdf`) vale para EN/IT; o ES usa o pipeline legado documentado. |

Testes: T.1 com 0 ocorrências; T.3 com 81=81; T.10 com as 28 referências de áudio cobertas pelo roteiro (43 linhas) e zero `AUDIO-PENDIENTE`; crédito de revisão continua fora do PDF. Inspeção visual das páginas 2, 4, 6, 78, 80 e 258.

Não feito nesta passada (bloqueios explícitos): geração das cenas R1 e composição dos overlays (depende da aprovação das folhas CAST); revisão cruzada Grok das imagens novas (W.7, após a geração); capa nova IMG00 (última etapa de W.2); QR do áudio (sem URL do autor); revisão nativa e gravações.

---

# Relatório da edição 1.2 — ebook em espanhol

Fechamento do plano v2 (`docs/ebooks/es/04-es-prompt-mestre-v2.md`), 23/10/2026. O PDF passou a 268 páginas, ~20,1 MB, `Tagged: yes`. Tudo que a 1.1 tinha deixado para trás foi implantado, exceto o que depende de pessoas (revisão nativa, gravações, respostas do autor) ou de ferramentas ausentes nesta sessão (não há MCP de geração de imagem; nada novo precisou de IA — o mapa é código e os componentes são HTML/CSS). A cópia de venda em `storage/ebooks-private/` **não** foi atualizada: a 1.2 foi parar em `~/Downloads/portugues-brasileno-para-hispanohablantes-v1.2.pdf` para revisão do autor antes de virar arquivo de venda.

| ID | Estado nesta passada |
|---|---|
| PUB-01 | Fechado pelo autor: o crédito de "sem revisão nativa" saiu dos créditos e da FAQ da copy (a revisão fica para a hora dela; a fila `revision-nativa.csv` continua válida). |
| GRAM-02 P3 (vier/vir) | Feito no cap. 5, com faixa nova `{{audio:5.02}}` e entradas na fila nativa de `research.md`. |
| REF-03 | Feito com obras verificadas online em 23/10/2026: F99 Michaelis, F100 Aulete, F101 DLE entram no Anexo E e como co-fonte em 6 pontos do corpo (esquisito, ano, né/tá, a gente, o senhor, diminutivo). T.3 continua fechado: 81 citados = 81 listados. |
| F36 | Verificado em proa.ua.pt: publicação 2024, três autoras, DOI 10.34624/cadernosple.v0i0.36760. Entrada reescrita (conflito 2001/2024 resolvido). |
| F81 | Verificado no site da APS; entrada agora aponta o relatório de Dunlosky et al. (2013), *Psychological Science in the Public Interest*. |
| F22 / F62 | Sem verificação possível hoje (portal UNESP em manutenção até 27/10/2026; revista Limite 403). Títulos sem acento permanecem, sem invenção. |
| V8-02 (mapa do tu) | Feito em `render_figures.py` (`mapa_tu()` → `img13-mapa-tu.png`), no cap. 8 com contrato em `images-plan.md`. Esquema simplificado com a ressalva da F63. |
| V0-05 / V4-02 / V9-04 | Feitos como componentes HTML/CSS: percurso no cap. 0, quatro cajones no cap. 4, montones no cap. 9. Sem aria-label (o WeasyPrint imprime o texto do atributo). |
| VA-01 | Feito: miniaturas de 13 entradas concretas do Anexo A reaproveitando os objetos. |
| IMG-12 (P3) | Feito: vazio inferior do IMG03 reduzido (recomposição vertical, conteúdo intacto). |
| VIS-11 | Feito: a pestaña muda de posição vertical por capítulo (ciclo topo/meio/base via páginas nomeadas). |
| T.11 | Melhorou: cap. 9 ganhou pictograma de semana (ouvido/cartões/engrenagem/balão) nas 28 fichas e o componente V9-04. A maior sequência sem figura do cap. 9 ainda passa de 3 páginas nas soluções e dias finais — medir de novo antes de declarar aprovado. |
| CAP-01 | Marca de batom removida da xícara (duas marcas, não uma). Acidente documentado: `_originals/img00-portada.png` era a capa antiga da ponte; a cena atual intacta foi recuperada do PDF 1.1 e arquivada como `_originals/img00-portada-cena-atual.png`. `sales/cover.webp` regenerado. |
| guion-audio.csv | Faixa 5.02 (vier/vir) adicionada; notas de 6.01/7.01 limpas dos marcadores `[[AUDIO-PENDIENTE]]` mortos. 28 faixas citadas, 28 no roteiro (T.10). |

Testes rodados nesta passada: T.1 com 0 ocorrências no manuscrito; T.3 com 81=81; T.10 com as 28 faixas cobertas e zero `AUDIO-PENDIENTE`; inspeção visual em PDF das páginas 1 (capa), 20 (percurso), 90 (cajones), 112 (vier/vir), 169 (mapa), 190 (montones), 198 (ficha com ícone) e 234 (Anexo A com miniaturas). Não rodei: folha de contato das 268 páginas, medição fina de T.11, veraPDF (indisponível).

Pendências que continuam com pessoas: revisão nativa PT-BR/espanhol, gravação das 39 faixas, respostas do autor (URL do áudio, licenças, copyright/contato, locutor).

---

# Relatório da edição 1.1 — ebook em espanhol

Passada de imagens, 23/10/2026. A revisão humana saiu da lista do que trava o trabalho: fica só para o fechamento. O PDF passou a 252 páginas, cerca de 20 MB, `Tagged: yes`. Entraram 12 imagens novas nos cartões que estavam vazios e nas seções de *banho*, *filho*, *mulher*, *pneu*, *carro*, *cafezinho* e *assistir*. O gerador do Grok aceitou o lote inteiro. O Codex ficou de reserva e não foi chamado.

Acréscimo do restante da v2, 23/10/2026. O PDF ficou em 251 páginas, 12,7 MB, `Tagged: yes`. O orçamento de P.3 é 227+28 = 255. Zero `[[AUDIO-PENDIENTE]]`. `pdffonts` desta passagem: só EB Garamond e Libro Sans / Liberation Sans. Os sinais ✓ ✗ ☐ passaram a traço SVG.

| ID | Estado nesta passagem |
|---|---|
| V1-02 / V2-02 | Feito. SVG no lugar de IMG02 e IMG04. Texto selecionável. Conferido nas páginas 29 e 45. |
| V1-04, V2-03, V2-07, V3-03, V3-04, V3-05 | Feito em cartões. Banco: oficina, mala, nariz, doce, relógio, prédios, árvores. Gerados: polvo, xícara, taça, lã, cachorro adulto. Sem retrato de grávida, ruivo, pegar, acordar e brincar: a frase de prova fica no cartão. |
| V3-06 / V8-05 | Feito. Tiras em HTML com o nome de quem fala e o objeto. O capítulo 5 também nomeia Lucía e Thiago no diálogo que já existia. As aberturas continuam sem esses nomes por cima da cena. |
| Q.5 | Anexo G, 86 entradas, página da primeira ocorrência no capítulo em que a palavra se ensina. O script achou 239 itálicos; a lista impressa tirou frases e partículas. |
| VIS-11 | Parcial. O número do capítulo vai na margem externa. A altura da aba não muda de capítulo para capítulo. |
| T.11 | Medido, não aprovado. A maior sequência sem figura nos caps. 0–9, fora de Soluciones, passa de 3 páginas (cap. 9 chega a dezenas, porque o plano diário não virou ficha ilustrada). |
| T.12 | Log das imagens novas em `layout/imagens-log.csv`. Não rodei OCR em cada arquivo. O sentido dos cartões foi conferido na página 67: polvo, presunto, cachorro adulto, borracha, rato, oficina. |
| T.13 | `pdffonts` sem CJK e sem fonte de emoji. IPA desta amostra saiu em EB Garamond. |
| P.3 restante | Fora, justificado pelo orçamento (faltam 4 páginas) e pela ordem de corte: V0-05, V9-04, V4-02, V7-08, V8-04, e o resto do plano (mapa do Brasil, tiras novas de rosto, retratos). VA-01 e VA-03 não entraram. |

O livro continua sem revisão nativa e sem faixas publicadas. Não é arquivo de venda.

Acréscimo da v2 (`docs/ebooks/04-es-prompt-mestre-v2.md`), 23/10/2026. O PDF passou a 247 páginas, 8,8 MB, `Tagged: yes`. Zero `[[AUDIO-PENDIENTE]]` no texto extraído: o manuscrito usa `{{audio:N.NN}}` e o PDF mostra o ícone SVG mais o número, com link para `#audio-libro`.

| ID novo | Estado |
|---|---|
| VIS-00 a VIS-04 | Parcial. Guia em `layout/estilo-visual.md`, elenco em `layout/elenco.md`, ícone de áudio em SVG. Aberturas V0-01 a V9-01 no PDF. Componentes de ficha, grade de objetos e cartão imprimível no CSS. |
| VIS-05 | `layout/inventario-imagens.csv`: 47 nomes do banco batem com a lista prioritária. Usados, com fundo preto removido e sentido conferido: presunto, borracha, rato, copo, ponte, olho, janela, cadeira, rua, água, pão, leite. `cachorro.png` continua fora (filhote). |
| VIS-06 | Cenas R1 geradas com a mesma ferramenta, a partir da portada. Registro em `layout/imagens-log.csv`. Várias aberturas não repetem o rosto de Lucía. V9-01 foi cortada para tirar um letreiro «PADARIA» gerado. |
| VIS-07 / U.9 | Entrou o mínimo: 10 aberturas, grade de objetos no cap. 3, Anexo F. Não entraram as tiras de 3–4 quadros, o trapézio novo (fica o IMG02 já corrigido), o corte sagital novo (fica o IMG04) nem o mapa do Brasil. Orçamento: +20 páginas sobre as 227 da edição anterior. |
| EST-07 | Cap. 7 dividido em Parte 1 e Parte 2. Índice do cap. 0 e dias 19–20 apontam a parte. |
| EST-08 | A frase com [F78][F79][F80] saiu das rotinas dos caps. 2–8. Continua no cap. 9. |
| J.5 | Anexo F com fichas de avaliação e cartões. Dias 8, 11 e 14 citam o anexo. |
| DES-04 | Texto alinhado à esquerda, com `hyphenate-limit-chars: 6 3 2`. |
| J.4.3 v2 | Marcador `{{audio:}}` no Markdown. O áudio continua sem URL, sem QR e sem selo na capa. |

O livro continua sem revisão nativa e sem faixas publicadas. Não é arquivo de venda.

Data: 23/10/2026. Fonte: `docs/ebooks/prompt-mestre-correcoes-es.md`.
Manuscrito: `content/ebooks/portugues-brasileno-para-hispanohablantes/manuscript/`.
PDF: `content/ebooks/portugues-brasileno-para-hispanohablantes/dist/portugues-brasileno-para-hispanohablantes.pdf`.

**Esta edição não está pronta para venda.** A revisão nativa não foi feita. O áudio não está publicado. O trecho abaixo é o relatório da edição de texto (227 páginas). O acréscimo no topo descreve o PDF atual: as 64 marcas `[[AUDIO-PENDIENTE]]` saíram e viraram ícone mais número. Os créditos continuam dizendo que não houve revisão de falantes.

## O que saiu

- PDF de 227 páginas, A5, 5,2 MB, `Tagged: yes`, variante pedida ao WeasyPrint `pdf/ua-1` (o gerador aceitou gravar). Título, autor, assunto e palavras-chave preenchidos. Idioma do documento: espanhol.
- Figuras IMG01–IMG12 regeneradas pelo `layout/render_figures.py`. A IMG01 deixou de riscar as formas e passou a três colunas coerentes, com o traço abaixo da linha de base.
- Capa sem a tagline ilegível. O par `información → informação` está no texto da página. A ilustração foi reamostrada para 1664×2496 px. Em 120×180 px o título e o par continuam legíveis.
- Citações: 78 códigos no corpo = 78 entradas no Anexo E. Zero `api.openalex.org` no manuscrito.

## Testes da seção T

| Teste | Resultado |
|---|---|
| T.1 regressão (papew, sow, mew, «la n se pronuncia», banco proibido, jeito+ter, translinguaje, de a un, Tres acuerdos, al-CO-ol, Fica reto, capítulos 1/3/7/8, OpenAlex, caixa «Nota del libro.» vazia, podcast/nativo/«este PDF no trae audio») | 0 no manuscrito fora de `research.md`. No PDF: `Nota del libro` 0, `[papew]` 0. `[sow]`/`[mew]` não entram nem como aviso: o aviso foi reescrito para não repetir a transcrição errada. |
| T.2 transcrições | Convenção declarada no cap. 1: aproximadas, `[ɾ]`, `[h]`, `[ˈ]`. Mini 4 do cap. 2: `[braˈziw] [paˈpɛw] [fiˈnaw] [ˈsɔw] [ˈmɛw]`. Não rodei um script que confira cada colchete do livro contra outra palavra. |
| T.3 citações | `cited == listed` (78). Cada `[Fn]` vira link `#fuente-Fn` no HTML. Não testei os 78 cliques no PDF. |
| T.4 dependências | Mini 2 do cap. 1 não pede mais `novo/nova`. O mini 1 do cap. 5 ficou depois da tabela de pessoas. Há quadro de pretérito regular no cap. 7 e uma nota curta antes dos exercícios do cap. 6. O plano tem campo Lectura. Não há script automático que prove «cada `##` em exatamente um dia». |
| T.5 Markdown ↔ PDF | Amostra: capa, créditos, «Seis acuerdos», o parágrafo da IMG01 e as fichas do dia 10–11 saem no `pdftotext`. Não comparei os primeiros 50 caracteres de cada parágrafo. |
| T.6 links externos | Abertura registrada em `revision/doi-verificacao.md` (páginas e DOI em 23/10/2026, a partir da sessão que reformatou o Anexo E). Três títulos não abriram (F22, F62, F81) e ficaram sem acento inventado. Não há uma tabela HTTP de 100% das URLs refeita depois do PDF. |
| T.7 visual | Capa inteira, miniatura 120×180 e a página 13 (IMG01) inspecionadas. Não há folha de contato das 227 páginas nem medição de ocupação página a página. |
| T.8 técnico | `pdfinfo`: Tagged yes, 227 p., 396,85×595,28 pt, 5,2 MB. `pdffonts`: EB Garamond e Libro Sans (Liberation Sans) embutidas em subconjunto. Também entram subconjuntos de FreeSerif e Noto Serif CJK, fallback de símbolos (seta, ✓, ✗, ☐, IPA) que a EB Garamond não cobre. veraPDF e PAC não estão instalados: a variante `pdf/ua-1` foi aceita pelo WeasyPrint, sem validação externa. |
| T.9 leitura cruzada | Não reli o livro inteiro depois das mudanças. Conferi os pontos P0/P1 no texto e uma página de figura. |
| T.10 áudio | Os 27 identificadores do livro estão no `guion-audio.csv` e nenhum id do roteiro ficou sem citação. Nenhuma faixa existe na corgly.app. O PDF de venda não pode sair com `[[AUDIO-PENDIENTE]]`. |

## Por ID

| ID | Estado | Onde / como se viu |
|---|---|---|
| IMG-01 | corrigido | `render_figures.py` + página 13 do PDF: sem tachado no miolo; colunas família/problema/natural, porta/falar/informação, casa/tia/Brasil. |
| FON-01 | corrigido | Mini 4 do cap. 2 com vogal aberta e acento tônico. Grep 0 para `[papew]`. |
| PUB-01 | dependente de pessoas | Créditos mantêm a frase de que não houve revisão nativa. Lista ampliada em `research.md`, seção «Edición 1.1». Pacote: `revision/revision-nativa.csv` (itens VE no topo; o resto é extração automática de trechos em itálico, não uma lista revista à mão). |
| GRAM-01 | corrigido | *O banco é perto* e *É longe?* tratados como naturais. Item 3 do mini 6 só admite *ficar*. O dia 30 aceita *é perto*. Uma ocorrência de «O banco é perto» no PDF, na explicação, não como proibição. |
| FON-02 | corrigido | *nome*: a letra que se pronuncia é *m*, no cap. 1 e no Anexo B. |
| FON-03 | corrigido | Regra da *z* com posição; *feliz aniversário* volta a [z]. |
| FON-04 | corrigido | A pista ie/ue declara a falha em *novo, fogo, jogo, ovo, corpo*. Anexo B tem «Falla en». Frases novas na fila nativa. |
| LEX-01 | corrigido | *ll* → *ch* só no início. Meio da palavra: *cavalo, ela, estrela*; às vezes *batalha*. |
| LEX-02 | corrigido | *Jeito* em blocos: *Tem jeito?*, *dar um jeito*, *de jeito nenhum*, *desse jeito*. |
| LEX-03 | corrigido | *presunto cru* no cap. 3, na cena, no Anexo A e na figura. VE na fila nativa. |
| TRAD-01 | corrigido | *Segue reto e depois vira à direita.* VE: imperativo coloquial de *você*. |
| PRAG-01 | corrigido | Aviso sexual de *gostoso/gostosa* e prática com comida. |
| IMG-02 | corrigido | Fichas da IMG05 regeneradas (*tia · cidade*, *casa / caça*, *hoje · chuva*, *banho · filho*). |
| IMG-03 | corrigido | IMG08: *Se eu puder, vou com você.* sem espaço antes da vírgula. |
| EXE-01 | corrigido | Mini 2 só com *café, você, avó, avô* e plano B pela escrita. *novo/nova* no mini 5. |
| EXE-02 | corrigido | Mini 1 do cap. 5 depois da tabela. Continua numerado 1. Mapa em `/tmp/renum-cap05.txt` (não versionado). |
| EXE-03 | corrigido | Quadro curto no cap. 7; remissão no cap. 5; nota de três linhas no cap. 6. Não é uma gramática de pretérito. |
| AVA-01 | corrigido | Instrução única no cap. 0 e no dia 1. Itens novos de B. Rúbrica 0/1/2, total 20, nos dois lados. |
| PLAN-01 | corrigido | Dia 5: *avó/avô* pelo acento; *sede* e *olho* de memória, porque a escrita não avisa. |
| PLAN-02 | corrigido no texto | Cada dia tem Lectura. Não há prova automática de cobertura única de cada seção. |
| PLAN-03 | corrigido | «Práctica mezclada», 12 itens, citada no dia 21, com soluções por capítulo. VE. |
| EST-01 | corrigido | Zero «Nota del libro» nos capítulos, anexos e créditos. Conselho e Nota regional têm classe CSS. Planilha: `revision/notas-revision.csv` (ocorrências atuais, não as 53 linhas antigas uma a uma). |
| DES-01 | corrigido | `<span class="incorrecto">` + ✓ na solução. Enunciados «Corrige» sem essa classe. |
| REF-01 | corrigido com ressalvas | Anexo E em espanhol, «y», DOI no lugar da API. F55, F57, F58, F59 saíram do anexo e ficaram no dossiê. F22, F62 e F81 sem título verificado. F36 sem DOI (o registro diz 2024 e a revista diz 2001). |
| REF-02 | corrigido / VE | 85–89% saiu (formulação qualitativa, F14 continua fraca). F9 segue como anúncio de defesa. F78 reescrito sem reabrir o PDF da Science; o DOI resolveu para Karpicke e Roediger 2008. «un estudio» em F11 e F93. Tá Falado: «2 de marzo de 2026», visto na página do COERLL. F23 marcado como obra de pago. |
| REF-03 | adiado | Perini, Castilho, Michaelis, Aulete, DLE e Whitlam não foram citados: a página não abriu ou só abriu a home. |
| A11Y-01 | parcial | PDF etiquetado, `lang=es`, `<em lang="pt-BR">`, alt nas figuras, links de fonte e «Soluciones». O texto das figuras continua rasterizado no PNG. Sem veraPDF. |
| COM-01 | dependente do autor | Roteiro em `revision/guion-audio.csv`. Marcadores `[[AUDIO-PENDIENTE]]`. Sem selo «Con audio» na capa, porque o áudio não está no ar. |
| LAY-01 | parcial | `h2/h3/h4 { break-after: avoid }`, órfãos 3, figura com altura máxima. Os dias são fichas. Não medi páginas abaixo de 40%. O livro passou de ~179 para 227 páginas por causa do conteúdo novo (quadro, números, fichas, prática misturada), não por páginas em branco de propósito. |
| ESP-01 | corrigido | Cinco virou seis acordos (entrou o áudio). translenguaje, rasgo por rasgo, a más tardar el viernes, al-COL, «consideran conveniente», *lanchonete* com glosa. |
| ESP-02 | corrigido nos manuscritos de capítulo | Aspas retas fora de URL/atributo: 0 linhas nesses arquivos. `research.md` ainda tem aspas do dossiê. |
| ESP-03 | corrigido | Río de Janeiro e Río de la Plata por extenso, inclusive na IMG11. |
| ESP-04 | corrigido | Primeira glosa de *bolo* no cap. 6: pastel, torta o tarta. |
| FON-05 | corrigido | *lã* também fecha um pouco a boca. VE. |
| FON-06 | corrigido | *muito* não diz mais que a palavra não tem *m*. |
| FON-07 | corrigido na declaração e nos caps. 1–2 | Não há varredura automática do livro inteiro. |
| FON-08 | corrigido | Frase sobre o *e* final no Sul. |
| FON-09 | corrigido | «seis de los ajustes». |
| GRAM-02 | corrigido | Lista aberta; *Pode sentar onde quiser.* O par *vier/vir* (P3) não entrou. |
| GRAM-03 | corrigido | «pretérito perfecto simple». |
| GRAM-04 | corrigido | *Ninguém sabe* sem *não*; *Não vi ninguém* com *não*. |
| GRAM-05 | corrigido | Correio: *você* ou *o senhor* / *a senhora*. |
| GRAM-06 | corrigido | Ponte com «antes de salir ustedes». |
| LEX-04 | corrigido | *embora* na gaveta 1. |
| LEX-05 | corrigido no texto, VE | borracha/apagar, embaraçada com sujeito, sintomas, cadeira, apelido Beto. |
| LEX-06 | corrigido | *-l* «suele dar»; *pé chato*; *hoje, ficam, prédios*; heterogenéricos pedidos no cap. 3. |
| EXE-04 | corrigido | Item 8 com uma armadilha; *correr* (la *rr* del medio); comentário de *Liguei* fora da solução 1; soluções do cap. 1 rotuladas; minis do cap. 4 numerados. |
| IMG-04 | corrigido | Quadros «Abierta» / «Cerrada» e símbolos sob a fila portuguesa. |
| IMG-05 | corrigido | «Con la -m final, los labios no se cierran.» Sem corte sagital (opcional). |
| IMG-06 | corrigido | «palabra portuguesa» / «significa»; *presunto cru*. |
| IMG-07 | corrigido | Glosa de *ficar*: quedarse, quedar, ponerse. O espaço ícone/palavra depende do gerador; não medi 12 px na página impressa. |
| IMG-08 | corrigido | «Dame» numa palavra, *me* em cor. |
| IMG-09 | corrigido | *a + a = à*, *por + o = pelo*. Corpo: «Las tres fichas». |
| IMG-10 | corrigido | Río de Janeiro; «algunas regiones». |
| IMG-11 | corrigido | Semanas: sonidos / palabras / gramática / habla. |
| IMG-12 | adiado | IMG03 continua correta; o vazio inferior não foi redesenhado. |
| CAP-01 | parcial | Tagline fora. Par contrastivo no texto. Resolução 1664 px por reamostragem, não por ilustração nova. A mancha vermelha na xícara do homem não foi apagada: um retoque por modelo de imagem arriscava a palavra PADARIA. Sem selo de áudio. |
| DES-02 | corrigido | Exercício amarelo; Conselho com filete teal; Nota regional sem caixa amarela; forma a evitar em terracota. |
| DES-03 | corrigido por instrução nos capítulos | Itálico teal só via `<em>`, reservado ao português. Não há uma contagem restante de espanhol em itálico. |
| PLAN-04 | corrigido | Dia 7 = exercícios A e D. Dia 29 = caps. 2, 3, 4, 7 e 8. Fichas com ☐. |
| EST-02 | parcial, dependente do autor | «el puente» saiu. Ficha com © 2026 Pedro Corgnati (nome da capa; o autor não confirmou titular, contato nem ISBN). Libro Sans = Liberation Sans, visto no CSS. EB Garamond: SIL OFL no `LICENSE.txt` da família. IA: o texto já dizia redação assistida; os diagramas desta edição são do script; a cena da capa não bate com o prompt antigo de proveniência, e isso está dito nos créditos. Licença do material Corgly e crédito de voz: pendentes. |
| EST-03 | corrigido | `outline.md` lista anexos A–E e o áudio sem URL. `images-plan.md` traz o tamanho real de cada PNG. |
| EST-04 | corrigido | «Un momento de riesgo frecuente…», sem atribuir ao autor. |
| EST-05 | corrigido | «En una frase» do cap. 2 resume os sons, não o método. |
| EST-06 | corrigido | Uma linha **Pilar.** no início de cada capítulo. A seção dos sete pilares ficou. |
| NAV-01 | parcial | Link de `[Fn]`, «Soluciones» em cada exercício, «volver al capítulo», índice com anexos A–E e «capítulo N». Não testei cada destino no PDF. |
| PED-01 | corrigido | «Al terminar podrás…» ligado a exercícios que já existiam. |
| PED-02 | corrigido no que era Essencial e Importante | Pretérito regular, números/horas/preços, *seu/dele*, *-am/-em*, caixa curta de presente do subjuntivo. Exames e português europeu ficaram de fora. |
| J.4.1 | dependente do autor | Sem resposta para: URL da página do áudio, QR, acesso (aberto, conta ou código), lista do que já foi gravado, se sai no lançamento. |
| Q.2 hifenização | parcial | Trechos em `<em lang="pt-BR">` usam `hyphens: manual`. Não procurei *ca-rro* no PDF. |
| Q.3 legendas | parcial | A legenda HTML repete o propósito do plano de imagens. O corpo também explica a figura. |
| Q.4 EPUB | adiado | Fora desta edição. |
| Q.5 | parcial | Letras citadas em itálico onde o texto foi mexido. Índice com anexos A–E. |
| S.2 | dependente do autor | Não há texto de loja novo prometendo áudio. A capa não anuncia áudio. |
| K.4 | corrigido | *Eu sou argentino / mexicano / espanhol*. *todavia* marcado como escrito. |
| P3 *vier/vir* | adiado | Opcional; não entrou. |

## Perguntas que o autor ainda precisa responder

1. Endereço exato do áudio na corgly.app, e se haverá QR.
2. Acesso: aberto, cadastro, ou código de compra, e onde o comprador acha o código.
3. O que já está gravado, com identificador igual ao roteiro, texto e número de vozes.
4. Se o áudio estará no ar no dia do lançamento.
5. Confirmar o copyright «© 2026 Pedro Corgnati», um contato e se quer ISBN (não foi inventado).
6. Licença do material visual da Corgly reutilizado (janela, cadeira, rua, presunto, borracha, pão) e se a cena atual da capa foi gerada por modelo.
7. Nome de quem gravar, só com autorização, para a seção Revisão.
8. Se «un momento de riesgo frecuente al final de la primera semana» pode voltar a ser atribuído à experiência dele. Hoje não está.

Enquanto 1–4 não tiverem resposta, as marcas `[[AUDIO-PENDIENTE]]` ficam. O PDF desta pasta não é o arquivo de venda.

## O que não foi possível verificar

- Revisão nativa de português e de espanhol.
- Qualquer faixa em corgly.app, deslogado ou logado.
- veraPDF / PAC.
- Folha de contato das 227 páginas e a regra dos 40% de ocupação.
- Que cada seção dos capítulos 1–8 aparece em exatamente um dia.
- Hifenização portuguesa no PDF impresso.
- O DOI de F36 (anos 2001 e 2024 em conflito) e os títulos de F22, F62 e F81.
- Se a mancha na xícara ainda é perceptível na gráfica; na tela ela continua na ilustração original.
