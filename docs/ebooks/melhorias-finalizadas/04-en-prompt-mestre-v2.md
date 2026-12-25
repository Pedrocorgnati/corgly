# PROMPT MESTRE DE CORREÇÃO v2 — *Brazilian Portuguese for English Speakers* (versão de 148 páginas)

> Copie tudo a partir daqui para a nova conversa (Codex ou Grok). Anexe ou deixe acessível:
> - o PDF atual (148 p.);
> - os arquivos-fonte (Markdown/HTML/CSS) e a pasta de ilustrações com `illustrations/_originals` e `provenance.json`;
> - `outline.md`, `research.md`, `images-plan.md`;
> - o roteiro de áudio (E10, se já existir);
> - **acesso de leitura à pasta `../corgly-desktop/public/`** (banco de imagens do app Corgly).

---

## 0. COMO VOCÊ DEVE TRABALHAR

Você é a equipe de revisão e de direção de arte deste eBook. Uma auditoria independente comparou esta versão com a anterior e levantou dois blocos de trabalho:
- **um bloco de limpeza e correção**, curto e mecânico;
- **um programa visual completo**, porque o livro está maçante: ~133 de 148 páginas só com texto e nenhuma ilustração no miolo.

Execute os dois blocos, verifique e entregue.

Regras invioláveis:

1. **Fonte de verdade.** Edite os arquivos-fonte (Markdown/HTML/CSS e o SVG das figuras) e regenere o PDF. Nunca edite só o PDF.
2. **NUNCA escreva notas de processo no texto do leitor.** Esta é a regra nova mais importante. A versão anterior imprimiu no livro frases como:
   - "not re-checked against the original for this edition";
   - "pending a Brazilian dictionary check";
   - "[Native review: …]";
   - "[USAR SOMENTE APÓS A REVISÃO]";
   - "Not a diagram of a mouth".
   
   Quando você não puder verificar algo:
   - reformule a afirmação para a versão mais fraca e verdadeira, sem número; ou
   - remova-a.
   
   Em seguida, registre a pendência **no relatório (E3/E8)**, nunca no livro. Placeholders `[…]` também não podem aparecer no PDF de lançamento.
3. **Não regrida o que foi corrigido.** A §2 lista o que já está certo; os testes da §8 vigiam esses itens.
4. **Toda mudança se propaga.** Ao alterar uma palavra, transcrição, código de faixa, número ou figura, atualize todas as ocorrências: texto, tabelas, figuras, autotestes, gabaritos, apêndice, `research.md`, `images-plan.md`, roteiro de áudio e `provenance.json`.
5. **Sem invenção.** Não invente fontes, números, URLs, dados da plataforma corgly.app, licenças nem aprovações humanas.
6. **Texto dentro de imagens é sempre composto em tipo**, em HTML/SVG por cima ou ao lado. Nunca é gerado pela IA de imagem. Imagens geradas não podem conter letras, números, logotipos nem bandeiras.
7. **Imagens com função.** Cada imagem precisa cumprir uma função: navegação/abertura, cena comunicativa, apoio a vocabulário, ou diagrama. Nenhuma imagem puramente decorativa no miolo.
8. **Relatório de status.** Marque cada item como *feito*, *feito — pendente de validação humana*, *não feito (justificativa)* ou *bloqueado (motivo)*.

---

## 1. CONTEXTO

- **Produto:** eBook em PDF, inglês, para adultos falantes de inglês que aprendem português brasileiro ("false beginners"). 140 × 210 mm, WeasyPrint 69, corpo em EB Garamond 11 pt, sans "Fig UI" (Liberation Sans renomeada) nas tabelas, Charis SIL no IPA. Autor: Pedro Corgnati.
- **Estrutura atual:**

  | Seção | Páginas |
  |---|---|
  | Capa | p1 |
  | Folha de rosto | p2 |
  | Copyright | p3 |
  | Contents | p4–5 |
  | How to use this book | p6–13 |
  | Cap. 1 | p14 |
  | Cap. 2 | p26 |
  | Cap. 3 | p41 |
  | Cap. 4 | p54 |
  | Cap. 5 | p68 |
  | Cap. 6 | p85 |
  | Cap. 7 | p97 |
  | Cap. 8 | p109 |
  | Cap. 9 | p118 |
  | Appendix | p130 |
  | Sources | p139 |
  | What to do next | p147–148 |

- **Áudio complementar:** na plataforma **corgly.app**. Cada item gravado tem um código ▶ (ex.: A3.04). Detalhes de acesso dependem do autor.
- **Executores:** Codex e Grok. Ambos geram imagens; o Codex também escreve SVG/HTML/CSS e scripts. Use cada um onde rende mais (§7.6).
- **Banco de imagens:** `../corgly-desktop/public/` (app Corgly, do próprio autor). Segundo `images-plan.md`, contém "vocabulary icons… unlabeled 3D cutouts on a black ground". O conteúdo real precisa ser inventariado (§7.5). **Somente leitura.**
- **Paleta medida no PDF** (manter):

  | Cor | Uso |
  |---|---|
  | `#FAF8F3` | papel |
  | `#174B66` | azul-petróleo, títulos e cabeçalhos |
  | `#258A77` | verde |
  | `#DC705E` | coral |
  | `#E3B341` | mostarda (fios de título) |
  | `#FBF3DC` | box de espanhol |
  | `#F8E8E4` | box "Where to spend your time" |
  | `#E6F3ED` | autoteste |
  | `#E8F1F5` | zebra de tabelas |

---

## 2. JÁ CORRIGIDO — NÃO REGREDIR

Estão certos na versão atual e devem continuar assim:
- *Um mapa antigo* (gabarito, cap. 5);
- *pão na chapa* = "buttered roll toasted on the griddle";
- IMG08 com *Onde fica* na coluna SER/FICAR;
- *Se eu tivesse tempo* como hipótese sobre o presente;
- *livraria* = lee-vrah-REE-ah;
- *tarde* = [ˈtahdʒi] TAH-jee, com nota regional;
- exemplo do Rio: *festa*/*mais*/*mesmo*;
- âncoras de ó/ô por variedade;
- "The English vowels closest to Portuguese ê and ô…";
- gênero -ma restrito aos de origem grega;
- conversor com -ência/-vel/-dade;
- *obrigada*; *Eu queria…*; *tá* = OK; *teve*; *assistir o filme* na fala;
- *Pretendo viajar em maio*; cartão do sábado ("mas no sábado não vai dar");
- descrição correta de Cepeda [F90]; método de revisão com Day 0 → 1 → 3 → 8 → 27;
- box "If your English is not North American";
- boilerplate de espanhol só nos caps. 1 e 8;
- links sem U+2011;
- *tom/dom/bom* = [tõ]/[dõ]/[bõ] TÕ/DÕ/BÕ, com nota de glide;
- "Listening checks" nos caps. 3, 4 e 6; capa a 1664 × 2496 px; Charis SIL no IPA.

---

## 3. P0 — LIMPEZA DE VAZAMENTOS E PLACEHOLDERS (fazer primeiro)

### 3.1 Notas de processo impressas (N-01)

Remova ou substitua **cada** ocorrência. Depois rode T-LEAK (§8), que deve retornar zero.

