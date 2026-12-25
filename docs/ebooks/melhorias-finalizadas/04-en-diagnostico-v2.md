# Auditoria v2 — *Brazilian Portuguese for English Speakers* (PDF de 148 páginas)

Versão auditada: `brazilian-portuguese-for-english-speakers.pdf` (148 p., WeasyPrint 69.0, 140 × 210 mm, 4,6 MB), comparada frase a frase com a versão anterior (140 p.). Data: 23/10/2026.

## O que foi feito, e os limites

**Examinado:**
- As 148 páginas renderizadas e inspecionadas, com zoom a 220 dpi no IPA, nos códigos de faixa e nas figuras.
- As 15 imagens embutidas, extraídas na resolução nativa.
- Diff de texto v1 → v2: 1.339 linhas de alteração.
- Metadados, fontes, links (161 externos e 42 internos), ordem dos códigos de áudio, páginas vazias e paleta de cores medida.

**Não foi possível examinar:**
- **A pasta `../corgly-desktop/public/`.** Esta sessão não está ligada ao seu computador, então não vi o banco de imagens. O que sei dele vem de `images-plan.md`, que registra "vocabulary icons from the desktop app… unlabeled 3D cutouts on a black ground". O prompt manda o Codex e o Grok inventariarem o banco antes de qualquer escolha.
- **Arquivos-fonte da v2.** Nenhum Markdown novo foi anexado, então a v2 foi comparada com a v1 pelo texto do PDF.
- **Validação humana e fontes externas.** Continuam não feitas, como na auditoria anterior.

---

# PARTE 1 — Diagnóstico executivo

## O que melhorou desde a v1

A revisão anterior foi bem executada na maior parte. Estão corrigidos e devem ser preservados:
- os quatro erros que ensinavam conteúdo falso:
  - o gabarito "an old map" agora traz *Um mapa antigo*;
  - *pão na chapa* agora é "buttered roll toasted on the griddle";
  - na IMG08, *Onde fica a clínica?* saiu da coluna de *estar*;
  - o imperfeito do subjuntivo agora é explicado como hipótese sobre o presente;
- os 4 links quebrados;
- *livraria*, *tarde*, o exemplo do Rio, as âncoras de ó/ô, "English has one sliding e", o gênero -ma, o conversor com -ência/-vel/-dade;
- *obrigada*, *Eu queria…*, *tá* = OK, *teve*, *assistir o*, *Pretendo viajar*, o cartão do sábado, Cepeda, o método de revisão;
- o boilerplate do box de espanhol caiu de 9 para 2 ocorrências; "is not a" caiu de 42 para 7;
- folha de rosto, página de copyright, sumário antes de "How to use", mini-glossário;
- capa em 1664 × 2496 px; Charis SIL para IPA; o sistema de áudio ▶ com "Listening checks".

## O que piorou ou ficou pendente

1. **Notas editoriais vazaram para o texto do leitor (P0).** O executor não conseguiu verificar fontes e anotou isso **dentro do livro**:
   - "The millisecond figures were not re-checked against the original for this edition" (p43), e frases do mesmo tipo nas p15, p57, p58, p60, p78 e p91;
   - "The Brazilian sense is the author's, pending a Brazilian dictionary check", 9 ocorrências (p30, p32, p33, p124, p131…);
   - "[Native review: teve as a spoken past existential.]" (p78);
   - "[USAR SOMENTE APÓS A REVISÃO]" impresso na página de copyright (p3);
   - "Not a diagram of a mouth" e "Monosyllables tom and dom have no stress mark" em legendas;
   - "Pending a more spoken wording" numa tabela; "This page does not promise a result" (p148).
   
   Para o comprador, isso parece um rascunho. É o problema mais grave desta versão.
2. **Placeholders visíveis (P0 para lançamento).** "[A DEFINIR]" aparece 18 vezes; "[ISBN]", "[name…]" e "[contact]" na p3; e o link clicável `https://corgly.app/caminho-a-definir` (p5 e p136) aponta para um endereço que não existe.
3. **Metadados regrediram (P1).** O título do PDF virou **"Livro restaurado"** e o idioma principal virou **pt-BR**, quando o livro é em inglês: leitores de tela vão ler o texto inglês com voz portuguesa. O PDF continua sem tags e sem autor.
4. **Regressão fonética (P1).** *bem* passou a [bẽ] BẼ (p45), contradizendo "Tudo bem? = TOO-doo BẼY" (p36). O correto é [bẽj̃] BẼY. A instrução era uniformizar só as palavras em -om.
5. **Códigos de faixa fora de ordem e com lacunas (P1).**
   - Fora de ordem: Cap. 2 lê A2.01, 02, **09, 10**, 03…; Cap. 4 lê …07, **12, 13**, 09… **22, 08, 23**.
   - Com lacunas: Cap. 6 tem só A6.02, 16, 17, 19, 20, 22; o Cap. 0 começa em A0.03.
   - Ambíguos: "▶ A4.12 ▶ A4.13" para três exemplos (festa, mais, mesmo).
   
   O leitor não consegue achar a faixa nem seguir a playlist.
