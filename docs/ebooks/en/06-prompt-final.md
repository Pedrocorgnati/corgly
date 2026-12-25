# PROMPT FINAL DE CORREÇÃO — *Brazilian Portuguese for English Speakers* (versão de 175 páginas)

> Copie tudo a partir daqui para o Codex CLI (ou para o Grok). Deixe acessíveis:
> - o PDF atual (175 p.) e os arquivos-fonte (Markdown/HTML/CSS/SVG);
> - a pasta de ilustrações com `_originals/` e `provenance.json`;
> - `images-plan.md`, `research.md`, `outline.md`;
> - `audio-code-map.csv` e o roteiro de gravação;
> - a pasta `../corgly-desktop/public/` (somente leitura).

---

## 0. MISSÃO E REGRAS

Esta é a **rodada final de acabamento**. O livro já está bom: a estrutura, o conteúdo e o sistema visual funcionam. Sua tarefa é:
1. corrigir os erros remanescentes listados abaixo;
2. gerar as imagens que faltam ou que estão erradas, com a ferramenta de geração de imagem do Codex (imagegen);
3. fechar os detalhes de layout, acessibilidade e referências;
4. verificar tudo e entregar.

**Não reescreva o que está certo** (§2).

Regras invioláveis:

1. **Fonte de verdade.** Edite os arquivos-fonte e regenere o PDF. Nunca edite só o PDF.
2. **Nada de notas de processo no livro.** Nenhuma frase do tipo "pending", "not re-checked", "to be confirmed", "[A DEFINIR]", "TODO" ou "address not in this PDF". Pendências vão para o relatório (E8), nunca para a página.
3. **Imagens geradas nunca contêm texto.** Nem letras, nem números, nem pseudo-letras, nem logotipos, nem bandeiras. Toda palavra que precise aparecer numa imagem (placa "PUXE", balões, rótulos) é composta em HTML/SVG por cima.
4. **Toda mudança se propaga** para texto, figuras, cartões, autotestes, gabaritos, apêndice, survival phrases, alt text, `audio-code-map.csv`, roteiro de áudio, `images-plan.md` e `provenance.json`.
5. **Sem invenção.** Não invente URLs da corgly.app, condições de acesso, ISBN, licenças, nomes de revisores nem dados de pesquisa.
6. **Português.** Toda frase em português nova ou alterada entra na lista de revisão nativa (E6).
7. **Relatório de status por item:** *feito*, *feito — pendente de validação humana*, *não feito (motivo)* ou *bloqueado (motivo)*.

---

## 1. CONTEXTO

- **Livro:** eBook em PDF, em inglês americano, para falantes de inglês que já estudaram um pouco de português brasileiro ("false beginners").
- **Formato:** 140 × 210 mm, WeasyPrint 69.
- **Tipografia:** EB Garamond 11 pt no corpo, Fig UI nas tabelas e figuras, Charis SIL no IPA.
- **Paleta:**

  | Cor | Uso |
  |---|---|
  | `#174B66` | azul-petróleo |
  | `#258A77` | verde |
  | `#DC705E` | coral |
  | `#E3B341` | mostarda |
  | `#FAF8F3` | papel |

- **Mapa de páginas atual:**

  | Seção | Páginas |
  |---|---|
  | Capa | p1 |
  | Folha de rosto | p2 |
  | Copyright | p3 |
  | Contents | p4 |
  | How to use | p5–12 |
  | Cap. 1 | p13 |
  | Cap. 2 | p27 |
  | Cap. 3 | p45 |
  | Cap. 4 | p61 |
  | Cap. 5 | p76 |
  | Cap. 6 | p97 |
  | Cap. 7 | p114 |
  | Cap. 8 | p129 |
  | Cap. 9 | p141 |
  | Appendix | p155 |
  | What to do next | p166 |
  | Sources | p167–175 |

- **Personagens das ilustrações** (manter idênticos):
  - **Daniel**: aprendiz falante de inglês, ~30 anos, pele clara-oliva, cabelo escuro curto penteado de lado, barba feita, camisa polo azul-clara de manga curta com três botões, calça cinza, cinto marrom, sapatos marrons.
  - **Marina**: amiga brasileira, ~30 anos, cabelo castanho-escuro em coque baixo, pequenas argolas douradas, blusa creme de botão com gola e manga curta, calça verde-oliva.
  - **Atendente da padaria**: homem negro brasileiro, ~45 anos, boné branco de padeiro, camiseta branca, avental creme.
- **Áudio complementar:** plataforma corgly.app, com chips "🎧 A3.04" no livro.

---

## 2. PRESERVAR (não alterar sem motivo listado aqui)

- Todas as correções das rodadas anteriores:
  - *Um mapa antigo*; *pão na chapa* = buttered roll toasted on the griddle; IMG de ser/estar/ficar correta; *Se eu tivesse tempo* como hipótese presente;
  - *livraria* lee-vrah-REE-ah; *tarde* TAH-jee com nota regional; exemplo do Rio *festa/mais/mesmo*;
  - *bem* [bẽj̃] BẼY; *tom/dom/bom* [tõ]/[dõ]/[bõ];
  - gênero -ma restrito; conversor -ência/-vel/-dade; *obrigada*; *Eu queria…*; *tá* = OK; *teve*; *assistir o filme* na fala; Cepeda; método Day 0→1→3→8→27.
- Metadados (título, autor, assunto, palavras-chave, en-US), PDF marcado, alt text em todas as figuras, fontes numeradas [1]–[76] com links internos.
- As aberturas ilustradas dos caps. 1, 3, 4, 5, 7 e do apêndice (exceto os ajustes da §9); quadros 1–3 da padaria; capa (exceto o retoque da §9.5).
- Os componentes visuais: cartões de pares; cartões de falsos amigos; grade de gênero; grade ser/estar/ficar; conversor; caro×carro; tabela "Four sounds"; blocos de acento; escada de três passos; "I've… is three shapes"; quando/se; preposições e contrações; formas que encolhem; mapa do "you"; fluxograma de recusa; escada de polidez; cartões de diminutivos (com troca de ícone); "três versões"; propina/constipação; full stop × Spanish habit; fichas modelo; semana; linha do tempo da revisão; pôster de pares; cartão destacável; roteiro "What to do next".
- Hierarquia tipográfica (português em azul-negrito, tradução em romano), chips de áudio, caixas com ícones, "After this chapter you can" com checks.

---

## 3. P0 — BLOQUEIOS DE LANÇAMENTO