| Pág. | Original | Ação |
|---|---|---|
| p14 (seção "The vocabulary score is a bad plan for you") | "Published comparisons of word forms put Portuguese close to Spanish and to Italian. In the table this book checked, the English cell is empty [F9]. Where a score exists…" | Reescrever a seção inteira (§5.2) e retirar [F9] se não for mais citado |
| p15 (legenda IMG01) | "…The English cell in that table is empty. Not a measure of ease" | A figura será substituída (V-12) |
| p15 | "The exact percentages in the usual summary were not re-checked against the 1973 book for this edition, so they are not repeated here." | Apagar |
| p43 | "In one set of measurements the English gap is longer than the Brazilian one [F24]. The millisecond figures were not re-checked against the original for this edition, so they are not repeated here." | "Measurements show that this gap is much longer for English p, t and k than for Brazilian ones [F24]." Apagar a segunda frase. Se você abrir [F24] e confirmar os valores, pode restaurar os números |
| p57 | "In that study the learners often dropped the strong r. The exact rate was not re-checked…" | "In one study, English-speaking learners often dropped the strong r altogether [F25]." Apagar o resto |
| p58 | "The 'more than 10 years' figure was not re-checked against the original for this edition." | Apagar (a frase anterior, "after a long stay in Brazil [F27]", fica) |
| p60 | "The 'most' here is the book's description; [F28] was not re-opened to confirm that word." | Apagar. Na frase anterior, deixar [F28] só onde fala do debate sobre ritmo |
| p78 | "The original was not re-opened for this edition, so the book does not add a percentage." | Apagar |
| p78 | "[Native review: teve as a spoken past existential.]" | Apagar (vai para a lista de revisão nativa, E6) |
| p91 | "The exact shares are not quoted here." | Apagar |
| p27 (tabela do conversor, 3 células) | "The author's pattern, beside the [F11] tendencies" / "The author's pattern" ×2 | Apagar das células. Linhas sem código [F] já indicam ilustração do autor (regra declarada em "What to read") |
| p30 (tabela, *oficina* e *particular*), p32 (*particular*), p33 (*oficina*), p124 (gabarito cap. 9), p131 (apêndice ×2) | "The Brazilian sense is the author's, pending a Brazilian dictionary check" / "Author's Brazilian sense, pending…" | Verificar num dicionário brasileiro (Dicio, Michaelis ou Aulete): *oficina* = local de trabalho manual ou de conserto de veículos; *particular* = privado (escola particular). Citar como nova entrada [Fn] com URL conferida. Se não houver acesso à web: apagar a nota e não citar código |
| p59 (legenda da IMG07) | "…Not a diagram of a mouth" | Legenda nova (V-24) |
| p135 (legenda IMG14) | "Monosyllables tom and dom have no stress mark. Many speakers add a light w-glide on bom" | "Practice pairs for the puff, the mid vowels, and nasal against oral." |
| p137 (Survival phrases, linha "Só para eu me organizar") | "Pending a more spoken wording" | Apagar. A frase entra na lista de revisão nativa com a alternativa "Só pra eu me organizar: vai dar ou não?" |
| p148 | "This page does not promise a result." | Apagar |
| p122 | "In speech, for today, you will also hear Bem que eu queria, mas hoje não vai dar." | "If the invitation is for today, you will also hear: Bem que eu queria, mas hoje não vai dar." |
| p100 | "A direct sentence can still be ordinary. Pode me ajudar? between people who know each other is one of those lines." | "A direct question is not rude in itself: *Pode me ajudar?* is normal between people who know each other." |

### 3.2 Placeholders (N-02, N-04)

- **p3, página de copyright:**
  - Remover do PDF o bloco "[USAR SOMENTE APÓS A REVISÃO] The Portuguese examples… were reviewed by [name…]". Guardar em `pending/after-review-credit.md`.
  - "ISBN [ISBN]" → remover a linha se não houver ISBN; o autor informa (E8).
  - "Errata: [A DEFINIR]" → contato fornecido pelo autor. **Não use nenhum e-mail que não tenha sido fornecido para esse fim.**
  - "The right to use that image commercially: [A DEFINIR]" → substituir, quando o autor confirmar, por "Cover illustration generated for this book with [ferramenta]; used under that tool's terms." Até lá, a frase sai.
  - "Recorded by native speakers of Brazilian Portuguese, [A DEFINIR]. Access: [A DEFINIR]." → "Companion audio recorded by native speakers of Brazilian Portuguese, available at corgly.app." Os detalhes de acesso só entram quando confirmados.
  - Acrescentar aos créditos de fonte: "DejaVu Sans (audio symbol), Bitstream Vera/DejaVu license" (N-18).
- **"Access: [A DEFINIR]"** nas linhas de áudio de cada capítulo (p11, 14, 17, 26, 41, 54, 68, 85, 97, 109, 118, 135, 136, 148) → remover "Access: …"; o acesso é explicado uma vez, em "Examples, respelling and audio" (p11).
- **`corgly.app/[caminho-a-definir]`** (p5, p136; link vivo para `https://corgly.app/caminho-a-definir`) → URL real fornecida pelo autor. Sem URL real: **publicação bloqueada** (registre em E8). Não publique link para endereço inexistente.
- **p5** é uma página órfã com uma linha (o rodapé do sumário transbordou). Mover "Companion audio: …" para dentro da p4 (ou eliminar) e reduzir o espaçamento do sumário para caber numa página.

---

## 4. METADADOS E TÉCNICA (N-03)

1. `<title>` / metadado Title: **"Brazilian Portuguese for English Speakers: A Strategy Guide for False Beginners"**. Hoje está "Livro restaurado".
2. Idioma principal: `<html lang="en">` → /Lang **en-US**. Hoje está pt-BR, o que faz o leitor de tela ler inglês com voz portuguesa. Todo trecho em português recebe `lang="pt-BR"`; todo IPA, `lang="und-fonipa"`.
3. Metadados: Author = Pedro Corgnati; Subject = uma frase; Keywords; `dcterms.created`/`modified`.
4. **PDF marcado:** gerar com a opção de tags/PDF-UA da versão instalada do WeasyPrint (confirme na documentação, ex.: `--pdf-variant pdf/ua-1`). `alt` em todas as imagens (§7.7 traz o texto de cada uma); aberturas puramente atmosféricas podem ter `alt=""` só se a cena não carregar conteúdo. As deste livro carregam: descrever.
5. **Figuras tipográficas em SVG/HTML inline, não PNG.** Converter IMG01–IMG14 (as que ficarem) para SVG ou HTML inline, com texto real, selecionável e com corpo mínimo de 8 pt na escala impressa. Rasters ficam só para R1 (cenas) e R2 (objetos).
6. Tamanho do PDF final: meta ≤ 25 MB. Cenas em JPEG q≈82, sRGB, ~300 ppi no tamanho de página. Objetos em PNG com transparência. Diagramas em SVG.

---

## 5. CONTEÚDO REMANESCENTE

### 5.1 Regressão em *bem* (N-05)
- p45: "bem [bẽ], well, BẼ ▶ A3.20" → **bem [bẽj̃], well, BẼY**. A nota de glide vale só para *bom* (-om); *bem* tem glide palatal estável. Conferir p36 ("TOO-doo BẼY", já certo), gabaritos, apêndice e roteiro.

### 5.2 Cap. 1 — reescrever a seção do "vocabulary score" (N-07)
Título novo: **"Close on the page, far in conversation"**. Texto sugerido, que dispensa [F9]:
> "Portuguese, Spanish and Italian all grew out of Latin, so their word forms often look alike, and a Spanish speaker can guess a great deal of written Portuguese. English is a Germanic language that borrowed heavily from French and Latin [F10]. Its overlap with Portuguese is real but uneven: strong in learned, written words, weak in the short words that conversation runs on. That is why 'Portuguese is easy because it is like Spanish' is a bad plan for you: you cannot lean on look-alikes the way a Spanish speaker can."

Retirar [F9] da lista de fontes se não for mais citado (também no box de espanhol da p21, que cita [F9]: trocar por "Portuguese and Spanish look alike on the page" sem código). A IMG01 sai e entra o diagrama V-12.

### 5.3 Respellings de vogais átonas (N-11)
A regra está na p18: "Mark ê or ô in an unstressed syllable only when that closed quality is the point (vô-SÊ, ah-VÔ). Otherwise use a plain letter." Aplicar em todas as ocorrências:
- prê-tẽ-DÊ → **pre-tẽ-DÊ**;
- ê-vẽ-too-aw-MẼ-chee → **e-vẽ-too-aw-MẼ-chee**;
- hê-ah-lee-ZAH → **he-ah-lee-ZAH**;
- revisar também gôs-tah-REE-ah, poo-dê-REE-ah, kah-fê-ZĨ-nyoo.

Rodar T-IPA.

### 5.4 IPA (N-14)
- `.ipa { font-size: 0.9em; }`. Hoje o Charis aparece maior que o EB Garamond.
- Acrescentar ao glossário "Six words this book uses" (p13) um bloco **"Symbols in brackets"** com uma linha para cada: ɐ (the short, central a; ɐ̃ is nasal ã), ɾ (tap), h (strong r), ʒ (as in measure), dʒ / tʃ (j / ch), ɛ / e, ɔ / o, ˈ (stress mark), w̃ / j̃ (nasal glides).

### 5.5 Listening check do cap. 6 (N-15)
Criar faixa de teste própria (ex.: **A6.T1**), com outro pedido gravado (ex.: "Um pão de queijo e um café com leite, por favor"). Pergunta: "What does the customer order?" Gabarito: "A cheese bread roll (pão de queijo) and a coffee with milk." Validar com nativo.

### 5.6 Fontes (N-19) — pendências da v1
- Wikipedia → fontes primárias ou de referência:
  - [F10] → Finkenstaedt & Wolff (1973), *Ordered Profusion*, citado de forma qualitativa;
  - [F20] → Barbosa & Albano (2004), "Brazilian Portuguese", *JIPA* 34(2);
  - [F50] → Selinker (1972), "Interlanguage", *IRAL* 10.
  
  Confira cada referência antes de citar.