6. **IMG01 virou um gráfico enganoso (P1).** Uma barra vermelha curta com o rótulo "no score". Barra sugere valor; não há valor. Além disso, o texto da seção diz "the English cell is empty", o que esvazia o argumento do capítulo.
7. **A IMG07 virou uma tabela em imagem com texto de ~4 pt (p59).** É ilegível e não selecionável.
8. **Páginas quase vazias.**
   - p5: só a linha do áudio, que transbordou do sumário;
   - p84: 2 linhas;
   - p148: 2 linhas;
   - p2, p25, p40, p51, p53, p106 e p115: entre 26% e 42% de uso.
9. **"What to do next" ficou depois das Sources (p147–148).** O livro termina com duas linhas soltas.
10. **Ainda pendentes da v1:**
    - fontes Wikipedia ([F9], [F10], [F20], [F50]) e [F64] e [F81];
    - numeração das fontes com lacunas;
    - respellings que violam a regra nova de vogais átonas (prê-tẽ-DÊ, ê-vẽ-too-aw-MẼ-chee, hê-ah-lee-ZAH);
    - ausência de revisão humana.

## Análise visual: por que o livro está maçante

**Medições:**
- Só 15 das 148 páginas têm imagem (~10%). Dessas, 13 são tabelas ou diagramas tipográficos pequenos com rótulos de 4–7 pt, frequentemente com 30–45% de área vazia.
- A única ilustração de verdade é a capa.
- Cerca de 133 páginas são só texto e caixas coloridas no mesmo esquema repetido (box de espanhol amarelo → "Where to spend your time" rosa → autoteste verde → gabarito com borda), nove vezes.
- Todo capítulo abre com uma página de texto, sem imagem.

**Causas, por ordem de impacto:**
1. **Nenhuma ilustração narrativa no miolo.** O livro trata de situações muito visuais (padaria, escritório, convite, avós, porta "PUXE", carro caro) e não mostra nenhuma.
2. **Os pares e os falsos amigos não têm imagem.** *pato/bato, avô/avó, mão/mau, lã/lá, caro/carro, sede/sede, livraria/biblioteca, oficina/escritório, puxar/empurrar* são substantivos concretos, ideais para cartões ilustrados, e hoje são linhas de tabela. É aí que um banco de ícones de vocabulário rende.
3. **Português e inglês têm a mesma aparência.** No corpo do texto, frase portuguesa, tradução inglesa e respelling estão na mesma fonte, peso e cor. Num livro de idioma, isso cansa e dificulta a leitura rápida. O próprio livro diz que grafia, respelling e colchetes "are three different things", mas eles parecem iguais.
4. **Diagramas em PNG com texto minúsculo.** As figuras tipográficas são bitmaps de ~1.100 px reduzidos à largura da coluna: o texto fica pequeno, não selecionável e inacessível.
5. **Aberturas de capítulo sem identidade.** Não há imagem, cor por capítulo nem resumo visual do que vem.
6. **Códigos de áudio como texto azul solto no fim da linha.** Poluem e não formam um sistema visual.

**Potencial disponível:**
- um banco de imagens próprio (Corgly);
- dois executores capazes de gerar imagens (Codex e Grok) e de escrever SVG;
- uma capa com estilo pictórico definido, que pode virar a "bíblia de estilo";
- uma plataforma de áudio própria (corgly.app), que justifica uma identidade visual ligada à marca.

**Recomendação central:** um programa visual em três registros com papéis fixos.
- **R1 — cenas pintadas** no estilo da capa, para as aberturas de capítulo e 4–6 cenas comunicativas.
- **R2 — objetos do banco Corgly** para cartões de pares e falsos amigos.
- **R3 — diagramas em SVG/HTML com texto real**, para fonética e gramática.

Somam-se uma hierarquia tipográfica de quatro camadas (português, tradução, respelling, IPA) e um sistema de ícones e "chips" de áudio. São cerca de 50 itens visuais, priorizados em V1, V2 e V3. Estimativa: +25 a 35 páginas.

## Rubrica (1 a 5)