### 3.1 Revisão humana (p11)

O texto atual da p11 diz: "No linguist, phonetician, teacher or editor has reviewed the book. That review is still pending, and the Portuguese examples have not been checked by a native speaker."

- **Ação:** gere o pacote E6, com todas as frases em português, respellings e IPA, com página e faixa de áudio. Ele vai para um revisor nativo de PT-BR (com formação em linguística ou ensino de PLE), um foneticista e um revisor nativo de inglês.
- **Enquanto a revisão não acontecer:** mantenha a frase da p11 sem mudança e marque a publicação como **bloqueada** no relatório.
- **Depois da revisão:** troque o parágrafo por
  > "The Portuguese examples, respellings and phonetic transcriptions were reviewed by [nome], [credenciais]. The English text was edited by [nome]. Errors that remain are the author's."
  
  Use os nomes fornecidos pelo autor e acrescente a mesma linha na p3. Não invente nomes.

### 3.2 Áudio inacessível pelo PDF

Hoje existem 0 links para corgly.app. Os chips são só texto, e a p162 diz: "Open the companion audio on corgly.app. The page address is not in this PDF until the tracks are published."

- **Ação, quando o autor fornecer a URL real e o modo de acesso:**
  1. Cada chip de capítulo ("Chapter 3 audio · A3.01–A3.24 · test A3.T1 · corgly.app") vira link para a página do capítulo na corgly.app.
  2. Se a plataforma suportar âncoras por faixa, cada chip de item vira link para a faixa (ex.: `…/chapter-3#A3.04`). Se não suportar, linka para a página do capítulo.
  3. p10: substituir "Open the chapter page, listen first…" por:
     > "Open the chapter's audio page at corgly.app/[URL real], listen first, then read the respelling, then say the word."
     
     Se houver código de acesso ou cadastro, acrescente uma frase com as condições exatas fornecidas pelo autor.
  4. p162, passo 1: trocar por
     > "Open the companion audio at corgly.app/[URL real]. Each chapter has its own page; the track numbers match the chips in this book."
  5. p3: "Companion audio recorded by native speakers of Brazilian Portuguese, available at corgly.app/[URL real]."
- **Sem URL real:** nenhum PDF de lançamento. Registre em E8 e não publique placeholder.

---

## 4. CORREÇÕES DE TEXTO (PT e EN) — substituições exatas

Aplique cada linha em **todas** as ocorrências. A coluna "Antes" traz o texto como está no PDF.

### 4.1 Português: o decalque da frase de confirmação (P1)

"é um sim" é decalque de "is it a yes?". A frase natural em PT-BR falado é **"Só pra eu me organizar: vai dar ou não vai dar?"**. Use sempre "pra" nesta frase, que é fala. Tradução: **"Just so I can plan: can you make it or not?"**

| Pág. | Antes | Depois |
|---|---|---|
| p117 | **Só para eu me organizar: é um sim, ou ainda não dá?** Just so I can plan: is it a yes, or does it still not work? | **Só pra eu me organizar: vai dar ou não vai dar?** Just so I can plan: can you make it or not? |
| p118 (fluxograma) | Ask once: Só pra eu me organizar: é um sim, ou ainda não dá? | Ask once: Só pra eu me organizar: vai dar ou não vai dar? |
| p124 (Where to spend, item 4) | The line that asks "é um sim, ou ainda não dá?" is how you check. | The line that asks "vai dar ou não vai dar?" is how you check. |
| p127 (gabarito 3) | Ask once: Só para eu me organizar: é um sim, ou ainda não dá? | Ask once: Só pra eu me organizar: vai dar ou não vai dar? |
| p146 (cartão) | Back: Só para eu me organizar: é um sim, ou ainda não dá? | Back: Só pra eu me organizar: vai dar ou não vai dar? |
| p149 (mixed review, resposta 7) | Só para eu me organizar: é um sim, ou ainda não dá? | Só pra eu me organizar: vai dar ou não vai dar? |
| p153 (gabarito 7) | Ask once: Só para eu me organizar: é um sim, ou ainda não dá? | Ask once: Só pra eu me organizar: vai dar ou não vai dar? |
| p164 (tabela survival) | Só para eu me organizar: é um sim, ou ainda não dá? / Just so I can plan: is it a yes, or does it still not work? | Só pra eu me organizar: vai dar ou não vai dar? / Just so I can plan: can you make it or not? |
| p164 (cartão destacável) | É um sim, ou ainda não dá? / Is it a yes, or does it still not work? | Vai dar ou não vai dar? / Can you make it or not? |

Propagar para o roteiro de áudio (A7.xx, A9.xx, AX.30) e regravar se já gravado. Lista de revisão nativa: incluir a frase nova.

### 4.2 Âncora "law" remanescente (P1)

| Pág. | Antes | Depois |
|---|---|---|
| p49 | The o of cola and gola is ó, the vowel of "law" held still, not the ô of "note". | The o of cola and gola is the open ó, held still, not the closed ô of "note". Chapter 1 explains why "law" is only a rough guide. |
| p101 (tabela, olha) | look. The ó is the open o of "law", held still. | look. The ó is the open o, held still. |
| p19 (chave, linha ó) | an o with the mouth open wider than for ô; close to "aw" in law for some speakers. Test it on avó in Chapter 3 | Manter (já relativizado). |

### 4.3 Outras correções de conteúdo (P1)

| Pág. | Antes | Depois |
|---|---|---|
| p45 (objetivos, cap. 3) | hear each pair in the companion audio (tracks A3.01–A3.T1), then check yourself… | hear each pair in the companion audio (tracks A3.01–A3.24), then check yourself with the listening test (A3.T1) at the end of the chapter |
| p111 (Listening check, cap. 6) | Play A6.T1. What does the customer order? The line is not the buttered roll from earlier in the chapter. You hear: Um pão de queijo e um café com leite, por favor. | Play A6.T1. What does the customer order? Write it in Portuguese, then in English. |
| p113 (gabarito) | Listening check. A cheese bread roll and a coffee with milk: pão de queijo e um café com leite. The bakery line earlier in the chapter is a different order. | Listening check. Um pão de queijo e um café com leite, por favor: a cheese bread and a coffee with milk, please. |
| p7 | A code in square brackets, such as 1, points to the source list at the end of the appendix. | A small raised number, such as ¹, points to the source list at the end of the book. (E formatar todas as citações como sobrescrito, §5.6) |
| p5 (chip) | How to use this book audio · A0.01–A0.11 · corgly.app | Audio for this section · A0.01–A0.11 · corgly.app |
| p166 | Pick the next item because you missed it. | Choose what to practice next by what you got wrong. |
| p119 | A visitor hears Passe lá em casa mais tarde!, "Drop by the house later!", reads the timing… | A visitor hears *Passe lá em casa mais tarde!* ("Drop by my place later!"), reads the timing… |