- [F64]: trabalho de graduação com corpus escrito → manter com a ressalva atual, uma vez, ou substituir por estudo de fala verificado.
- [F81]: o artigo é sobre ensino de **espanhol**. Confirme que trata de brasileiros; se não, rebaixe a afirmação ("Brazilian Portuguese uses the diminutive for warmth as well as size") sem código.
- [F12] (site de português europeu): deixar só nas linhas ortográficas e remover a frase "The spelling rows that cite [F12] come from a European Portuguese site; the patterns hold for Brazil", que é metacomentário. Se possível, trocar por uma gramática brasileira ([F109]).
- **Renumerar** as fontes em sequência contínua, na ordem de primeira citação ([1], [2]…), com autor, ano, título, veículo e URL ou DOI. Links internos de cada [n] para a entrada.

### 5.7 Ordem e fechamento (N-09, N-10)
- Mover **"What to do next"** para antes de "Sources", como última seção do apêndice, ou como página própria antes do apêndice, redesenhada (V-47).
- Corrigir páginas órfãs ou quase vazias: p5, p84 (2 linhas), p148 (2 linhas); revisar p2, p25, p40, p51, p53, p106, p115 após o reflow (meta: nenhuma página de miolo < 40% de uso sem justificativa).

### 5.8 Revisão humana (N-20)
Continua obrigatória antes da venda. Atualize o pacote E6 com todas as frases novas ou alteradas desta rodada.

---

## 6. ÁUDIO — SISTEMA DE CÓDIGOS (N-06, N-16)

**Problema medido (ordem de primeira aparição):**
- Cap. 2: 01, 02, **09, 10**, 03–08, 11–15, 17, 18, 19, **16**, 20, 21.
- Cap. 3: … 15, 16, **19, 20, 21, 18, 17**, 22–24.
- Cap. 4: … 07, **12, 13**, 09–11, **22, 08, 23**, 15–17, **14**, 19–21, **18**.
- Lacunas: A0 começa em 03; A6 só tem 02, 16, 17, 19, 20, 22; A7 tem 02, 03, 12; A9 tem 02, 04, 05, 06, 08.
- Ambiguidade: "▶ A4.12 ▶ A4.13" no fim de um parágrafo com três exemplos.

**Regras:**
1. **Numerar na ordem de leitura**, por capítulo, sem lacunas: A0 (front matter), A1–A9, AX (apêndice).
2. **Um código por item gravado**, colado ao item português (antes da tradução inglesa), nunca no fim de um parágrafo com vários itens.
3. Pares mínimos: um código por palavra (como hoje).
4. **Faixas de teste** dos "Listening checks" usam sufixo T (A3.T1, A4.T1, A6.T1), fora da sequência de treino.
5. **Chip de capítulo** padronizado, no lugar de "▶ Audio for this chapter: Companion audio for Chapter 1 — tracks…": `🎧 Chapter 1 audio · A1.01–A1.17 · corgly.app/[url real]`. Ícone em SVG, não emoji (§7.4).
6. Gerar `audio-code-map.csv` (código antigo → código novo → texto → página) e atualizar o roteiro E10. Se já houver gravações, renomear os arquivos pelo mapa.
7. Itens hoje sem código que estão no roteiro mínimo (diálogos do cap. 6, pedidos e recusas do cap. 7, cartões do cap. 9, survival phrases): incluir.

**Aceitação:** T-AUDIO (§8) passa — sequência estritamente crescente, sem lacunas nem duplicatas, todo código no roteiro e todo item do roteiro no livro.

---

## 7. PROGRAMA VISUAL (o grosso do trabalho)

### 7.1 Diagnóstico e metas mensuráveis

**Hoje:**
- 15/148 páginas com imagem (10%); 13 delas são tabelas ou diagramas em PNG com rótulos de 4–7 pt e 30–45% de área vazia.
- Nenhuma ilustração narrativa no miolo; aberturas de capítulo só com texto.
- Português e inglês com a mesma aparência.
- A mesma sequência de caixas coloridas nos 9 capítulos.

**Metas de aceitação:**
- **M1** — Todos os 9 capítulos e o apêndice abrem com ilustração (V-01 a V-10).
- **M2** — No corpo dos capítulos (exceto autoteste e gabarito), nenhum trecho de 4 páginas seguidas sem elemento visual: ilustração, cartões, diagrama ou diálogo diagramado.
- **M3** — Nenhum texto de figura abaixo de 8 pt na escala da página; nenhuma figura com > 15% de área vazia.
- **M4** — Todos os pares mínimos dos caps. 3–4 e os 10 falsos amigos do cap. 2 com cartão ilustrado.
- **M5** — Hierarquia tipográfica de 4 camadas aplicada a todos os exemplos (§7.3).
- **M6** — Todas as figuras tipográficas em SVG/HTML com texto real.
- **M7** — Estilo coerente: três registros (§7.2), sem misturar registros num mesmo conjunto de cartões.
- **M8** — Páginas finais ≤ 185 (de 148). Cada página nova justificada por função.

### 7.2 Bíblia de direção de arte

**Três registros, cada um com papel fixo:**

| Registro | O que é | Onde | Origem |
|---|---|---|---|
| **R1 — Cenas pintadas** | Ilustração editorial no estilo da capa: guache/pintura chapada, pincel suave, luz de fim de tarde, formas simplificadas, sem contorno preto | Aberturas de capítulo; 4–6 cenas comunicativas (padaria, escritório, convite, almoço de família) | Geradas (Codex ou Grok, um só para todo o R1 — §7.6) com a capa como referência de estilo |
| **R2 — Objetos de vocabulário** | Objetos isolados (ícones 3D do banco Corgly), aplicados sobre "ladrilhos" na paleta do livro | Cartões de pares mínimos, falsos amigos, gênero, ser/estar | Banco `../corgly-desktop/public/`; falta → gerar no mesmo estilo 3D com ícones do banco como referência |
| **R3 — Diagramas tipográficos** | SVG/HTML com texto real, traço 1,5 pt, cantos 6 pt, paleta do livro | Fonética, gramática, fluxogramas, linha do tempo, mapa, mockups de chat e e-mail | Escritos em código (Codex), nunca por IA de imagem |

**Personagens recorrentes**, derivados da capa, para dar continuidade sem mudar o texto:
- **Marina**: brasileira, ~30 anos, pele morena, cabelo escuro preso em coque baixo, argolas douradas pequenas, blusa creme de manga curta.
- **Daniel**: aprendiz falante de inglês, ~30 anos, cabelo escuro curto, camisa polo azul-clara.

Elenco de apoio diverso, como o Brasil: atendente de padaria negro de ~40 anos com avental; avós; colegas de escritório de várias origens.

Nomes só em legendas e alt text, a menos que o autor queira apresentá-los em "How to use this book" (uma linha). Decisão do autor → E8.

**Cenários brasileiros plausíveis:**
- padaria com estufa de salgados, cesta de pão francês, chapa, cafezinho em xícara pequena e café com leite em copo americano;
- prédios baixos com sacadas; árvores urbanas; ônibus urbano sem número ou nome de linha; calçada;
- escritório comum; apartamento com almoço de domingo (arroz, feijão, salada); feira livre com toldos listrados.

**Proibido:**
- texto, letras ou números gerados; logotipos; marcas em carros ou xícaras; bandeiras;
- pessoas reais; crianças em primeiro plano;
- clichês (carnaval, camisa de futebol, favela, praia sem motivo, tucano/papagaio decorativo); sexualização;
- anatomia defeituosa.

**Molduras e tratamento comuns** (o que une os três registros):
- R1 sangrado na abertura, ou com cantos arredondados de 6 pt no miolo;
- R2 sempre sobre ladrilho `#FFFDF8` com borda `#E8E1D3` 0,75 pt, raio 8 pt, sombra suave igual em todos;
- R3 sobre fundo transparente, sem moldura extra.

Legendas em Fig UI 8 pt, `#4A5A63`.

### 7.3 Hierarquia tipográfica de 4 camadas (VIS-02)

Num livro de idioma, o leitor precisa distinguir num relance: palavra portuguesa, tradução, respelling e IPA. CSS de referência (ajuste fino permitido; a hierarquia é obrigatória):

```css
.pt   { font-family: "EB Garamond"; font-weight: 600; color: #174B66; }
.en   { font-family: "EB Garamond"; color: #3B3F42; }
.resp { font-family: "Fig UI"; font-size: .84em; letter-spacing: .02em; color: #5C6B73; white-space: nowrap; }
.ipa  { font-family: "Charis SIL"; font-size: .9em; color: #6F777B; white-space: nowrap; }
.example { display: grid; grid-template-columns: 1fr; row-gap: 1pt; margin: 4pt 0 6pt; }
.example .en::before { content: "— "; color: #9AA4A9; }
```