| Dimensão | v1 | v2 | Comentário |
|---|---|---|---|
| Português brasileiro | 3,5 | 4 | Correções boas; falta a revisão nativa |
| Fonética, IPA e respelling | 3 | 3,5 | Muito melhor; regressão em *bem*; respellings inconsistentes |
| Traduções | 3 | 4 | Os erros graves foram corrigidos |
| Inglês editorial | 2,5 | 3 | Menos defensivo; notas de processo vazadas derrubam a nota |
| Pedagogia | 3,5 | 4 | "Listening checks", autotestes de uso, método claro |
| Evidência e referências | 2,5 | 2,5 | Números retirados, mas Wikipedia segue e o metacomentário entrou no texto |
| Design visual e diagramação | 3,5 | 3 | Visual monótono, figuras ilegíveis, páginas vazias, gráfico enganoso |
| Técnica e acessibilidade | 2 | 2 | Links OK; título e idioma errados; sem tags |
| Prontidão comercial | 2 | 2,5 | Páginas legais e capa OK; placeholders e notas vazadas impedem o lançamento |

**Prontidão:** não lançar. Duas frentes são rápidas e mecânicas: a limpeza de vazamentos e placeholders, e os metadados. Duas são de valor: o programa visual e a revisão humana.

---

# PARTE 2 — Matriz de problemas da v2

Status: **C** = confirmado; **Pr** = provável; **NV** = não verificado.

### A. Status dos itens da auditoria v1

| Item v1 | Status na v2 |
|---|---|
| P0-01 revisão humana | **Pendente** (texto condicional na p3 vazou; ver N-02) |
| P0-02, P0-03, P0-04, P0-05 | **Corrigidos** — preservar |
| P1-01 URLs | **Corrigido** |
| P1-02, P1-03, P1-06, P1-07, P1-10 a P1-17, P1-24, P1-26, P1-27 | **Corrigidos** |
| P1-04 r em coda | **Corrigido** |
| P1-05 tom/dom/bom | **Corrigido**, mas gerou a regressão em *bem* (N-05) |
| P1-08 glifos IPA | **Melhorado** (Charis); falta escala e chave de símbolos (N-14) |
| P1-09 IMG07 | **Substituída** por tabela em imagem ilegível (N-08) |
| P1-18 [F12] | **Parcial**: trocado por "author's, pending…" no texto (N-01) |
| P1-19 e P1-20 fontes e números | **Parcial**: números retirados com metacomentário no texto (N-01); Wikipedia segue |
| P1-21 páginas legais | **Parcial**: existem, com placeholders (N-02) |
| P1-22 capa | **Resolução OK** (upscale 2×); a mancha de batom na xícara do homem continua |
| P1-23 voz | **Muito melhor** |
| P1-25 acessibilidade | **Não feito**, e com regressão de título e idioma (N-03) |
| P2-13 páginas vazias | **Persistem** (N-09) |
| P2-17 numeração das fontes | **Não feito** |

### B. Problemas novos ou remanescentes