### 4.4 Polimento do inglês (P3) — inglês americano idiomático

O livro adota inglês americano; "Shall we" e algumas glosas literais destoam.

| Pág. | Português | Antes | Depois |
|---|---|---|---|
| p99 | Vamo embora? | Shall we go? | Should we head out? |
| p102, p106 | Vamo esperar? / Vamos esperar? | Shall we wait? | Should we wait? |
| p101 | Então a gente vai de ônibus. | So we'll go by bus. | So we'll take the bus. |
| p119 | Vamos tomar um cafezinho? | Let's have a coffee. | Want to grab a coffee? |
| p120 | É rapidinho. | It's quick. | It'll only take a sec. |
| p122, p123 | Gostaria muito, mas hoje não vai dar. | I'd really like to, but today won't work. | I'd love to, but I can't make it today. |
| p122, p123 | Bem que eu queria, mas hoje não vai dar. | I wish I could, but today won't work. | I wish I could, but I can't make it today. |
| p146, p153 | Gostaria muito, mas no sábado não vai dar. | (sem glosa em inglês) | acrescentar: I'd love to, but I can't make it on Saturday. |
| p122 | Você conseguiria me responder hoje? | Would you be able to answer me today? | Would you be able to get back to me today? |
| p122 | Consegue me responder hoje? Se não der, me avisa. | Can you answer me today? If it doesn't work out, tell me. | Can you get back to me today? If you can't, just let me know. |
| p117 | Depois a gente combina. | We'll sort it out later. | We'll figure it out later. |

Atualize também as figuras que mostram essas glosas (fluxograma p118, "três versões" p123, cartões de diminutivos p120) e os gabaritos correspondentes.

### 4.5 Apresentação dos personagens (P3)

Os textos alternativos citam "Daniel", e o livro nunca o apresenta. Em "How to use this book", após "American, British, Australian and Canadian English are all in view…" (p5), acrescentar:
> "The illustrations follow Daniel, an English-speaking learner, and his Brazilian friend Marina."

---

## 5. FIGURAS COMPOSTAS EM CÓDIGO (R3) — correções

Regra global para **todas** as figuras e cartões: `hyphens: none; overflow-wrap: normal;`. Nenhuma palavra portuguesa partida dentro de figura, balão, cartão ou célula. Hoje há "es-pera", "espe-rar", "espera-mos" (p106) e "syl-lable" (p63).

### 5.1 Chat × texto completo (p106) — P1

**Problema:** a coluna "Written formally" é um e-mail "To: João / Subject: hoje à tarde" que pergunta "Olá, onde está o João?", ou seja, um e-mail para João perguntando onde está João. Além disso, falas de diálogo não soam como e-mail.

**Nova figura:**
- Coluna esquerda, título **"Said to a friend"** (chat genérico, sem marca), balões alternados:
  1. **Oi, cadê o João?** — Hi, where's João?
  2. **Ele tá lá fora. Vamo esperar?** — He's outside. Should we wait?
  3. **Tá, então a gente espera.** — OK, so we'll wait.
- Coluna direita, título **"The same lines in full"**, sem cabeçalho de e-mail, em bloco de texto simples com fio lateral:
  1. **Olá, onde está o João?** — Hello, where is João?
  2. **Ele está lá fora. Vamos esperar?** — He is outside. Should we wait?
  3. **Está bem, então nós esperamos.** — All right, then we will wait.