- Listas de exemplos viram **blocos de exemplo**: linha 1 com `.pt` + chip de áudio; linha 2 com `.en`; respelling e IPA na linha 1, depois do português, em `.resp`/`.ipa`.
- Diálogos (cap. 6 "same six lines", cena da padaria; cap. 7 "three versions") viram **diálogos diagramados** (V-31, V-33, V-36), não listas com marcadores.
- Aplicar em todas as listas de exemplos dos caps. 1–9 e do apêndice. Marcar os spans no Markdown (atributos ou shortcodes), sem reescrever o texto.

### 7.4 Sistema de componentes (VIS-07, VIS-08)

Construir em CSS/SVG e reutilizar:

1. **Abertura de capítulo** (nova página de abertura para cada capítulo e para o apêndice):
   - ilustração R1 sangrada no topo (~58% da altura: 140 × 122 mm, 1654 × 1441 px);
   - kicker "CHAPTER 3" em mostarda;
   - título;
   - caixa **"After this chapter you can"** com a frase atual dividida em 3–4 itens com ícone de check;
   - chip de áudio do capítulo.
   
   O texto do capítulo começa na página seguinte.
2. **Chip de áudio:** pílula inline `#E8F1F5`, texto `#174B66` Fig UI bold 7,5 pt, ícone de fone de ouvido em SVG de 7 pt, "A3.04". Nunca quebra de linha (`white-space: nowrap`). Colado ao item português.
3. **Ícones de seção** (SVG de traço, 1,5 pt, `#174B66`, 12 pt), no título de cada caixa:

   | Caixa | Ícone |
   |---|---|
   | If you speak Spanish | dois balões "ES"→"PT", composto em tipo |
   | Where to spend your time | bússola |
   | Self-test | lápis |
   | Answer key | check |
   | Listening check | fone |
   | If your English is not North American | globo |
   | Come back to this chapter | seta circular |
4. **"Where to spend your time" como escada de prioridades:** três degraus numerados (1 → 2 → 3) com uma linha cada, extraídos do texto atual. O parágrafo corrido sai.
5. **Cartão de par (R2):** dois ladrilhos lado a lado, cada um com objeto, palavra `.pt` grande, respelling, IPA (caps. 3–4), glosa e chip; entre eles um rótulo do contraste ("closed ô / open ó", "no puff / voiced", "nasal / oral", "tap / strong r"). 2 cartões por linha na coluna de 110 mm.
6. **Cartão de falso amigo (R2):** ladrilho com o objeto do sentido verdadeiro; a palavra portuguesa; "≠ [English trap]" riscado em coral; "= [true meaning]" com fio verde; "Say instead: …".
7. **Diálogo diagramado:** balões com cantos 8 pt (falante A à esquerda `#E8F1F5`, B à direita `#FBF3DC`), português `.pt` e tradução `.en` menor abaixo, chip por fala.
8. **Mockup de chat e e-mail (R3):** interface genérica sem marca (não imitar WhatsApp nem Gmail): balões arredondados para a mensagem informal; cabeçalho "To / Subject" para o e-mail formal.
9. **Cartão "Key idea"** (opcional, ≤ 1 por capítulo): frase-chave em EB Garamond itálico 13 pt, fio mostarda à esquerda.
10. **Autoteste:** número da questão em círculo `#258A77`; nos "Listening checks", caixas de resposta para escrever (5 linhas curtas).

### 7.5 Banco Corgly — inventário, licença e harmonização

**Passo 1 — Inventário (obrigatório antes de escolher qualquer imagem).** Confirme o caminho absoluto de `../corgly-desktop/public/` e rode, **fora** da pasta do banco:

```python
# scripts/bank_inventory.py — uso: python3 -I scripts/bank_inventory.py <BANK_DIR> bank-inventory.csv
import os, sys, csv
from PIL import Image
root, out = sys.argv[1], sys.argv[2]
rows = []
for dp, _, files in os.walk(root):
    for f in files:
        ext = f.lower().rsplit('.', 1)[-1]
        if ext not in ('png', 'jpg', 'jpeg', 'webp', 'gif', 'svg'):
            continue
        p = os.path.join(dp, f)
        r = {'path': os.path.relpath(p, root), 'ext': ext, 'kb': os.path.getsize(p) // 1024,
             'tokens': ' '.join(os.path.splitext(f)[0].replace('-', ' ').replace('_', ' ').split())}
        if ext != 'svg':
            try:
                im = Image.open(p)
                r.update(w=im.width, h=im.height, mode=im.mode, alpha='A' in im.getbands())
                s = im.convert('RGB').resize((32, 32))
                px = [s.getpixel((x, y)) for x in range(32) for y in (0, 31)] + [s.getpixel((x, y)) for y in range(32) for x in (0, 31)]
                r['border_rgb'] = tuple(sum(c[i] for c in px) // len(px) for i in range(3))
            except Exception as e:
                r['error'] = str(e)
        rows.append(r)
keys = sorted({k for r in rows for k in r})
with open(out, 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=keys); w.writeheader(); w.writerows(rows)
print(len(rows), 'images')
```

Gere também folhas de contato com nome de arquivo (`montage -label '%f'`, 100 imagens por folha) e examine-as.

**Passo 2 — Licença.** Para cada pasta do banco, identifique a origem: arte própria do Corgly, pacote de terceiros (procure `LICENSE`, `README`, `credits`, nomes como openmoji, twemoji, noto, flaticon, freepik, icons8) ou gerada por IA.
- **Usar só** o que for próprio do autor, ou de licença que permita uso comercial em eBook (CC0, MIT, Apache-2.0, OFL; CC BY com atribuição nos créditos).
- **Não usar** CC BY-SA, NC ou licença desconhecida.
- Registrar no `provenance.json` e nos créditos.

**Passo 3 — Mapeamento.** Cruzar o inventário com a lista de conceitos do livro e produzir `bank-mapping.csv` (conceito → arquivo candidato → qualidade 1–3 → precisa gerar?):
- **pares e sons:** pato (duck), mão (hand), polegar para baixo (mau), novelo de lã (lã), dedo apontando longe (lá), etiqueta de preço (caro), carro, copo d'água (sede/thirst), prédio de escritórios (sede/HQ), cola em bastão (cola), gola de camisa (gola), nota musical (tom), caixa de presente (dom), avô, avó, pássaro sabiá (thrush), mulher sábia com livro (sábia), pão, mesa;
- **falsos amigos:** calendário ou passagem (pretender/intend), máscara (fingir), porta com puxador (puxar/empurrar), TV ou cinema (assistir), mãos ajudando (ajudar), livraria, biblioteca, relógio "agora" (atualmente), lâmpada acesa (perceber), lista com check (realizar), grupo familiar grande (parentes), casal de pais (pais), chave inglesa ou garagem (oficina), mesa de escritório (escritório), escola com portão (particular), jornal, calendário (data), recibo (taxa), troféu (êxito), documento resumido (resumir), aluno, gravador (gravar), fábrica, tecido, fantasia, agenda (compromisso);
- **gramática e fala:** médica com estetoscópio, pessoa cansada, aeroporto, mapa com pino, porta aberta, sol (o dia), lua (a noite), mapa (o mapa), cama, mala (a viagem), farmácia, ônibus, táxi, guarda-chuva, chave, ingresso, relatório, cafezinho, xícara;
- **método:** fichas, calendário, fones, celular genérico, lápis.

**Passo 4 — Harmonização.**
- Ícones com fundo preto sem alfa → remover fundo (ex.: `rembg`) e inspecionar as bordas a 300%. Halos ou franjas → descartar.
- Nunca colocar recorte com fundo preto sobre o papel creme.
- Todos os objetos de um mesmo conjunto: mesmo ângulo aproximado, mesma escala visual (objeto ocupando ~70% do ladrilho), mesma sombra (aplicar uma única sombra CSS/SVG e remover sombras embutidas se possível).
- Ajuste leve de saturação para conversar com a paleta. Sem recolorir a ponto de mudar o objeto.
- Exportar para `illustrations/bank/` em PNG 600 × 600 px (≥ 300 ppi a 50 mm). **Nunca** sobrescrever o banco nem `_originals`.

**Passo 5 — Faltas.** Conceito sem boa correspondência → gerar no estilo dos ícones do banco (§7.6, prompt R2), com 2–3 ícones do banco como referência visual. Conceitos abstratos (pôde/pode, sabia "knew", atualmente) → cartão só tipográfico (R3), sem objeto forçado.

### 7.6 Geração com Codex e Grok

**Divisão de trabalho:**
- **R3 (diagramas e mockups):** Codex escreve SVG/HTML/CSS. Nenhuma IA de imagem.
- **R1 (cenas):** **teste de estilo antes de produzir.**
  1. Gere a mesma cena (V-06, padaria) com Codex e com Grok, 2 variações cada, usando a capa (`img00-cover…`) como referência de estilo.
  2. Compare lado a lado com a capa em: fidelidade de estilo, paleta, anatomia, plausibilidade brasileira, ausência de texto.
  3. **Escolha um gerador para todo o R1** e registre a escolha em E3. Não misture geradores no R1, porque o estilo deriva.