| ID | Prior. | Local (pág. PDF) | Problema | Correção | Status |
|---|---|---|---|---|---|
| N-01 | P0 | p15, p43, p57, p58, p60, p78, p91 ("re-checked", "re-opened", "not quoted", "does not add a percentage"); p27 ×3 ("The author's pattern…"); p30 ×2, p32, p33, p124, p131 ×2 e gabarito do cap. 9 ("author's, pending a Brazilian dictionary check"); p59 ("Not a diagram of a mouth"); p135 ("Monosyllables… no stress mark"); p137 ("Pending a more spoken wording"); p148 ("does not promise a result"); p14 e IMG01 ("cell is empty") | Notas de processo editorial impressas para o leitor | Remover todas; resolver a pendência (verificar no dicionário ou reformular a afirmação sem número) e registrar só no relatório | C |
| N-02 | P0 | p3 ("[USAR SOMENTE APÓS A REVISÃO]", "[ISBN]", "[name…]", "[contact]", "[A DEFINIR]" ×4); "[A DEFINIR]" em p11, p14, p17, p26, p41, p54, p68, p85, p97, p109, p118, p135, p136, p148 | Placeholders visíveis | Preencher com os dados do autor, ou retirar a frase até haver dado; o bloco condicional sai do PDF | C |
| N-03 | P1 | Metadados | Title = "Livro restaurado"; /Lang = pt-BR; sem Author; sem tags | Título correto; en-US; Author; PDF marcado | C |
| N-04 | P0 (lançamento) | p5, p136 | Link vivo para `corgly.app/caminho-a-definir` | Só publicar com a URL real; p5 é página órfã | C |
| N-05 | P1 | p45 | *bem* [bẽ] BẼ (regressão) × p36 BẼY | [bẽj̃] BẼY em todas as ocorrências | C |
| N-06 | P1 | Caps. 0, 2, 3, 4, 6, 7, 9 | Códigos ▶ fora de ordem, com lacunas e ambíguos | Renumerar na ordem de leitura, sem lacunas, um código por item, colado ao item português | C |
| N-07 | P1 | IMG01 (p15) e seção da p14 | Gráfico com barra para "no score"; seção sem argumento | Substituir por diagrama "page vs conversation" sem números (V-12) | C |
| N-08 | P1 | IMG07 (p59) | Tabela em PNG com texto de ~4 pt | Tabela HTML real ou diagrama SVG validado (V-24) | C |
| N-09 | P2 | p5, p84, p148; p2, p25, p40, p51, p53, p106, p115 | Páginas órfãs ou quase vazias | Reflow; "What to do next" antes do apêndice ou das Sources | C |
| N-10 | P2 | p147–148 | "What to do next" depois das Sources | Mover e redesenhar como roteiro (V-47) | C |
| N-11 | P2 | p29 e outras | Respellings violam a regra nova de vogais átonas: prê-tẽ-DÊ, ê-vẽ-too-aw-MẼ-chee, hê-ah-lee-ZAH (e *oficina* já foi para o-fee-SEE-nah) | Aplicar a regra a todos | C |
| N-12 | P2 | p100 | "A direct sentence can still be ordinary. Pode me ajudar? … is one of those lines." (inglês truncado) | "A direct question is not rude in itself: *Pode me ajudar?* is normal between people who know each other." | C |
| N-13 | P2 | p122 | "In speech, for today, you will also hear…" | "If the invitation is for today, you will also hear…" | C |
| N-14 | P2 | caps. 3 e 4, apêndice | IPA em Charis com corpo visivelmente maior que o texto; símbolos ɐ, ɾ, ʒ, ɔ, ɛ nunca explicados | IPA a 0,9 em; mini-chave de símbolos no glossário | C |
| N-15 | P2 | cap. 6 Listening check | Usa a mesma faixa do treino (A6.19), com a resposta visível duas páginas antes | Faixa de teste própria, com outro pedido | C |
| N-16 | P2 | p17 (e caps. 3–9) | Linha de áudio redundante: "▶ Audio for this chapter: Companion audio for Chapter 1 — tracks…" | Chip padronizado: "▶ Chapter 1 audio · A1.01–A1.17 · corgly.app/…" | C |
| N-17 | P2 | capa | Upscale da mesma arte; mancha de batom na borda da xícara do homem | Regenerar ou retocar | C |
| N-18 | P2 | p3 | DejaVu Sans (usada no ▶) não consta dos créditos de fonte | Acrescentar | C |
| N-19 | P1 | Sources | Wikipedia ([F9], [F10], [F20], [F50]), [F64], [F81]; numeração com lacunas | Ver a §6 do prompt | C |
| N-20 | P1 | livro inteiro | Revisão humana não feita | Pacote de revisão (o prompt v1, E6, segue válido) | C |

### C. Problemas visuais (detalhados no programa visual do prompt)

| ID | Prior. | Problema | Onde |
|---|---|---|---|
| VIS-01 | P1 | ~133 de 148 páginas só com texto; nenhuma ilustração no miolo | Livro todo |
| VIS-02 | P1 | Português, tradução, respelling e IPA sem hierarquia tipográfica | Todas as listas de exemplos |
| VIS-03 | P1 | Figuras tipográficas em PNG com rótulos de 4–7 pt e 30–45% de vazio | IMG02 (p28), IMG05 (p47), IMG06 (p56), IMG07 (p59), IMG08 (p71), IMG09 (p75), IMG11 (p104), IMG14 (p135) |
| VIS-04 | P1 | Aberturas de capítulo só com texto | p14, 26, 41, 54, 68, 85, 97, 109, 118, 130 |
| VIS-05 | P1 | Pares mínimos e falsos amigos como linhas de tabela, sem imagem | caps. 2, 3, 4, apêndice |
| VIS-06 | P2 | Tabelas de 4 colunas estreitas (falsos amigos) | p29–30, p124 |
| VIS-07 | P2 | Mesma sequência de caixas coloridas nos 9 capítulos, sem ícones nem variação | fim de cada capítulo |
| VIS-08 | P2 | Códigos de áudio sem forma visual própria | todos |
| VIS-09 | P2 | Diálogos (padaria, João, três versões) como listas com marcadores | caps. 6 e 7 |
| VIS-10 | P2 | Folha de rosto vazia, sem relação visual com a capa | p2 |
| VIS-11 | P3 | Sem "páginas de respiro" (divisórias de parte, página de marca corgly.app) | estrutura |

A Parte 3 está em `04-prompt-mestre-v2.md`.