- Legenda: "The same lines, said to a friend and written out in full."
- Opcional: abaixo da figura, um mini e-mail real de duas linhas, que ilustra registro e não diálogo:
  > **Assunto:** Reunião de hoje
  > **Olá, Ana. O João está a caminho e chega em dez minutos. Podemos esperar por ele?**
  > (Subject: Today's meeting — Hi, Ana. João is on his way and will arrive in ten minutes. Can we wait for him?)
  
  Rótulos de e-mail em português ("Assunto"), nada de "To/Subject". Se incluir, entra na lista de revisão nativa.
- Alt: "Three chat bubbles in informal Portuguese beside the same three lines written in full."

### 5.2 Teste do papel (p49) — P2

Refazer o SVG com a **mesma tira vertical pendurada diante da boca** nos três quadros:
1. a tira parada;
2. "pin": a tira inclinada para frente, com traços de movimento;
3. "pato": a tira parada.

Remover o triângulo "bico" do quadro 1. Recortar o espaço vazio entre os quadros e a legenda.

### 5.3 Ser/estar/ficar (p80) — P2

- Remover a legenda duplicada. Fica uma só:
  > "Where a place is, or how far it is: ser or ficar. Where a person is right now: estar. Permanent versus temporary does not decide it. Blue tag: ser · green: estar · mustard: ficar."
- Acrescentar chips de áudio nos dois cartões sem faixa (*A reunião é na sala 3* e *A porta ficou aberta*), ou retirar os chips de todos. A grade deve ser uniforme.
- Trocar os ícones de *Ela é médica* e *Estou cansado* (§9.4, I-11 e I-12).

### 5.4 Cartões de falsos amigos (p35–36) — textos novos

A notação atual "≠ not 'to pretend'" é dupla negação. Em *realizar*, a armadilha mostrada é "to notice", mas a palavra inglesa que engana é "to realize". Novo padrão de cartão, em 4 linhas:
1. palavra portuguesa;
2. "✗ [palavra inglesa que engana]", riscada em coral;
3. "✓ [significado real]", em verde;
4. "[Sentido inglês que você queria] → [palavra portuguesa certa]".

| Palavra | Linha ✗ | Linha ✓ | Linha final |
|---|---|---|---|
| pretender | ✗ to pretend | ✓ to intend | to pretend → fingir |
| puxar | ✗ to push | ✓ to pull | to push → empurrar |
| assistir | ✗ to assist | ✓ to watch | to assist → ajudar |
| livraria | ✗ library | ✓ bookstore | library → biblioteca |
| atualmente | ✗ actually | ✓ currently | actually → na verdade |
| eventualmente | ✗ eventually | ✓ occasionally | eventually → por fim |
| realizar | ✗ to realize (notice) | ✓ to carry out | to realize → perceber |
| parentes | ✗ parents | ✓ relatives | parents → pais |
| oficina | ✗ office | ✓ workshop, garage | office → escritório |
| particular | ✗ particular (usually) | ✓ private | specific → específico |

Legenda: "Ten false friends. The English look-alike is crossed out; the real meaning is in green; the last line gives the word you actually wanted."

Layout: reequilibrar para 10 cartões em 5 linhas sem moldura vazia no pé da p35. Ou dividir 6 + 4 com o título "(continued)" na segunda página.

### 5.5 Grade de pares (p53–54) — P2

- Eliminar a linha vazia no fim da grade da p53.
- Unificar o tratamento de pôde/pode e de lá (círculos tipográficos coral). Se trocar *lá* por ícone (I-16), use ícone também para os outros e mantenha só pôde/pode tipográficos.
- Rótulos de contraste: manter.

### 5.6 Chips de áudio e citações (P2)

- **Chips:** colocar **depois** da pontuação, nunca entre a palavra e a vírgula. Ex.: "PAH-too, 🎧A3.01 against bato…" vira "pato, duck, [ˈpatu], PAH-too 🎧A3.01, against…"; preferir chip no fim do item. CSS: `margin-left: .25em; margin-right: 0; white-space: nowrap`. Conferir as p48, 50, 51, 64–69, 134, 159 e 160.
- **Citações:** hoje são números soltos em azul na linha de base ("Latin 4."). Passar a `<sup>`, em 0,7 em, ainda linkados. Atualizar a frase da p7 (§4.3).

### 5.7 Fluxograma de recusa (p118) — P2

Atualizar o nó "Ask once" com a frase nova (§4.1). Conferir que nenhuma palavra quebra dentro das caixas.

---

## 6. DIAGRAMAÇÃO — páginas a corrigir

| Pág. | Problema | Correção |
|---|---|---|
| p46, p130, p142 | Página só com o chip de áudio (transbordo da abertura) | Na página de abertura, colocar o chip **dentro** da caixa "After this chapter you can" (última linha). Reduzir a ilustração da abertura para no máximo 52% da altura útil quando a caixa tiver ≥ 4 objetivos. Caps. 8 e 9: a nova arte em paisagem resolve (§9) |
| p96 | 2 linhas ("On the way back…") | Permitir que "Come back to this chapter" suba para a p95: `break-inside: avoid` só no bloco, sem `break-before` |
| p138 | Só a questão 10 do autoteste | Reduzir o espaço do autoteste ou permitir quebra antes da questão 9, para que a página não fique com uma questão só |
| p111 | Listening check sozinho (39%) | Juntar ao fim do autoteste (p110) ou ao gabarito |
| p175 | 2 linhas do último item das Sources | Ajustar o espaçamento da lista de fontes (`line-height` 1,25; `margin` menor entre itens) para fechar na p174 |
| p35/p36 | Moldura dos cartões vazia no pé | §5.4 |
| p53 | Linha vazia na grade | §5.5 |
| p93, p126 | Autoteste partido com página meio vazia | Aceitável. Se o reflow permitir, juntar |
| p2 (folha de rosto) | Página só com título | Opcional: vinheta recortada da capa (xícaras e caderno), 55 mm, sem gerar arte nova |

Meta: nenhuma página de miolo com < 35% de uso, exceto as finais de capítulo com o bloco "Come back".

---

## 7. ACESSIBILIDADE (P1)

1. **Idioma dos trechos em português.** Hoje o único /Lang do arquivo é o en-US do documento. Envolver toda palavra ou frase portuguesa em `<span lang="pt-BR">`: corpo, tabelas, cartões, balões, legendas, chips de figura. O IPA vai em `<span lang="und-fonipa">`. Isso precisa aparecer na árvore de tags (verificar com pikepdf: elementos `/Span` com `/Lang (pt-BR)`).
2. **Alt texts a atualizar:**
   - abertura do cap. 2: "Daniel pushes a bookstore door labeled PUXE (pull) while the assistant mimes pulling it toward her." Só depois de compor PUXE sobre a placa;
   - quadro 4 da padaria: descrever a nova imagem (§9.3);
   - aberturas dos caps. 6, 8 e 9 (novas);
   - os ícones trocados (§9.4);
   - a figura chat × texto completo (§5.1).
3. **Capa:** o alt deve incluir o título e o subtítulo, além da cena.

---

## 8. ÁUDIO — ampliar a cobertura no registro falado (P2)

Os caps. 6 e 7 são onde o áudio mais importa, e são os que têm menos faixas (A6: 10; A7: 5). Acrescente faixas, renumerando em ordem de leitura e atualizando `audio-code-map.csv`, os chips de capítulo e o roteiro:

- **Cap. 6:**
  - tabela das formas curtas: tô, pra, pro, né, cadê, vamo, a gente — uma faixa cada, com a forma do livro e a falada na mesma faixa;
  - marcadores: aí, então, tipo, olha;
  - frases: *Eu tô em casa hoje*, *Ela tá no trabalho*, *Cadê a chave?*, *Vamo embora?*, *Olha, o táxi tá atrasado*, *Então a gente vai de ônibus*, *Ele quer, tipo, dois ingressos*, *Cadê meu guarda-chuva? Sei lá*, *Me empresta dez reais?*, *Eu vi ele*, *Vi ontem*, *É caro, né?*, *Foi tipo uma surpresa*, *Cê vai?*;
  - os seis diálogos "spoken" e "book" (duas faixas).
- **Cap. 7:**
  - *Vou ver e te aviso*, *Vou ver se dá*, *Depois a gente combina*;
  - a frase de confirmação nova;
  - *Sem problema, se não der, tudo bem*;
  - os 4 diminutivos;
  - as falas das "três versões" (6 falas);
  - *Passe lá em casa mais tarde!*
- **Cap. 9:** todas as frentes e versos de cartões que estão em português.

Velocidades: frases em lento e natural; diálogos em natural. Vozes: pelo menos 2 locutores por diálogo (homem e mulher). Gravar só depois do texto final.

---

## 9. IMAGENS — gerar com o Codex CLI (imagegen)

### 9.1 Como gerar

- Use a ferramenta de geração de imagem disponível no Codex CLI (imagegen / image_gen, modelo da família gpt-image). Se a sua versão expõe outra sintaxe, adapte a chamada. **O conteúdo dos prompts abaixo é o que importa.**
- **Cenas (R1):** tamanho 1536×1024 (paisagem), qualidade alta, PNG. Depois recorte para 4:3 (1365×1024, centro ajustado ao sujeito) e exporte JPEG q≈85, sRGB. Destino: `illustrations/scenes/`.
- **Ícones (R2):** 1024×1024, **fundo transparente** (PNG com alfa). Se a ferramenta não oferecer transparência, gere em branco puro e remova o fundo (ex.: `rembg`), inspecionando as bordas a 300%. Destino: `illustrations/icons/`, com export final de 600×600 px.
- **Referências visuais:** se a ferramenta aceitar imagens de referência (edição ou entrada de imagem), anexe:
  - para cenas: `img00-cover…png` (estilo) e as aberturas dos caps. 4 e 5 (Daniel e Marina);
  - para os quadros da padaria: os quadros 1–3 atuais;
  - para ícones: 3 ícones do banco Corgly já usados no livro (ex.: o pato de *pato*, o relógio de *atualmente*, o aluno de *aluno*).
  
  Se não aceitar, confie na descrição textual.
- **Até 4 tentativas por imagem.** Se falhar, simplifique a composição.
- **Proveniência:** para cada arquivo aprovado, registrar em `provenance.json`:
  ```
  id, file, register, source:"codex-imagegen", model, prompt (texto integral), reference_images, size, date, edits (crop, upscale, bg removal), qa_notes, alt
  ```
  Atualizar `images-plan.md`.

**QA obrigatório de cada imagem** (reprovar se falhar em qualquer item):
1. Zero letras, números, pseudo-texto, logotipos ou bandeiras, inclusive em livros, placas, telas, toldos, xícaras, sacolas e mostradores. **Inspecionar a 200%.**
2. Mãos com cinco dedos; olhos, membros e posturas plausíveis; objetos fisicamente coerentes.
3. Personagens iguais à descrição da §1: roupa, cabelo, tom de pele, proporções.
4. Estilo igual ao das aberturas existentes (guache editorial) ou ao dos ícones do banco (3D suave).
5. Plausibilidade brasileira, sem estereótipos.
6. Área livre onde haverá texto composto por cima.
7. Uma única ocorrência de cada personagem por cena.

### 9.2 Prefixos de estilo (colar no início de cada prompt)

**PREFIXO R1 (cenas):**
```
STYLE: editorial gouache illustration, matching the reference book cover: flat painterly shapes, soft visible brush texture, no black outlines, gentle shadows, warm late-afternoon or morning light. Palette leaning on deep teal (#174B66), coral (#DC705E), mustard (#E3B341), sage green and warm cream (#FAF8F3), with natural warm skin tones. Everyday urban Brazil: low-rise buildings with balconies, laundry on railings, street trees, tiled floors. Simplified, friendly adult faces. Anatomically correct hands with five fingers.
CHARACTERS (only if the scene calls for them, each appearing exactly once):
- DANIEL: man about 30, light olive skin, short dark hair combed to the side, clean-shaven, light-blue short-sleeve polo shirt with three buttons, gray trousers, brown belt, brown shoes.
- MARINA: woman about 30, dark brown hair in a low bun, small gold hoop earrings, cream short-sleeve collared button blouse, olive-green trousers.
STRICT: absolutely no text, letters, numbers, logos, brand marks, flags or watermarks anywhere. All signs, book covers, screens, labels, menus, cups, bags and boards are completely blank. No children in the foreground. No real or famous people.
```

**PREFIXO R2 (ícones):**
```
STYLE: a single object icon in soft clay-like 3D render, matching the reference icon set: rounded forms, slightly toy-like proportions, gentle studio lighting from the upper left, a soft subtle contact shadow, centered, three-quarter view, the object filling about 70% of the frame, isolated on a fully transparent background (if transparency is unavailable: flat pure white #FFFFFF background, no gradient). Colors harmonized with deep teal, coral, mustard and cream accents.
STRICT: no text, no letters, no numbers (clock and watch faces have plain tick marks only), no logos, no flags, no background scenery, no frame, no drop-shadow box.
```

### 9.3 Cenas (R1) — prompts completos

---

**S-01 · Substituir a abertura do cap. 2 (p27) — P1**
Arquivo: `illustrations/scenes/ch02-opener-bookstore-door.png`. Aspecto final 4:3.
```
[PREFIXO R1]
Scene: the glass entrance door of a small neighborhood bookstore in Brazil, seen from the sidewalk at eye level. Inside, wooden shelves full of books whose spines and covers are plain solid colors with no markings at all. Marina, as the shop assistant, stands just inside, smiling and miming "pull" by drawing one hand toward her body. Daniel stands outside on the sidewalk, pressing his flat palm against the glass, trying to push the door open. On the door at chest height hangs one large, clean, rectangular cream-colored sign, perfectly blank, facing the viewer squarely, with clear empty space and no perspective distortion so a word can be placed on it later. A potted plant beside the door. Warm late-afternoon light and leaf shadows on the sidewalk. Do not show any shop awning or storefront lettering.
```
Pós-produção: compor **"PUXE"** sobre a placa em HTML/SVG (Fig UI Bold, `#174B66`, centralizado, ocupando ~60% da largura da placa). Remover o rótulo solto "PUXE pull" que hoje aparece abaixo da imagem; a glosa "pull" pode ir na legenda: "The sign says PUXE: pull." Alt: §7.

---

**S-02 · Nova abertura do cap. 6 (p97), distinta do quadro 1 — P1**
Arquivo: `illustrations/scenes/ch06-opener-padaria-street.png`
```
[PREFIXO R1]
Scene: early morning on a Brazilian street corner. The exterior of a neighborhood padaria (bakery) with a striped coral-and-cream awning that has no lettering. Through the wide open front, a glass display case with golden cheese-bread balls and a counter with people having coffee are visible. On the sidewalk in front, Daniel and Marina are chatting with easy gestures, Marina mid-sentence and laughing, Daniel leaning in to listen. A neighbor walks past with a paper bag of bread rolls (blank bag). Low-rise buildings with balconies above, a street tree, soft morning light, long shadows.
```
O quadro 1 da padaria fica só na p104. Alt: "Morning outside a neighborhood bakery: Daniel listens as Marina talks fast and laughs."

---

**S-03 · Quadro 4 da padaria (p105) — P1**
Arquivo: `illustrations/scenes/ch06-bakery-panel-4.png`. Anexar os quadros 1–3 como referência.
```
[PREFIXO R1]
Scene: the SAME bakery counter as the reference panels: pastel wall blocks in peach, rose and teal behind the counter; a glass display case of cheese-bread balls and small savory pastries on the left; a wicker basket of crusty French bread rolls on the counter; a flat black griddle set into the counter. The friendly Black Brazilian attendant, about 45, in a white baker's cap, white T-shirt and cream apron, stands behind the counter and points with an open hand at the griddle, explaining. On the griddle, one elongated French bread roll is split lengthwise and toasting cut side down, with a little melted butter glistening. Daniel stands on the customer side, leaning slightly forward with interest, a small coffee cup on a saucer in front of him. Medium shot, same camera height as the reference panels, clear empty space in the upper third of the frame for a speech bubble.
```
Balão em HTML: "**É pão com manteiga, tostado na chapa.** It's bread with butter, toasted on the griddle." com chip. Alt: "The attendant points to a buttered roll toasting on the griddle while Daniel listens."

---

**S-04 · Nova abertura do cap. 8 (p129), no estilo guache — P1**
Arquivo: `illustrations/scenes/ch08-opener-retune.png`
```
[PREFIXO R1]
Scene: a close, warm interior view of a wooden desk by a window. A hand (adult, natural skin tone, five fingers) turns the round tuning knob of a vintage wooden radio whose dial has only plain tick marks and no numbers. Next to the radio, two short stacks of books with blank covers: one stack coral, one stack teal, suggesting two languages; a cream notebook lies open with blank pages. Gentle morning light, painterly texture consistent with the other chapter openers. Landscape composition.
```
Alt: "A hand tunes an old radio between two stacks of books: retuning Spanish habits for Portuguese."

---

**S-05 · Nova abertura do cap. 9 (p141), no estilo guache — P1**
Arquivo: `illustrations/scenes/ch09-opener-study-desk.png`
```
[PREFIXO R1]
Scene: top-down view of a warm wooden study desk, painted in gouache. A small neat stack of blank index cards, two of them turned over; a paper wall-style calendar sheet with an empty grid and three days marked only by small hand-drawn mustard circles (no numbers anywhere); over-ear headphones; a generic smartphone lying face down; a yellow pencil; a cup of black coffee. Soft morning light from the left, painterly texture consistent with the other chapter openers. Landscape composition.
```
Alt: "A study desk with flashcards, a calendar with a few days circled, headphones and coffee."

---

**S-06 · Cena "Passe lá em casa mais tarde!" (cap. 7, seção "Drop by later", p119) — P2 (nova)**
Arquivo: `illustrations/scenes/ch07-drop-by-later.png`. No layout: 70% da largura da coluna, cantos arredondados, com legenda.
```
[PREFIXO R1]
Scene: the front door of a Brazilian apartment, seen from the hallway. A friendly middle-aged host holding a dish towel has the door half open and smiles warmly but a little hurriedly; behind the host, a busy kitchen with steaming pots on the stove and family members moving about. Daniel stands in the hallway holding a small wrapped gift box with a plain ribbon, smiling and nodding as he realizes it is not a good moment. Warm indoor light spilling into the cooler hallway.
```
Legenda composta: "*Passe lá em casa mais tarde!* — Drop by my place later! The timing says: not now." Alt: "A host smiles at the door of a busy home while Daniel, holding a gift, understands it is a bad moment."

---

**S-07 · Abertura do cap. 1 (p13) — P2 (substituição opcional)**
Arquivo: `illustrations/scenes/ch01-opener-page-vs-chat.png`
```
[PREFIXO R1]
Split composition in one image with a soft vertical seam of light between the halves. LEFT HALF: Daniel alone in a bright, quiet museum gallery, relaxed and confident, reading a large wall label that is completely blank, beside a framed abstract painting in teal and coral. RIGHT HALF: the same Daniel, shown only once on this side, at a busy Brazilian bus stop on a tree-lined street; two local Brazilians he does not know (an older woman with short gray hair and a young man in a yellow T-shirt) talk fast and laugh with each other; Daniel holds a small notebook and looks a little lost. A city bus approaches with a blank destination sign. Daniel appears exactly twice in the whole image, once per half, and no other person resembles him or Marina.
```
Alt: "Daniel reads a museum label with ease on one side, and looks lost in a fast conversation at a Brazilian bus stop on the other."

---

**S-08 · Cap. 9, "The other person" (p149) — P3 (opcional)**
Arquivo: `illustrations/scenes/ch09-tutor-feedback.png`
```
[PREFIXO R1]
Scene: Daniel and Marina sitting at a small café table with two coffee cups and a short stack of blank index cards between them. Daniel is speaking; Marina gently repeats a sentence back to him with an encouraging open-hand gesture, smiling, as a friendly tutor would. Relaxed, warm afternoon light.
```
Legenda: "Ask a partner to say the sentence back correctly, without a lecture." Alt correspondente.

### 9.4 Ícones (R2) — prompts completos

Cada ícone substitui um ícone errado, um monograma provisório ou um ícone repetido. Use o PREFIXO R2 e depois o texto abaixo.

| ID | Onde | Substitui | Prompt (após o PREFIXO R2) | Alt |
|---|---|---|---|---|
| I-01 | p38 *resumir* | monograma "êx" (que nem corresponde a *resumir*) | `a single sheet of paper covered with many thin gray lines, with one short highlighted block of three lines in mustard, and a small mustard highlighter pen lying across the corner` | A long page with a short highlighted summary, for resumir, to summarize. |
| I-02 | p38 *sensível* | monograma "sê" | `a small potted mimosa sensitive plant, a fingertip gently touching one sprig whose tiny leaflets are folding closed` | A sensitive plant folding its leaves at a touch, for sensível, sensitive. |
| I-03 | p38 *recordar* | monograma "rec" | `an open small photo album with two blank instant photos with white borders and a pressed flower between the pages` | An open photo album of memories, for recordar, to remember. |
| I-04 | p38 *esquisito* | monograma "esq" | `a whimsical oddly shaped teapot with a spiral spout, mismatched short legs and a lid that is far too small, in teal and coral` | An odd teapot, for esquisito, strange. |
| I-05 | p38 *educado* | monograma "edu" | `a small friendly 3D figure of an adult man in a cardigan holding a door open with a slight polite bow and an open-hand welcoming gesture, matching the style of the reference student figure` | A man politely holding a door open, for educado, polite. |
| I-06 | p38 *costume* | **ícone errado (fantasia)** | `a small wooden tray with a morning routine: a white mug of coffee, a toothbrush in a cup, and a round alarm clock with a plain dial and no numbers, neatly arranged` | A morning routine of coffee, toothbrush and alarm clock, for costume, a habit. |
| I-07 | p88 *a cama* | monograma "a" | `a single bed with a wooden headboard, a white pillow and a folded teal blanket` | A bed, for a cama. |
| I-08 | p54 *sede* (thirst) | xícara de café | `a clear glass of cold water with visible droplets of condensation on the outside` | A glass of water, for sede, thirst. |
| I-09 | p54 *mau* | luva cinza | `a hand making a thumbs-down gesture, natural warm skin tone` | A thumbs-down, for mau, bad. |
| I-10 | p120 *é rapidinho* | **tempestade** | `a round mustard-colored stopwatch with a plain dial with tick marks only and no numbers, with three short motion lines trailing to the left to suggest speed` | A stopwatch with speed lines, for é rapidinho, it'll only take a sec. |
| I-11 | p80 *Ela é médica* | médico homem | `a small friendly 3D figure of an adult woman doctor with dark hair in a bun, white coat and a stethoscope around her neck, matching the style of the reference student figure` | A woman doctor, for Ela é médica. |
| I-12 | p80 *Estou cansado* | pessoa coçando a cabeça | `a small friendly 3D figure of an adult man yawning with half-closed eyes and slumped shoulders, one hand covering his mouth, matching the style of the reference student figure` | A tired man yawning, for Estou cansado. |
| I-13 | p35 *pretender* | calendário repetido | `a small teal suitcase with a folded blank boarding pass tucked under its handle` | A suitcase with a boarding pass, for pretender, to intend (to travel). |
| I-14 | p35 *eventualmente* | calendário repetido | `a small wall calendar sheet with an empty grid and only two tiny coral dots far apart, no numbers or letters` | A calendar with two days far apart, for eventualmente, occasionally. |
| I-15 | p53 *bato* | porta repetida | `a fist knocking on a wooden door panel, with two small curved motion arcs near the knuckles` | A fist knocking on a door, for bato, I hit. |
| I-16 | p54 *lá* | círculo "á" (opcional) | `a hand pointing toward a small house on a distant green hill` | A hand pointing far away, for lá, there. |
| I-17 | p35 *livraria* | objeto ambíguo | `a small cozy bookstore storefront with a wide window showing stacked books with plain solid-color covers, no sign and no lettering` | A small bookstore, for livraria. |
| I-18 | p80 e p88 *o mapa* / *Onde fica a clínica?* | mapa claro demais | `a folded paper map in cream and sage green with a single coral location pin standing on it` | A folded map with a pin, for o mapa / Onde fica a clínica? |

**Harmonização de todo o conjunto R2** (inclusive os ícones do banco que ficam):
- remover fundos quadrados cinza ou brancos ainda visíveis (p35 puxar e livraria; p53 pato, porta, cola, gola; p63 caro e carro);
- devolver a cor ao ícone do carro (p63);
- mesma escala visual (objeto ~70% do ladrilho), mesma sombra CSS e nenhuma sombra embutida;
- nenhum ícone repetido em dois cartões do mesmo conjunto;
- exportar a 600×600 px.

### 9.5 Retoque da capa (P2)

A xícara do homem tem uma marca de batom rosa na borda.
- **Se a ferramenta permitir edição com máscara:** mascarar só a borda dessa xícara e usar o prompt:
  ```
  Repaint only the masked area: the rim of the white coffee cup, clean and plain white, matching the gouache texture and lighting of the surrounding painting. No marks, no lipstick, no text.
  ```
- **Se não permitir:** retoque manual (clonagem) no arquivo-fonte da capa em alta resolução.
- Não alterar mais nada da capa.

### 9.6 Integração

- Aberturas: todas em 4:3 e com a mesma altura na página (§6).
- Atualizar alt texts (§7), legendas, `images-plan.md` e `provenance.json`.
- Conferir no PDF, a 200%: nenhuma letra gerada, personagens consistentes e PUXE alinhado à placa.

---

## 10. REFERÊNCIAS (P2)

62 das 76 entradas não têm autor nem ano. Completar no formato "Autor(es) (ano). Título. Veículo, volume(número), páginas. URL/DOI". **Confirmar cada dado no original antes de imprimir.** Referências conhecidas, para conferir e usar:

- [2] Cepeda, N. J., Vul, E., Rohrer, D., Wixted, J. T., & Pashler, H. (2008). Spacing effects in learning: A temporal ridgeline of optimal retention. *Psychological Science*, 19(11), 1095–1102.
- [7] Rowland, C. A. (2014). The effect of testing versus restudy on retention: A meta-analytic review of the testing effect. *Psychological Bulletin*, 140(6), 1432–1463.
- [19] Schmitt, N., Jiang, X., & Grabe, W. (2011). The percentage of words known in a text and reading comprehension. *The Modern Language Journal*, 95(1), 26–43.
- [23] Conklin, K., & Schmitt, N. (2008). Formulaic sequences: Are they processed more quickly than nonformulaic language by native and nonnative speakers? *Applied Linguistics*, 29(1), 72–89.
- [34] Munro, M. J., & Derwing, T. M. (1995). Foreign accent, comprehensibility, and intelligibility in the speech of second language learners. *Language Learning*, 45(1), 73–97.
- [40] Saito, K., & Plonsky, L. (2019). Effects of second language pronunciation teaching revisited: A proposed measurement framework and meta-analysis. *Language Learning*, 69(3), 652–708.
- [72] Brunmair, M., & Richter, T. (2019). Similarity matters: A meta-analysis of interleaved learning and its moderators. *Psychological Bulletin*, 145(11), 1029–1052.
- [73] Lyster, R., & Saito, K. (2010). Oral feedback in classroom SLA: A meta-analysis. *Studies in Second Language Acquisition*, 32(2), 265–302.
- [74] Li, S. (2010). The effectiveness of corrective feedback in SLA: A meta-analysis. *Language Learning*, 60(2), 309–365.
- [75] Lyster, R., Saito, K., & Sato, M. (2013). Oral corrective feedback in second language classrooms. *Language Teaching*, 46(1), 1–40.

Para as demais (dissertações, artigos brasileiros, dicionários):
- abrir a URL e copiar autor, ano e veículo da página;
- dicionários (Dicio, Priberam) recebem "acesso em [data]";
- se não conseguir confirmar, manter a entrada atual e registrar em E8. **Não invente autores.**

---

## 11. TESTES (rodar antes e depois; anexar a saída)

- **T-LEAK:** sem diferenciar maiúsculas, falhar se aparecer qualquer um destes padrões: `re-checked`, `re-opened`, `\bpending\b` (exceto a frase da p11 enquanto a revisão não ocorrer), `a definir`, `caminho`, `not in this PDF`, `\[isbn\]`, `\[name`, `todo`, `placeholder`.
- **T-REGRESSION:** falhar se reaparecer qualquer um destes:
  - "grilled cheese";
  - "O mapa antigo, or";
  - "a past that did not happen";
  - "lee-vah-REE";
  - "TAH-r-jee";
  - "Vou pretender";
  - "é um sim";
  - "the vowel of \"law\" held still";
  - "open o of \"law\"";
  - "A3.01–A3.T1";
  - "You hear: Um pão";
  - "To: João";
  - "square brackets, such as 1";
  - "Shall we";
  - "Pick the next item";
  - "[bẽ]".
- **T-AUDIO:** códigos em ordem de primeira menção por capítulo, sem lacunas nem duplicatas; faixas T separadas; todo código no mapa e no roteiro; **todo chip de capítulo é link para corgly.app** (URI presente); nenhum link com caminho provisório.
- **T-LANG:** a árvore de tags contém spans `/Lang (pt-BR)`. Contagem ≥ número de exemplos em português do livro. Amostra de 20 frases conferida.
- **T-HYPHEN-FIG:** nenhuma palavra hifenizada dentro de figuras, cartões e balões (busca por "-\n" no texto extraído das regiões de figura).
- **T-CHIP-PUNCT:** nenhum espaço antes de vírgula ou ponto adjacente a chip (regex `A\d\.\w+\s[,.;]`).
- **T-IMG-TEXT:** OCR (ex.: tesseract) em cada imagem raster. Falhar se detectar ≥ 2 caracteres alfabéticos com confiança > 60. Revisar manualmente os falsos positivos.
- **T-IMG-STYLE:** todas as aberturas em 4:3 e ≥ 1152 px de largura; nenhuma em retrato.
- **T-ICONS:** nenhum cartão com monograma de texto no lugar de ícone, exceto pôde/pode (decisão registrada); nenhum ícone repetido no mesmo conjunto; nenhum fundo não transparente visível (amostrar os cantos do ladrilho).
- **T-PAGES:** nenhuma página de miolo com < 35% de uso, exceto as finais de capítulo com o bloco "Come back".
- **T-ALT:** 100% das figuras com alt; os alts das figuras trocadas atualizados.
- **T-CITE:** citados = listados; numeração contínua; citações em sobrescrito.
- **T-PROVENANCE:** toda imagem nova em `provenance.json` com prompt integral.

## 12. ENTREGÁVEIS

- **E1** — Fontes corrigidas e PDF regenerado.
- **E2** — Relatório de mudanças: item → antes → depois → dependências → status.
- **E3** — Imagens novas (S-01…S-08, I-01…I-18, capa retocada) e as tentativas reprovadas numa pasta `_rejected/` com o motivo.
- **E4** — `provenance.json` e `images-plan.md` atualizados.
- **E5** — `audio-code-map.csv` e roteiro de gravação atualizados (novas faixas da §8 e a frase nova da §4.1).
- **E6** — Pacote de revisão humana atualizado.
- **E7** — Saída dos testes da §11 e folhas de contato do PDF final (todas as páginas a 100 dpi; figuras a 200 dpi).
- **E8** — Pendências do autor: URL e modo de acesso da corgly.app, nomes e credenciais dos revisores, ISBN (se houver), termos de uso da ferramenta de imagem, referências não confirmadas.

## 13. ORDEM DE EXECUÇÃO

1. Linha de base: testes da §11 no PDF atual.
2. Texto (§4) e figuras em código (§5).
3. Acessibilidade: `lang="pt-BR"` (§7).
4. Geração de imagens (§9): primeiro S-01, S-03, S-04, S-05 e I-06, I-10, I-11, I-08 (os errados); depois S-02, os monogramas I-01…I-07 e os demais; S-06…S-08 por último. Retoque da capa.
5. Integração das imagens e diagramação (§6).
6. Áudio: mapa e roteiro (§8).
7. Referências (§10).
8. Regenerar o PDF; testes; inspeção visual completa; correções.
9. Entregáveis.
10. Quando a URL e a revisão humana existirem: §3.1, §3.2, novo PDF, testes outra vez.

## 14. CHECKLIST FINAL

- [ ] "vai dar ou não vai dar?" em todos os 9 lugares; "pra" consistente
- [ ] Âncora "law" removida das p49 e p101
- [ ] p45 com a faixa certa; p111 sem a resposta no enunciado; p113 com o gabarito novo
- [ ] p7 com citação sobrescrita; todas as citações em sobrescrito
- [ ] Inglês americano idiomático nas glosas da §4.4
- [ ] Daniel e Marina apresentados em uma linha
- [ ] Chat × texto completo refeita, sem "To: João", sem hifenização
- [ ] Teste do papel com tira vertical nos 3 quadros
- [ ] p80 com uma legenda e chips uniformes
- [ ] Cartões de falsos amigos com o novo padrão ✗/✓/→
- [ ] Grade de pares sem linha vazia
- [ ] Chips depois da pontuação
- [ ] Abertura do cap. 2 sem pseudo-texto e com PUXE composto na placa
- [ ] Nova abertura do cap. 6; quadro 4 da padaria coerente
- [ ] Aberturas dos caps. 8 e 9 em guache, paisagem, ≥ 1152 px
- [ ] Ícones errados trocados (costume, rapidinho, médica, sede, mau, cansado)
- [ ] Monogramas trocados (resumir, sensível, recordar, esquisito, educado, a cama)
- [ ] Ícones sem fundo, sem repetição, carro colorido
- [ ] Capa sem batom
- [ ] Nenhuma página só com chip; p96, p138, p175 e p111 resolvidas
- [ ] `lang="pt-BR"` em todos os trechos portugueses
- [ ] Alt texts atualizados
- [ ] Mais faixas de áudio nos caps. 6, 7 e 9
- [ ] Referências completas (ou pendências registradas)
- [ ] Testes passando; inspeção visual registrada
- [ ] Bloqueios P0 (revisão humana, URL da corgly.app) resolvidos ou publicação marcada como bloqueada