- **R2 faltante:** o gerador que melhor imitar os ícones do banco no teste de 3 objetos.

**Personagens:** antes das cenas, gere uma **folha de personagens** (Marina e Daniel: frente, 3/4, corpo inteiro, roupa fixa) a partir de recortes da capa. Use-a como referência em todas as cenas.
- Prefira planos médios e abertos; rosto grande deriva mais.
- QA de consistência: cabelo, roupa, tom de pele e proporções.

**Resolução:**

| Uso | Tamanho mínimo |
|---|---|
| Abertura sangrada | 1654 × 1441 px |
| Cena no miolo | 1300 px de largura (coluna de 110 mm) |
| Objeto | 600 × 600 px |

Se o gerador entregar menos, faça upscale com ferramenta de qualidade e inspecione artefatos a 200%. Exportar sRGB.

**Prefixo de estilo R1** (colar no início de todo prompt de cena):
```
STYLE: editorial gouache illustration matching the reference cover: flat painterly shapes, soft visible brush texture, no black outlines, gentle shadows, warm late-afternoon light. Palette: deep teal #174B66, coral #DC705E, mustard #E3B341, sage green #8DB5A0, warm cream #FAF8F3, natural warm skin tones. Everyday urban Brazil. Simplified, friendly adult faces. Hands anatomically correct with five fingers.
STRICT: no text, no letters, no numbers, no logos, no brand marks, no flags, no watermarks. All signs, screens, labels, papers and boards are blank. No children in the foreground. No real people.
```

**Prefixo de estilo R2** (objetos faltantes):
```
STYLE: single object, soft clay-like 3D render matching the reference icons, rounded forms, gentle studio lighting from upper left, subtle contact shadow, centered, three-quarter view, isolated on a transparent background (or flat pure white if transparency is unavailable). No text, no logos, no numbers.
```

**QA de cada imagem gerada** (reprovar se falhar em qualquer item):
1. mãos e dedos, olhos, membros e posturas;
2. objetos fisicamente coerentes (xícara, colher, porta, carro);
3. zero texto, pseudo-texto, logotipos e bandeiras;
4. estilo e paleta coerentes com a capa (R1) ou com o banco (R2);
5. personagens consistentes;
6. plausibilidade brasileira e ausência de estereótipos;
7. área livre para sobreposições tipográficas, quando prevista;
8. resolução e compressão.

Até 4 tentativas por imagem; depois, simplificar a composição.

**Proveniência:** para cada imagem, registrar em `provenance.json`: `id`, `file`, `register`, `source` (`bank` | `codex` | `grok` | `svg`), `bank_path`, `license`, `model`, `prompt`, `reference_images`, `date`, `edits` (upscale, remoção de fundo, recorte), `qa_by`, `alt`. Atualizar `images-plan.md` com os novos IDs.

### 7.7 Catálogo de itens visuais

Prioridade: **V1** = obrigatório para lançar; **V2** = deve entrar; **V3** = desejável. Cada item lista local, registro, função, conteúdo/composição, prompt (R1/R2), texto composto em tipo, alt text e aceitação. Se um item virar uma página nova, justifique.

#### Aberturas (R1, V1) — uma página de abertura por capítulo (§7.4.1)

Cada abertura retrata a **situação-âncora** do capítulo, para que a imagem ensine e oriente, e não só decore. Formato horizontal ~8:7 para a área de 140 × 122 mm.

**V-01 · Cap. 1 (p14) · "Close and far" — ler × conversar**
```
[R1 prefix] Split composition in one image, a soft vertical seam of light between halves. LEFT: Daniel in a bright museum hall, relaxed and confident, reading a large blank wall label beside a framed abstract painting. RIGHT: the same Daniel at a busy Brazilian bus stop on a tree-lined street with low-rise buildings and balconies; two locals chat fast and laugh; Daniel looks a little lost, holding a small notebook; a city bus approaches with a blank destination sign.
```
Alt: "Daniel reads a museum label with ease on one side, and looks lost in a fast conversation at a Brazilian bus stop on the other." Aceitação: as duas metades são legíveis em miniatura; nenhum texto.

**V-02 · Cap. 2 (p26) · porta "PUXE"**
```
[R1 prefix] Entrance of a small Brazilian bookstore with a glass door and shelves of books inside. A blank rectangular sign at eye level on the door. Daniel pushes the door with his palm; inside, a smiling shop assistant mimes "pull" toward herself. Warm street light, potted plant by the door.
```
Sobreposição tipográfica: "PUXE" em Fig UI bold sobre a placa em branco, posicionada em SVG/HTML. Alt: "Daniel pushes a bookstore door whose sign says PUXE, pull, while the assistant mimes pulling." Aceitação: a placa tem área limpa para o texto; o texto é composto, não gerado.

**V-03 · Cap. 3 (p41) · avô e avó**
```
[R1 prefix] Sunday lunch in a bright Brazilian apartment. An elderly grandfather and an elderly grandmother sit side by side at the head of the table; Marina sits between family members; Daniel leans in to greet the grandmother warmly. Bowls of rice, beans and salad, a jug of juice, afternoon light from a window with a balcony.
```
Alt: "Daniel greets Marina's grandmother at Sunday lunch; her grandfather sits beside her — avô and avó."

**V-04 · Cap. 4 (p54) · o carro é caro**
```
[R1 prefix] A small used-car lot on a Brazilian street. Daniel and Marina look at a compact car with no brand badge; a large blank price tag hangs from the rear-view mirror. Daniel looks surprised at the price, Marina laughs.
```
Sobreposição opcional: nada. Alt: "Daniel is surprised by the price of a small car while Marina laughs — o carro é caro."

**V-05 · Cap. 5 (p68) · Estou no aeroporto agora**
```
[R1 prefix] Arrivals hall of a modern Brazilian airport, bright and airy. Daniel with a backpack looks at a phone with a blank screen, then waves to Marina, who walks toward him. A large blank departures board in the background, travelers with suitcases.
```
Alt: "Daniel waits in an airport arrivals hall and waves to Marina."

**V-06 · Cap. 6 (p85) · balcão da padaria** (também é a cena do teste de estilo)
```
[R1 prefix] Counter of a Brazilian padaria in the morning. A glass display case with cheese bread and savory pastries, a basket of crusty bread rolls, and behind the counter a flat griddle where a buttered bread roll is toasting. A friendly Black Brazilian attendant in his forties, apron and cap, serves Daniel, who stands at the counter. A small coffee cup and a short glass of coffee with milk on the counter. Warm morning light.
```
Alt: "At a padaria counter, an attendant toasts a buttered roll on the griddle while Daniel orders."

**V-07 · Cap. 7 (p97) · copa do escritório**
```
[R1 prefix] Small office coffee corner in Brazil. Marina holds a tiny coffee cup; a colleague holds a blank folder and asks for help with a polite, slightly apologetic gesture; a third colleague smiles. Plants, a window with city view, blank papers on a table.
```
Alt: "In an office coffee corner, a colleague politely asks Marina for help with a report."

**V-08 · Cap. 8 (p109) · "retune"** (metáfora)
```
[R1 prefix] Close view of a hand turning the tuning knob of a vintage radio on a wooden desk; beside it, two short stacks of books with blank covers in two colors (coral and teal), a notebook, morning light.
```
Alt: "A hand tunes an old radio between two stacks of books — retuning Spanish habits for Portuguese." Se o autor preferir pessoas: trocar por uma personagem nova falante de espanhol (decisão em E8).

**V-09 · Cap. 9 (p118) · mesa de estudo com fichas**
```
[R1 prefix] Top-down view of a wooden desk: a small stack of blank index cards, some turned over, a paper wall calendar with a few days circled by abstract marks (no digits), headphones, a generic phone face down, a pencil and a coffee cup.
```
Alt: "A study desk with flashcards, a calendar with circled days and headphones."

**V-10 · Apêndice (p130) · feira**
```
[R1 prefix] Brazilian street market with fruit stalls under striped awnings. Daniel holds a small folded pocket card (blank) and asks a vendor a question; the vendor smiles and points at a crate of mangoes.
```
Alt: "At a street market, Daniel checks a pocket card while a vendor points to mangoes."

**V-11 · Folha de rosto (p2) (R1, V3):** vinheta recortada da capa (caderno e xícaras), 60 mm de largura, acima do título. Usar a arte da capa, sem gerar nova.

#### Capítulo 1

**V-12 · Substitui IMG01 (p15) · R3 · V1 · "On the page / In conversation"**
- Diagrama em duas colunas, sem números.
- **"On the page — learned words"**: informação, nação, possível, universidade, ciência, com o cognato inglês abaixo de cada uma.
- **"In conversation — everyday words"**: tô, cadê, né, a gente, pra, com "I'm / where is / right? / we / to" abaixo.
- No pé: um fio verde sob a coluna da esquerda, "English helps here", e um fio coral sob a da direita, "English helps little here".

Alt: "Learned Portuguese words look like English; everyday conversational words do not." Aceitação: nenhuma barra, porcentagem ou número.

**V-13 · Anatomia de um respelling (p17) · R3 · V1**
- "o-bree-GAH-doo" grande, com chamadas: CAPITALS = stress; vogais "still"; "r inside bree = one quick tap"; "final -o sounds oo".
- Abaixo, *obrigada* (o-bree-GAH-dah) com o rótulo "said by a woman".

**V-14 · Os dois rótulos (p20) · R3 · V2**
- Duas faixas: **"Changes meaning — first"** (coral), com sabiá/sabia e caro/carro; **"Accent only — later"** (azul), com o *l* de Brasil e o *s* de desde.
- Seta "study order", não hierarquia de valor.

#### Capítulo 2

**V-15 · Conversor (substitui IMG02, p28) · R3 · V1**
- "Máquina" vetorial simples: palavra inglesa entra → engrenagem com a terminação → palavra portuguesa sai. 4 linhas: information→informação, science→ciência, possible→possível, city→cidade.
- Um **freio** desenhado no fim, com "realize ≠ realizar → check the meaning".
- Exceção em destaque: "difference → diferença (not diferência)".
- Texto ≥ 8 pt. Padrões idênticos aos da tabela (-tion → -ção).

**V-16 · Cartões dos 10 falsos amigos (substitui IMG03 e complementa a tabela p29–30) · R2 · V1**
- 10 cartões (§7.4.6), 2 por linha:
  - pretender (calendário/passagem) ≠ pretend → fingir;
  - puxar (porta com puxador) ≠ push → empurrar;
  - assistir (TV) ≠ assist → ajudar;
  - livraria (livraria) ≠ library → biblioteca;
  - atualmente (relógio) ≠ actually → na verdade;
  - eventualmente (calendário com pontos esparsos) ≠ eventually → por fim;
  - realizar (lista com check) ≠ realize/notice → perceber;
  - parentes (família grande) ≠ parents → pais;
  - oficina (chave inglesa) ≠ office → escritório;
  - particular (escola com portão) ≠ "specific" → específico.
- **Reestruturação:** a tabela de 4 colunas estreitas (VIS-06) passa a 3 colunas (Word + respelling / Meaning / Say instead) ou é substituída pelos cartões, com as frases-exemplo logo abaixo.
- Alt por cartão.

**V-17 · Porta PUXE/EMPURRE (p31, frase "A porta diz 'Puxe'") · R2/R3 · V2**
- Desenho vetorial de porta de vidro com duas placas compostas em tipo: "PUXE" (lado de dentro) e "EMPURRE" (lado de fora), setas, e "pull / push" em `.en`.

**V-18 · Cartões da lista estendida (p33–34) · R2 · V3**
- 14 minicartões (jornal, data, taxa, êxito, resumir, sensível, aluno, recordar, esquisito, educado, costume, compromisso, fábrica, colégio), 3 por linha, só com objeto e palavra.
- Usar só se o banco tiver os objetos; não forçar conceitos abstratos.

#### Capítulo 3

**V-19 · Teste do papel em 3 passos (refaz IMG04, p44) · R3 (ou R1 simples) · V2**
- Tira de 3 quadros com Daniel de perfil:
  1. segura a tira de papel;
  2. diz "pin": o papel voa;
  3. diz "pato": o papel fica parado.
- Legenda: "The jump shows a puff. It does not show what a listener heard."

**V-20 · Cartões de pares mínimos (substitui IMG05, p47, e ilustra p43–46) · R2 · V1**
- 8 cartões de par (§7.4.5):
  - pato (pato)/bato (mão batendo numa porta);
  - tom (nota musical)/dom (caixa de presente);
  - cola (cola em bastão)/gola (gola);
  - avô (idoso)/avó (idosa);
  - sede/thirst (copo d'água)/sede/HQ (prédio de escritórios);
  - mão (mão)/mau (polegar para baixo);
  - lã (novelo)/lá (dedo apontando longe);
  - pôde/pode → cartão só tipográfico.
- Cada cartão traz IPA, respelling e chips A3.xx. Rótulo do contraste entre os ladrilhos.

**V-21 · Vogais médias no "espaço da boca" · R3 · V2 · validação fonética obrigatória**
- Quadrilátero vocálico simplificado (frente-trás × aberto-fechado) com ê [e], é [ɛ], ô [o], ó [ɔ], a [a] e as âncoras inglesas aproximadas ("day" com seta de deslize, "bet", "go" com seta de deslize).
- Mensagem: as vogais portuguesas "ficam paradas".

**V-22 · Nasalidade: ar pela boca × pela boca e nariz · R3 · V2 · validação fonética obrigatória**
- Dois perfis esquemáticos com corte sagital simplificado (lábios, dentes, palato, véu palatino, cavidade nasal):
  - *lá*: véu levantado, seta só pela boca;
  - *lã*: véu abaixado, setas pela boca e pelo nariz.
- Legenda: "Nasal vowel: air through mouth and nose. No n added."

#### Capítulo 4

**V-23 · caro × carro e a regra dos dois r (complementa IMG06, p56) · R2 + R3 · V1**
- Cartão de par: caro (etiqueta de preço) / carro (carro), com [ˈkaɾu] KAH-roo / [ˈkahu] KAH-hoo e chips.
- IMG06 refeita em SVG, com "l at the end of a syllable" e "s at the end of a syllable" no lugar de "coda".

**V-24 · Substitui IMG07 (p59) · R3 · V1**
- Tabela HTML real (não imagem), corpo 8,5 pt: Sound / Example / What the mouth does. Legenda: "Four sounds: what the mouth does."
- Opcional V3: quatro mini perfis esquemáticos validados por foneticista. Sem validação, nenhum desenho de boca.

**V-25 · Mapa do Brasil: r em fim de sílaba e o "s chiado" · R3 · V2 · validação obrigatória**
- Mapa simplificado (contorno de domínio público ou com licença aberta, ex.: Natural Earth; registrar a fonte) com regiões aproximadas:
  - r "h-like": Rio, BH, Norte, Nordeste;
  - tap: cidade de São Paulo e Sul;
  - r "americano": interior de SP e partes do Centro-Oeste.
- Um pino para o "s chiado" carioca.
- Legenda obrigatória: "Rough guide; accents vary inside every region."
- Sem fonte acadêmica verificada para as fronteiras: manter como esquema qualitativo, sem linhas precisas.

**V-26 · Blocos de acento: sábia / sabia / sabiá (p60) · R3 · V1**
- Três linhas com as sílabas em círculos; o círculo tônico maior e coral.
- Ilustração R2 ao lado: sábia (mulher com livro), sabiá (pássaro); sabia = balão de pensamento.
- Chips A4.xx.

**V-27 · Escada dos três passos (p61) · R3 · V2**
- 0 "Listen" (fone) → 1 "Controlled" (caro, para, três) → 2 "Short phrase" (Para mim. Três reais.) → 3 "Real sentence" (gravador).

#### Capítulo 5

**V-28 · Ser / estar / ficar em vinhetas (complementa IMG08, p69–71) · R2 (ou R1 spot) · V1**
- Grade 2 × 3:

  | Imagem | Frase | Rótulo |
  |---|---|---|
  | médica com estetoscópio | Ela é médica | ser |
  | pessoa bocejando | Estou cansado | estar |
  | pessoa no aeroporto | Estou no aeroporto agora | estar |
  | sala de reunião | A reunião é na sala 3 | ser |
  | mapa com pino | Onde fica a clínica? | ficar |
  | porta entreaberta | A porta ficou aberta | ficar |

- Cor do rótulo por verbo (ser = azul, estar = verde, ficar = mostarda), legenda com a regra da p71.
- IMG08 refeita em SVG, sem área vazia.

**V-29 · Um "have" inglês → três formas portuguesas (p74–75) · R3 · V1**
- Diagrama em leque: "I've…" à esquerda, três ramos:
  - finished, still matters → *Já vi esse filme* (risco coral em "tenho visto");
  - still true → *Moro aqui há anos*;
  - recent stretch → *Tenho estudado*.
- Substitui a metade "ALREADY FINISHED" da IMG09.

**V-30 · Linha do tempo quando/se (refaz a outra metade da IMG09) · R3 · V2**
- Duas linhas paralelas: inglês "When I **get** home, I'll call you" × português "Quando eu **chegar** em casa, eu te ligo", com o verbo destacado e a seta "future".
- Abaixo, contraste de hábito: "Quando eu **chego** cedo…" (ícone de repetição).

**V-31 · Preposições como peças de encaixe (p78–79) · R3 · V2**
- Peças de quebra-cabeça: gostar|de, precisar|de, morar|em, sonhar|com, depender|de.
- Grade de contrações: em+o=no, em+a=na, de+o=do, de+a=da, por+o=pelo, por+a=pela.

**V-32 · Gênero: o artigo é parte da palavra (p76–77) · R2 · V2**
- Cartões com faixa de artigo: o dia (sol), a noite (lua), o problema (nó/ícone de problema; se não houver bom objeto, só tipográfico), o mapa (mapa), a cama (cama), a viagem (mala), a cidade (prédios).
- Faixa "o" em azul e "a" em coral, mais o rótulo textual "masc."/"fem.", para que a informação não dependa só da cor.

#### Capítulo 6

**V-33 · Cena da padaria em quadrinhos (p90) · R1 · V1**
- 4 quadros, mesmos personagens e cenário da V-06:
  1. Daniel pede ("Bom dia. Um pão na chapa, por favor.");
  2. atendente diz o preço ("São oito reais.");
  3. Daniel com a mão na orelha ("Desculpa, pode repetir? Pode falar mais devagar?");
  4. atendente aponta a chapa ("É pão com manteiga, tostado na chapa.").
- **Gerar os quadros sem balões.** Balões compostos em HTML/SVG por cima, com português `.pt` e tradução `.en` menor e chips A6.xx.
- Prompts: prefixo R1 + "Panel n of 4, same characters and padaria as reference, medium shot, leave clear space in the upper third for a speech bubble" + ação do quadro.
- Alt: descrição dos quatro quadros.

**V-34 · As formas encolhem (p86) · R3 · V2**
- Linhas com "compressão" visual: estou → tô, está → tá, para → pra, para o → pro, não é → né, vamos → vamo (ã mantém o til).
- Cadê em caixa separada: "own word, not a shortening".

**V-35 · Chat × e-mail (substitui IMG10, p90) · R3 · V1**
- Esquerda, chat genérico: "Oi, cadê o João?" / "Ele tá lá fora. Vamo esperar?" / "Tá, então a gente espera."
- Direita, e-mail formal: "Olá, onde está o João?…" / "Ele está lá fora. Vamos esperar?" / "Está bom, então nós esperamos."
- Sem marca de app. Legenda: "The same lines, said to a friend and written formally."

**V-36 · Mapa do "you" (p90–91) · R3 · V2**
- Fluxo de decisão: "Who are you talking to?" → peer, fast speech → *cê*; first contact, writing → *você*; marked respect (older person, customer) → *o senhor / a senhora*; local habit → *tu*, mirror it.

#### Capítulo 7

**V-37 · Termômetro de polidez (p98) · R3 · V2**
- Escala de 4 pontos:
  1. *Você me ajuda agora?* (direct);
  2. *Pode me ajudar?* (everyday, people you know);
  3. *Poderia me ajudar?* (first contact);
  4. *Desculpa te incomodar. Poderia me dar uma mão quando der?* (softest).
- Mais *Eu queria um café, por favor* como "everyday polite order".

**V-38 · Decodificador de "Vou ver e te aviso" (p99) · R3 · V1**
- Fluxograma:
  - ouviu "Vou ver e te aviso" / "Vou ver se dá" → veio com dia ou hora? → **sim**: provável sim; **não**: precisa de resposta? → **sim**: pergunte uma vez ("Só pra eu me organizar…"); **não**: deixe estar.
  - Nó final: "Do not chase twice."
- Rótulos no texto do livro.

**V-39 · "Passe lá em casa mais tarde!" (p100) · R1 · V2**
```
[R1 prefix] Doorway of a Brazilian apartment. A smiling host, holding a dish towel, half-closes the door; in the background, a busy kitchen with pots on the stove and a family moving around. A visitor (Daniel) on the doorstep smiles and nods, understanding it is a bad moment.
```
Legenda com a frase composta em tipo. Alt: "A host says 'Drop by later!' at the door of a busy home; the visitor understands it is not a good moment."

**V-40 · Três versões (refaz IMG11, p104) · R3 · V1**
- Três colunas de diálogo diagramado (§7.4.7): Direct / Polite / What you may hear, com pedido e recusa em balões.
- Sem área vazia; texto ≥ 8 pt; a recusa "polite" = "Gostaria muito, mas hoje não vai dar".

**V-41 · Cafezinho e diminutivos (p101) · R2 · V3**
- Faixa com 4 objetos: cafezinho (xícara pequena), relógio (minutinho), raio/velocidade (rapidinho), sofá (fica à vontade), com as frases e chips.

#### Capítulo 8

**V-42 · Fechamento b/d/g (refaz IMG12, p113) · R3 · V2 · validação fonética obrigatória**
- Dois esquemas de lábios/língua: *cada* em português (contato completo, "full stop") × aproximante espanhola (fresta aberta, "air keeps flowing", riscado).
- Sem validação: manter a IMG12 refeita em SVG com texto ≥ 8 pt.

**V-43 · Os três falsos amigos espanhol–português (p111) · R2 · V2**
- Cartões: propina (espanhol: gorjeta → ícone moeda/gorjeta; português: suborno → ícone envelope) / gorjeta; constipação (no Brasil: prisão de ventre — ícone discreto ou só tipográfico) / resfriado (lenço/termômetro).

#### Capítulo 9

**V-44 · Fluxo da repetição espaçada (refaz IMG13, p125) · R3 · V1**
- Linha do tempo: Day 0 (study) → 1 → 3 → 8 → 27 → "retire".
- Setas verdes "instant & correct → next date"; seta coral de volta ao Day 1, "hesitate or miss"; nota "≈10 minutes a day".

**V-45 · Fichas modelo (p120–123) · R3 · V2**
- 3 fichas com aparência de papel (frente/verso, borda serrilhada sutil):
  1. "I've seen this movie." → "Já vi esse filme. Not tenho visto. ▶ A9.xx";
  2. "avô or avó? Which is the grandmother?" → "avó, ah-VÓ";
  3. "to dream about" → "sonhar com".

**V-46 · A semana de estudo (p125) · R3 · V3**
- Planner semanal: diário 10 min de fichas; 2× por semana conversa com correção; 1× por semana diálogo reescrito; 1× por mês revisão do baralho.

#### Apêndice e fechamento

**V-47 · "What to do next" como roteiro (p147, mover antes das Sources) · R3 · V1**
- Caminho com 4–5 marcos: daily cards → weekly dialogue → twice-weekly conversation → grammar reference [n] → longer listening (corgly.app + open materials).

**V-48 · Pôster de pares para o ouvido (refaz IMG14, p135) · R2 + R3 · V2**
- Versão compacta dos cartões da V-20 (sem frases), 3 colunas (the puff / mid vowels / nasal vs oral), chips AX.xx, sem área vazia.

**V-49 · Cartão de bolso das survival phrases (p136–138) · R3 · V2**
- Cartão destacável (linha tracejada de corte), 2 colunas: português `.pt` + inglês `.en`, com ícone por frase (repetir, devagar, não entendi, o que significa, como se diz, estou aprendendo, explicar, mostrar, um momento, obrigado/obrigada).

**V-50 · Página corgly.app (última página, antes ou depois das Sources) · R3 · V3**
- Página de marca sóbria: "Listen to every example" + URL real + QR (opcional, se o autor quiser) + 3 linhas sobre como usar o áudio.
- **Só com URL e acesso confirmados.** Nada de promessas não confirmadas (grátis, download etc.).

### 7.8 Destino das figuras atuais

| Atual | Pág. | Destino |
|---|---|---|
| IMG00 capa | p1 | Manter. Retocar a mancha de batom na borda da xícara do homem (N-17), ou regenerar em alta resolução nativa mantendo composição e personagens |
| IMG01 | p15 | **Remover** → V-12 |
| IMG02 | p28 | **Refazer** → V-15 |
| IMG03 | p33 | **Substituir** → V-16 |
| IMG04 | p44 | Refazer → V-19 |
| IMG05 | p47 | **Substituir** → V-20 |
| IMG06 | p56 | Refazer em SVG com "end of syllable" (V-23) |
| IMG07 | p59 | **Substituir** → V-24 |
| IMG08 | p71 | Refazer em SVG + V-28 |
| IMG09 | p75 | Dividir → V-29 + V-30 |
| IMG10 | p90 | **Substituir** → V-35 |
| IMG11 | p104 | **Refazer** → V-40 |
| IMG12 | p113 | Refazer em SVG (ou V-42) |
| IMG13 | p125 | **Refazer** → V-44 |
| IMG14 | p135 | **Refazer** → V-48 |

### 7.9 Diagramação e paginação

- Aberturas: `page-break-before: always`; a página de abertura não leva cabeçalho corrido.
- Figuras na mesma página da primeira menção ou na seguinte; legenda junto (`break-inside: avoid`).
- Cartões em grade de 2 colunas na coluna de 110 mm; nunca partir um cartão entre páginas.
- Tabelas: `orphans`/`widows` ≥ 3 linhas; cabeçalho repetido; nenhuma tabela com cabeçalho e menos de 3 linhas no pé de página.
- "Come back to this chapter" nunca sozinho numa página: permitir que suba para a página anterior, ou integrar ao fim do gabarito.
- Gabaritos: manter em página nova logo após o autoteste (já funciona) ou mover para o fim; decidir e aplicar de forma consistente.
- Folha de rosto (p2): título, subtítulo, autor e a vinheta V-11, com equilíbrio vertical.
- Meta de páginas: ≤ 185. Registrar no relatório o antes e depois por capítulo.

### 7.10 QA visual

- Renderizar **todas** as páginas a 100 dpi (folhas de contato) e, a 200 dpi, todas as páginas com figuras, cartões, IPA e diálogos diagramados.
- Conferir:
  - M1–M8;
  - texto sobreposto alinhado com as áreas livres das cenas;
  - nenhum artefato de IA;
  - consistência de personagens entre V-01…V-10, V-33 e V-39;
  - contraste AA;
  - nenhuma informação só por cor;
  - capa e aberturas legíveis em miniatura (160 px).
- Registrar no relatório as páginas inspecionadas. Não declarar inspeção não feita.

---

## 8. TESTES AUTOMATIZADOS (rodar antes e depois; anexar a saída)

- **T-LEAK:** falhar se o texto extraído do PDF contiver qualquer um destes padrões (regex, sem diferenciar maiúsculas; use limite de palavra `\b` em "pending" para não pegar "depending"):
  ```
  re-checked
  re-opened
  \bpending\b
  author's pattern
  author's brazilian sense
  native review
  not quoted
  does not add a percentage
  not a diagram
  have no stress mark
  does not promise
  cell is empty
  no score
  usar somente
  a definir
  caminho-a-definir
  [isbn]
  [name
  [contact]
  ```
  Única exceção temporária: a frase "That review is still pending" em "How this book was made" (p12), que é a declaração honesta de ausência de revisão. Ela sai quando a revisão humana acontecer, e enquanto existir o lançamento fica bloqueado (P0-01 da v1). Na versão atual, T-LEAK encontra 52 ocorrências; a meta é 0 além dessa exceção.
- **T-PLACEHOLDER:** falhar se houver colchetes com conteúdo em letras maiúsculas ou palavras de instrução em português no PDF (regex `\[[A-ZÁ-Ú][A-ZÁ-Ú \-]+\]`), exceto códigos [n] de fonte e IPA.
- **T-META:** Title correto; /Lang = en-US; Author preenchido; Tagged = yes; trechos em português com `lang="pt-BR"` no HTML.
- **T-AUDIO:** por capítulo, os códigos ▶ aparecem em ordem estritamente crescente de primeira menção, sem lacunas e sem duplicatas; faixas T separadas; todo código está em `audio-code-map.csv` e no roteiro E10; nenhum link para corgly.app com caminho placeholder.
- **T-URL:** URIs ASCII; HTTP 200/301 quando houver rede.
- **T-CITE:** citados = listados; numeração contínua.
- **T-IPA:** cada palavra com uma única forma de IPA e de respelling no livro (lista branca: sede/sede, sábia/sabia/sabiá); em especial bem = [bẽj̃] BẼY e bom = [bõ] BÕ.
- **T-REGRESSION:** falhar se reaparecer: "grilled cheese", "O mapa antigo, or", "a past that did not happen", "meSH-mah", "lee-vah-REE", "TAH-r-jee", "Vou pretender", "English has one sliding e", "measured one gap", "no audio", "no QR code", "Livro restaurado".
- **T-FIG-TEXT:** para cada SVG/HTML de figura, calcular o corpo efetivo na página; falhar se < 8 pt.
- **T-EMPTY-AREA:** para cada figura renderizada, área de fundo contínua > 15% → falhar.
- **T-IMG-RES:** cada raster com ≥ 300 ppi no tamanho de página (≥ 250 com justificativa); capa ≥ 1600 px de largura.
- **T-ALT:** toda `<img>`/figura com `alt` não vazio, salvo exceção documentada.
- **T-PAGES:** nenhuma página de miolo < 40% de uso sem justificativa; total ≤ 185.
- **T-VISUAL-RHYTHM:** no corpo dos capítulos, nenhuma janela de 4 páginas sem figura, cartão, diagrama ou diálogo diagramado (M2).
- **T-PROVENANCE:** toda imagem do PDF tem entrada em `provenance.json` com `source`, `license` e `alt`.

---

## 9. ENTREGÁVEIS

- **E1** — Fontes corrigidas (Markdown/HTML/CSS/SVG) e PDF regenerado.
- **E2** — Relatório de mudanças: ID → arquivo → antes → depois → dependências → status.
- **E3** — Decisões registradas: gerador escolhido para o R1 (com o resultado do teste de estilo), uso ou não de nomes dos personagens, QR sim/não.
- **E4** — `bank-inventory.csv`, folhas de contato do banco, `bank-mapping.csv`, relatório de licenças do banco.
- **E5** — Folha de personagens; todas as imagens R1/R2 aprovadas; `provenance.json` atualizado; `images-plan.md` atualizado com V-01…V-50.
- **E6** — Pacote de revisão humana: PT-BR nativo, com todas as frases novas ou alteradas; fonética, com V-21, V-22, V-25, V-42 e IPA; inglês nativo.
- **E7** — `audio-code-map.csv` e roteiro de gravação E10 atualizado, com as faixas T.
- **E8** — Pendências do autor: URL real e modo de acesso em corgly.app, contato de errata, ISBN (ou retirada), locutores, nomes dos personagens, QR.
- **E9** — Saída dos testes (§8) antes e depois, e folhas de contato do PDF final.

## 10. ORDEM DE EXECUÇÃO

1. Rodar os testes da §8 no PDF atual (linha de base).
2. §3 limpeza de vazamentos e placeholders.
3. §4 metadados, idioma e tags; conversão das figuras tipográficas para SVG/HTML.
4. §5 conteúdo (bem, seção do cap. 1, respellings, IPA, fontes, ordem final).
5. §6 renumeração dos códigos de áudio e chips.
6. §7.3 hierarquia tipográfica e §7.4 componentes, em CSS.
7. §7.5 inventário, licença e mapeamento do banco.
8. §7.6 teste de estilo R1, escolha do gerador, folha de personagens.
9. §7.7 produção: V1 primeiro (V-01…V-10, V-12, V-13, V-15, V-16, V-20, V-23, V-24, V-26, V-28, V-29, V-33, V-35, V-38, V-40, V-44, V-47); depois V2; V3 se couber.
10. §7.9 diagramação e reflow; §7.10 QA visual.
11. Testes §8; correções; PDF final.
12. Entregáveis E1–E9.

## 11. CHECKLIST FINAL

- [ ] T-LEAK e T-PLACEHOLDER = 0 ocorrências
- [ ] Title correto, /Lang en-US, Author, PDF marcado, `lang="pt-BR"` nos trechos portugueses
- [ ] Nenhum link para `caminho-a-definir`; p5 órfã eliminada
- [ ] bem = [bẽj̃] BẼY
- [ ] Seção do cap. 1 reescrita; IMG01 removida; V-12 no lugar
- [ ] Respellings conforme a regra das átonas
- [ ] IPA a 0,9 em; chave de símbolos no glossário
- [ ] Wikipedia trocada; fontes renumeradas e linkadas
- [ ] "What to do next" antes das Sources, como roteiro
- [ ] Códigos ▶ em ordem, sem lacunas, colados ao item; chips padronizados; faixas T
- [ ] Hierarquia tipográfica de 4 camadas em todos os exemplos
- [ ] Aberturas ilustradas nos 9 capítulos e no apêndice
- [ ] Cartões de pares (caps. 3–4) e de falsos amigos (cap. 2)
- [ ] Padaria em quadrinhos; chat × e-mail; decodificador de recusa; três versões refeitas
- [ ] Have → 3 formas; ser/estar/ficar em vinhetas; acento em blocos; repetição espaçada refeita
- [ ] Figuras tipográficas em SVG/HTML, texto ≥ 8 pt, ≤ 15% de vazio
- [ ] Banco inventariado, licenças checadas, objetos harmonizados
- [ ] Um único gerador para o R1; personagens consistentes; zero texto gerado nas imagens
- [ ] `provenance.json` e alt text completos
- [ ] Páginas ≤ 185; nenhuma página órfã
- [ ] Pacote de revisão humana atualizado; pendências do autor listadas
