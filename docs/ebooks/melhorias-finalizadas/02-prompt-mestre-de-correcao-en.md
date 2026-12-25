# PROMPT MESTRE DE CORREÇÃO — *Brazilian Portuguese for English Speakers: A Strategy Guide for False Beginners*

> Copie tudo a partir daqui para uma nova conversa e anexe os mesmos arquivos da auditoria: o PDF, os 11 Markdown de conteúdo (`credits.md` — que na verdade contém "How to use this book" —, `01-…` a `09-…`, `appendix.md`), `outline.md`, `research.md`, `images-plan.md` e, se houver, os HTML/CSS e a pasta de ilustrações usados para gerar o PDF.

---

## 0. COMO VOCÊ DEVE TRABALHAR

Você é a equipe de revisão executiva deste eBook. Uma auditoria independente já localizou os problemas abaixo, com página do PDF, arquivo-fonte, trecho original, correção e critério de aceitação. **Sua tarefa é executar as correções, verificar cada uma e entregar os arquivos corrigidos.** Não refaça a auditoria do zero e não reescreva o livro inteiro.

Regras invioláveis:

1. **Fonte de verdade.** Os arquivos Markdown são a fonte do texto. A prosa do PDF atual bate frase a frase com os .md (já verificado); as divergências estão nos links e nas figuras. Corrija nos .md (e no HTML/CSS ou na geração das figuras) e regenere o PDF. Nunca edite só o PDF.
2. **Não mexa no que está certo.** Cada seção traz uma lista "PRESERVAR". Não troque exemplos corretos, não reescreva parágrafos bons e não mude a estrutura de capítulo (objetivos → explicação → box de inglês não americano → box de espanhol → "Where to spend your time" → autoteste → gabarito → "Come back").
3. **Toda mudança se propaga.** Ao alterar uma palavra, transcrição, regra, número ou figura, procure **todas** as ocorrências relacionadas (capítulo, tabela, figura, autoteste, gabarito, apêndice, "Verb patterns", `research.md`, `images-plan.md`) e atualize todas. Use busca textual em todos os arquivos. A §36 traz os scripts.
4. **Sem invenção.** Não invente fontes, números, páginas, citações, normas linguísticas nem aprovações humanas. Se não puder verificar uma afirmação, mantenha a afirmação mais fraca que a fonte sustenta, ou remova-a, e registre no relatório de pendências.
5. **Variação não é erro.** Formas regionais e de registro informal são contextualizadas, não "corrigidas".
6. **Marque o que depende de humano.** Toda frase em português nova ou alterada entra numa lista "para revisão nativa" com o motivo, e toda transcrição nova entra numa lista "para revisão fonética".
7. **Status de evidência.** No relatório final, marque cada item como *corrigido*, *corrigido — pendente de validação humana*, *não alterado (justificativa)* ou *bloqueado (motivo)*.

---

## 1. CONTEXTO E MISSÃO

- **Produto:** eBook em PDF (140 × 210 mm, 140 páginas, gerado com WeasyPrint 69 a partir de HTML/Markdown), em inglês, que ensina português brasileiro a adultos falantes de inglês.
- **Título na capa:** *Brazilian Portuguese for English Speakers* — subtítulo *A Strategy Guide for False Beginners* — autor Pedro Corgnati.
- **Estrutura:** "How to use this book" (p2–8) → Contents (p9) → Cap. 1 Close and Far (p10) → Cap. 2 Cognates and False Friends (p22) → Cap. 3 Three Contrasts (p36) → Cap. 4 Meaning vs Accent (p48) → Cap. 5 Grammar Traps (p61) → Cap. 6 How Brazilians Actually Talk (p77) → Cap. 7 Politeness, Refusals and Work (p89) → Cap. 8 Optional Spanish Track (p101) → Cap. 9 Error Deck (p111) → Appendix (p123), com Sources a partir da p132.
- **Missão:** levar o livro a um padrão comercial premium: correto, consistente, verificável, agradável de estudar e com acabamento profissional, sem mudar a proposta (guia estratégico e contrastivo, não gramática completa nem preparatório de exame).
- **Decisão do autor já tomada — ÁUDIO COMPLEMENTAR:** o livro **terá áudio complementar**, disponível na plataforma **corgly.app**. Isso muda a política original (`outline.md`: "Audio: out of scope… never promises audio files or QR codes"). Tudo o que o livro diz hoje sobre "no audio" precisa ser reescrito conforme a **§4A**.

## 2. OBJETIVO EDITORIAL

Ao final, um comprador exigente deve encontrar: zero erros de conteúdo que ensinem algo falso; IPA, respelling e figuras coerentes entre si; fontes confiáveis e links funcionando; **áudio complementar em corgly.app com vozes nativas, ligado a cada exemplo-chave por um código de faixa**; uma voz editorial confiante, clara e calorosa, sem metacomentário defensivo; páginas legais completas; capa em alta resolução; PDF acessível.

## 3. PÚBLICO-ALVO (manter e explicitar)

Adulto falante de inglês (americano, britânico, australiano, canadense, irlandês, escocês…), "false beginner": já teve contato com app, aula ou viagem, lê frases simples, mas não sustenta uma conversa. Estuda sozinho, sem professor.

**Ação:** definir o termo uma vez, em "How to use this book", no primeiro parágrafo (p2). Texto sugerido:

> "This book is for *false beginners*: you have met Portuguese before — through an app, a class or a trip — and you can read a few phrases, but you cannot yet hold a conversation."

Aceitação: a expressão "false beginner(s)" aparece definida antes do primeiro uso no miolo, e a capa e a definição usam o mesmo termo.

---

## 4. PROBLEMAS CRÍTICOS (P0) — corrigir primeiro

### P0-01 · Ausência de revisão humana especializada (bloqueia a venda)

- **Onde:** `credits.md` → "How this book was made" (PDF p8): *"No linguist, phonetician, teacher or editor has reviewed this book. That review is still pending…"*; "Examples, respelling and audio" (p6–7): *"They have not had a separate native-speaker review."*; Cap. 3 (p37): *"Neither has been confirmed as a dictionary pronunciation."*; `research.md` → "Pending native-speaker review".
- **Problema:** um livro de idioma pago que declara não ter sido revisado por nenhum especialista perde a confiança do comprador e corre risco de pedidos de reembolso. A honestidade está certa; o que falta é a revisão.
- **Ação (você não pode concluir sozinho):**
  1. Gere o pacote de revisão humana (§40, entregável E6): uma lista de todas as frases em português, respellings e transcrições IPA, com página, para (a) um revisor nativo de PT-BR com formação em linguística ou ensino de PLE, (b) um foneticista e (c) um revisor nativo de inglês.
  2. **Não altere** a seção "How this book was made" para afirmar uma revisão que não aconteceu. Deixe uma versão condicional pronta, marcada `[USAR SOMENTE APÓS A REVISÃO]`:
     > "The Portuguese examples, respellings and phonetic transcriptions were reviewed by [name, credentials], a native speaker of Brazilian Portuguese, and [name, credentials]. The English text was edited by [name]. Errors that remain are the author's; report them at [contact]."
  3. Enquanto a revisão não acontece, reduza as declarações de não revisão a **uma única nota** em "How this book was made" e remova as repetições das p6–7 e p37.
- **Aceitação:** existe o pacote de revisão; existe o texto condicional; a declaração atual aparece em um só lugar; o relatório final marca este item como *bloqueado até a revisão humana*.

### P0-02 · Gabarito errado — "an old map"

- **Onde:** `05-…md`, autoteste Q8 e gabarito 8 (PDF p74 e p75).
- **Original (gabarito):** *"O mapa antigo, or O mapa é antigo. Mapa is masculine too."*
- **Problema:** "an old map" é indefinido → **um mapa antigo**. *O mapa é antigo* significa "the map is old"; *o mapa antigo* significa "the old map". O gabarito ensina a correspondência errada.
- **Correção:** Q8: manter "Write 'an old map' with the article and the adjective." Gabarito:
  > "Um mapa antigo. Mapa is masculine, so the article is um and the adjective is antigo. (O mapa é antigo means 'the map is old'.)"
- **Propagar:** procurar "mapa" em todos os arquivos (cap. 5, p69, já menciona *o mapa*; manter).
- **Aceitação:** nenhuma ocorrência de "O mapa antigo" como resposta para "an old map".

### P0-03 · Tradução errada — *pão na chapa*

- **Onde:** `06-…md`, "One more exchange, at a bakery" (PDF p81).
- **Original:** *"Bom dia. Um pão na chapa, por favor. Good morning. A grilled cheese roll, please."* e *"É o pão na chapa quente. It's the bread on the hot plate."*
- **Problema:** pão na chapa é pão francês com manteiga tostado na chapa, sem queijo (com queijo seria *misto quente*). Um estudante que memorizar isso vai pedir a coisa errada.
- **Correção:**
  - "Bom dia. Um pão na chapa, por favor. — Good morning. A buttered roll toasted on the griddle, please."
  - Resposta à pergunta *O que significa "na chapa"?*: "É pão com manteiga, tostado na chapa. — It's bread with butter, toasted on the griddle." (*chapa* = griddle / flat-top grill.)
- **Aceitação:** "grilled cheese" não aparece em nenhum arquivo.

### P0-04 · Figura IMG08 contradiz o texto

- **Onde:** IMG08, p63 (`img08-ch05-ser-estar-decision-sketch.png`); `images-plan.md`.
- **Problema:** a coluna **ESTAR** contém "A place on the map: Onde fica a clínica?". *Fica* é **ficar**, e o texto da mesma página e o apêndice ("Where a place is, or a change → Onde fica a clínica?") dizem que localização de lugar é *ficar* (ou *ser*). A figura ensina o contrário do texto.
- **Correção — novo conteúdo da figura (título riscado "permanent / temporary" pode ficar):**
  - Coluna 1 · **SER or FICAR — where a place is, how far it is:** "O aeroporto é longe do centro." / "O aeroporto fica longe do centro." / "Onde fica a clínica?"
  - Coluna 2 · **ESTAR — where a person is right now:** "Estou no aeroporto agora." / "Onde você está?"
  - Recortar o espaço vazio inferior (hoje ~40% da imagem).
  - Legenda: "Where a place is, or how far it is: ser or ficar. Where a person is right now: estar. 'Permanent versus temporary' does not decide it."
- **Propagar:** `images-plan.md` linha IMG08; texto alternativo (§33).
- **Aceitação:** *Onde fica* aparece apenas na coluna SER/FICAR; o texto da figura bate letra por letra com o capítulo.

### P0-05 · Explicação gramatical errada — imperfeito do subjuntivo

- **Onde:** `05-…md`, subseção "Quando and se" (PDF p65).
- **Original:** *"A guess about a past that did not happen uses a different form, the imperfect subjunctive. … Se eu tivesse tempo, eu iria. If I had time, I would go."*
- **Problema:** *Se eu tivesse tempo, eu iria* é hipótese sobre o **presente ou futuro** (algo que não é verdade agora). O passado que não aconteceu seria *Se eu tivesse tido tempo, eu teria ido*.
- **Correção:**
  > "A condition that is not true now — 'if I had time (but I don't)' — uses a different form, the imperfect subjunctive. Recognize it; you do not need to produce it yet.
  > - Se eu tivesse tempo, eu iria. If I had time, I would go. In speech you will often hear eu ia instead of eu iria. Tivesse is not tiver."
- **Propagar:** gabarito 3 do cap. 5 (p75: "Se eu tivesse tempo is a different form, for recognition only" — manter, mas sem a ideia de "passado"); "Iria is the 'would' form of Chapter 7" pode ficar.
- **Aceitação:** nenhum trecho associa *Se eu tivesse tempo* a "a past that did not happen".

---

## 4A. ÁUDIO COMPLEMENTAR EM corgly.app (decisão do autor — implementar em todo o livro)

O livro é centrado em pronúncia e audição (caps. 3 e 4 são o núcleo), mas hoje repete em vários lugares que não tem áudio. O autor decidiu oferecer **áudio complementar na plataforma corgly.app**. O PDF continua sendo um arquivo único: o áudio fica fora dele, na plataforma, e o livro remete a ele.

### 4A.1 Regras

1. **Não invente detalhes da plataforma.** Você sabe apenas: o áudio é complementar e fica em **corgly.app**. Endereço exato das páginas, se o acesso é gratuito ou exige código de compra, login, formato de arquivo, download ou streaming, apps: **tudo isso é `[A DEFINIR PELO AUTOR]`**. Use placeholders visíveis e liste-os na pendência E8. Não escreva "free", "download", "app" nem "lifetime access" sem confirmação.
2. **Não publique promessa sem entrega.** O PDF final só pode remeter ao áudio quando as faixas estiverem no ar e os links testados (T-AUDIO, §36). Se o livro precisar sair antes, gere a versão com os placeholders marcados e trate a publicação como **bloqueada** até o áudio existir.
3. **O livro continua utilizável sem áudio.** Os respellings, o IPA e as instruções permanecem; o áudio é o modelo que o leitor ouve antes de falar.
4. **O áudio é gravação de nativos, não revisão linguística.** Gravar não substitui a revisão de P0-01. Mas peça aos locutores que sinalizem qualquer frase que não diriam assim; essas observações entram no pacote E6.

### 4A.2 Sistema de referência no livro

- **Código de faixa** ao lado de cada item gravado, no formato `▶ A{capítulo}.{número com dois dígitos}` (ex.: `▶ A3.04`; apêndice `▶ AX.07`; front matter `▶ A0.01`). O código é o mesmo no livro, na plataforma e no roteiro de gravação.
- **Um link por capítulo**, não um por palavra: no início de cada capítulo com áudio, uma linha curta, por exemplo:
  > "▶ Audio for this chapter: corgly.app/[caminho-a-definir] — tracks A3.01–A3.18."
  O link é clicável no PDF, com texto de link descritivo (não "click here").
- **QR code:** opcional. O livro hoje diz "there are no QR codes"; essa frase sai de qualquer forma. Se o autor quiser QR (útil para quem imprime), um por capítulo, ao lado do link, com o mesmo destino. Decisão do autor: registrar em E8.
- O ícone ▶ precisa existir na fonte usada (ou ser um SVG inline) e ter texto alternativo "Audio track".

### 4A.3 O que gravar — roteiro mínimo (entregável E10)

Produza um **roteiro de gravação** em planilha ou Markdown com: código da faixa · texto em português exato · tradução · respelling · IPA (quando houver) · página · velocidade · vozes · observação. Conteúdo mínimo:

| Capítulo | Itens a gravar |
|---|---|
| 0 · How to use | Frases de "When you do not understand" (9) e "Before you start" (formas do presente; *obrigado/obrigada*) |
| 1 | Todos os exemplos da chave de respelling (casa, mesa, você, aqui, como, tudo, obrigado/obrigada, importante, mão, mau, chá, já, filho, ninho, caro, rua) |
| 2 | Os 10 falsos amigos e o par "say this instead" (pretender/fingir, puxar/empurrar…), as frases-exemplo e os 4 chunks (Tudo bem?, Pois é, Tanto faz, Dar uma olhada) |
| 3 | **Todos os pares mínimos** (pato/bato, tom/dom, cola/gola, avô/avó, pôde/pode, sede/sede, mão/mau, lã/lá, não, bem, bom, cama, menina) e cada palavra isolada |
| 4 | caro/carro, para, três, os dois, desde, mesmo, Brasil, sol, mal, cidade, tarde, noite, tudo, sábia/sabia/sabiá, o exemplo de vogal pretônica (§12.6), frases dos três passos (Para mim. Três reais. O carro é novo.) e os exemplos regionais (r em coda; s do Rio) |
| 5 | Frases-exemplo de ser/estar/ficar, quando/se, *present perfect*, gênero, *tem/há/havia/teve*, preposições |
| 6 | Tabela de formas curtas (book form **e** spoken form), marcadores, os diálogos em dois registros e a cena da padaria (com a tradução corrigida — P0-03) |
| 7 | Pedidos (poderia, gostaria, queria, pode), recusas, as "três versões" e os diminutivos |
| 8 | cada, lado, fogo (lento e rápido) e os pares de vogais |
| 9 | Exemplos de cartões com som e o mixed review |
| Apêndice | Pares para o ouvido, survival phrases, verb patterns |

Especificações de gravação:
- **Várias vozes.** Pelo menos 3–4 falantes nativos de PT-BR, homens e mulheres. Para os pares mínimos dos caps. 3 e 4, cada par em **pelo menos 3 vozes**. É o método do próprio livro: ouvir o mesmo contraste em várias vozes antes de falar [F34]. O texto do cap. 3 pode passar a remeter diretamente a essas faixas.
- **Sotaque de referência.** Fala brasileira ampla. Indique na plataforma e no roteiro a região de cada locutor. As faixas que ilustram variação (r em coda, s do Rio) usam locutores das regiões correspondentes e dizem isso.
- **Duas velocidades** para frases: lenta e natural. Palavras isoladas: natural, com pausa.
- **A transcrição já está no livro.** Cada faixa remete à página; a plataforma deve mostrar o texto de cada faixa (acessibilidade).
- **Ordem:** gravar só depois de concluídas as correções de conteúdo (§4, §7–9, §12–13), para não gravar versões erradas (*pão na chapa*, *livraria*, *tarde*, *Vou pretender…*).
- **Coerência:** se o áudio de um locutor divergir do respelling ou do IPA (ex.: r em coda, glide em *bom*), não "corrija" o locutor nem a transcrição sozinho: registre para a revisão fonética e ajuste a nota de variação.

### 4A.4 Reescrever todas as afirmações de "no audio" (inventário completo)

| Arquivo | Pág. PDF | Original | Nova redação (ajustar ao código real das faixas) |
|---|---|---|---|
| `credits.md` → "Examples, respelling and audio" | p7 | "There is no audio in this book, and there are no QR codes. Hear the word in a Brazilian voice before you trust the respelling. The appendix names free materials…" | "Companion audio, recorded by native speakers of Brazilian Portuguese, is available at corgly.app [access details: A DEFINIR]. A ▶ code next to an example (▶ A3.04) is its track number. Listen first, then read the respelling, then say the word. The appendix lists more free listening materials." |
| `01-…md` → "What this book is…" (lista de limites) | p13 | "There is no audio and no QR code. You get the word on the page and a respelling. Real Brazilian speech has to come from somewhere else. The appendix names free materials." | Tirar o item da lista de limites e acrescentar ao que o livro oferece: "Companion audio at corgly.app: every key word, pair and dialogue, recorded by several Brazilian voices." A lista de limites passa a ter dois itens (sem promessa de exame; sem meta numérica de vocabulário) |
| `01-…md` → autoteste Q10 e gabarito 10 | p19–20 | "Name two things this book does not give you…" / "Any two of these: no audio, no QR codes, no exam preparation, no numeric vocabulary target…" | Q10: "Where do you hear a new word before trusting its respelling, and what does a ▶ code tell you?" Gabarito: "In the companion audio at corgly.app; the ▶ code is the track number." (Ou substituir por um item de uso, conforme §14.1) |
| `03-…md` → "After this chapter you can" | p36 | "…Hearing any of this takes a Brazilian recording. This book does not grade your ear." | "…and hear each pair in the companion audio (tracks A3.xx), then check yourself with the listening quiz at the end of the chapter." |
| `03-…md` | p36 | "This book has no audio. The voices have to be real Brazilian speakers, in whatever recordings you choose. What you get here is the map of what to listen for." | "Every pair in this chapter is in the companion audio at corgly.app, in at least three Brazilian voices. This chapter is the map; the audio is what you listen to." |
| `03-…md` → "How to train the three contrasts", passo 1 | p42 | "This book has no audio, so those voices come from the materials in the appendix, or from another recording you have checked." | "Use tracks A3.xx–A3.xx, where each pair is recorded in several voices." |
| `03-…md` → "Where to spend your time" | p45 | "…hear it in a Brazilian recording, then say it." | "…hear it in the companion audio, then say it." |
| `03-…md` → autoteste (introdução e Q10) | p45–47 | "This is a written check. It does not measure what you can hear." / gabarito 10: "Hearing the pair takes a Brazilian recording. This book does not contain one." | Introdução: manter o autoteste escrito e **acrescentar um teste de audição** (§4A.5). Gabarito 10: "…To hear the pair, use tracks A3.xx." |
| `04-…md` → passos de treino | p55 | "The voices have to be real Brazilian speakers. This book has no audio." | "The companion audio has every example in this chapter (A4.xx)." |
| `04-…md` → gabarito 8 | p59 | "This book has no audio, so the voices come from elsewhere." | "Listen to the companion audio first (A4.xx)." |
| `06-…md` → introdução | p77 | "This book has no audio. The open materials at the end of the chapter are where you go to hear the forms. The respellings are first shapes." | "The forms and dialogues in this chapter are in the companion audio (A6.xx), at a slow and a natural speed. For more conversation, use the open materials in the appendix." |
| `08-…md` → "The drill" | p105 | "This book has no audio. Use your own ear. When you can, use a Brazilian speaker's reaction." | "Compare yourself with tracks A8.xx. When you can, get a Brazilian speaker's reaction too." |
| `09-…md` → "A sound, including stress" | p113 | "Listen before you say it. This book has no audio. Use a Brazilian recording from the appendix, then your own." | "Listen before you say it: the track code is on the card's back. Then record yourself and compare." (e acrescentar o código ▶ ao verso dos cartões de som) |
| `appendix.md` → "Speech you can actually hear" | p128 | "…This book still has no audio of its own." | "The book's own audio is at corgly.app; these open materials add longer conversations." |
| `appendix.md` → "If you want a commercial audio course" | p129 | Seção sobre Pimsleur [F110] "as a contrast with this book, which has transcription and no audio" | **Remover a seção e a fonte [F110]** (perdeu a razão de existir); renumerar as fontes (§20) |
| `appendix.md` → "How to listen when this book has no audio" | p129 | Título e passos 1–5 | Retitular **"How to use the companion audio"**: 1) open the chapter's page on corgly.app; 2) play the track, read the line, mark stress and nasal vowels; 3) repeat, record yourself, compare — one sound per pass (Chapter 4's three steps); 4) for longer conversations, use the open materials above; 5) if you cannot hear a difference, replay the pair in another voice before you ask a speaker |
| `outline.md` | — | "Audio: out of scope…"; C4 "Hearing them requires a Brazilian recording the PDF does not contain" | Atualizar a política: "Audio: companion audio on corgly.app; the PDF references tracks by code; links verified before release." Atualizar C4 |
| `research.md` / `images-plan.md` | — | — | Registrar a decisão; se usar QR ou ícone, adicionar ao plano de imagens como elemento editorial (categoria D) |

Depois da reescrita: o box de "How this book was made" (P0-01) continua tratando só da revisão humana; o áudio entra nos créditos (§35).

### 4A.5 Exercícios de audição (agora possíveis)

Com o áudio, os caps. 3 e 4 podem medir o que ensinam. Acrescente ao fim de cada autoteste desses capítulos um bloco curto **"Listening check"** (5 itens), com gabarito:
- Cap. 3: "Play A3.xx. You will hear one word from each pair. Write which one: pato or bato? avô or avó? mão or mau? pôde or pode? lã or lá?" — a faixa de teste usa uma ordem diferente da faixa de treino, e o gabarito traz a ordem.
- Cap. 4: "Play A4.xx. Write caro or carro; mark the stress you hear: sábia, sabia or sabiá."
- Opcional no apêndice: uma faixa de teste misto.
Isso substitui a frase "This book does not grade your ear". Ajustar os objetivos "After this chapter you can" dos caps. 3 e 4.

### 4A.6 Aceitação

- Nenhuma ocorrência de "no audio", "has no audio", "no QR code(s)", "does not contain one" ou "does not grade your ear" (T-BANNED).
- Todo item da tabela da §4A.3 tem código ▶ no livro e linha no roteiro E10.
- Cada capítulo com áudio tem um link para corgly.app que funciona (T-AUDIO) ou, antes do lançamento do áudio, um placeholder `[A DEFINIR]` listado em E8.
- Nenhum detalhe de acesso (grátis, download, login) afirmado sem confirmação do autor.

---

## 5. PRESERVAÇÃO DOS PONTOS FORTES (não alterar sem motivo listado neste prompt)

- O par de rótulos "changes meaning / accent only" como **ordem de estudo**, com o acento tônico do lado do significado.
- Os pares mínimos *pato/bato, tom/dom* (exceto a transcrição — §12), *cola/gola, avô/avó, pôde/pode, sede/sede* (*thirst* = [e]; *headquarters* = [ɛ] — já corretos, não inverter), *mão/mau, lã/lá, caro/carro, sábia/sabia/sabiá*.
- A tabela do futuro do subjuntivo (p65–66), que está correta.
- As três formas do *present perfect* (p66–67) e os cartões correspondentes do cap. 9.
- Ser/estar/ficar por tipo de frase; explicação de *Onde você fica?*.
- Cap. 6: tabela de formas reduzidas, *cadê* ≠ *onde está*, *vamo* = VÃ-moo, mapa de *você/cê/o senhor/tu*, rotina semanal de reescrita.
- Cap. 7: futuro do pretérito como polidez; recusa velada como possibilidade, verificada uma única vez; as "três versões".
- Cap. 9: baralho pequeno, intercalação só de pares parecidos, pedido de correção implícita.
- Identidade visual (paleta, EB Garamond 11 pt no corpo, títulos, boxes coloridos), marcadores do PDF e sumário clicável.
- Escopo honesto: sem promessa de exame, sem meta numérica. O áudio deixa de ser uma limitação (§4A), mas deve ser descrito com a mesma exatidão: só o que a plataforma realmente oferece.
- O princípio de declarar a direção dos estudos (brasileiros aprendendo inglês), em formato mais enxuto (§6.3).

---

## 6. CORREÇÕES DA ESCRITA EM INGLÊS

### 6.1 Variedade de inglês

Hoje o livro mistura variedades: "film" (p3, p6) e "movie" (cap. 5, 9); "bookshop" (cap. 2) e "line" (p70), "downtown" (p79). **Adote inglês americano** (o mercado principal e o vocabulário predominante no livro), com ortografia americana, e mantenha as notas de pronúncia para outras variedades.
- Trocar "film" → "movie" nas p3 e p6, ou o contrário, mas de forma consistente com o cap. 5 e o cap. 9 (*Já vi esse filme* = "I've seen this movie").
- "bookshop" → "bookstore" (cap. 2 tabela, frases e autoteste; apêndice).
- Aceitação: busca por film/movie, bookshop/bookstore, queue/line retorna uma só variedade.

### 6.2 Voz editorial — o problema sistêmico mais visível

**Diagnóstico medido:** "is not a" aparece 42 vezes no PDF; frases negativas defensivas em série ("It is not a portrait of Americans, and it is not a claim that… It is not an instruction to…" — p89); metacomentário sobre o que a fonte mede repetido no texto, no autoteste e no gabarito; frases curtas e imperativas em sequência, que dão ritmo mecânico; fórmulas crípticas.

**Regras de estilo (aplicar no livro todo):**
1. **Uma ressalva por afirmação, no lugar certo, uma vez.** Se o limite de um estudo foi dito no texto, não o repita no autoteste nem no gabarito.
2. **Afirme o que é, não liste o que não é.** No máximo uma negação por parágrafo, salvo quando o contraste for o próprio ensino (por exemplo, falsos cognatos).
3. **Varie o ritmo:** combine frases curtas com frases médias e use conectivos (because, so, which is why, while).
4. **Troque fórmulas internas por linguagem clara:** "the converter / the brake", "first shape", "sketch", "decoder entry", "Read for the move", "the far part", "not a museum", "This chapter is the reconfiguration". Uma metáfora pode ficar se for explicada na primeira ocorrência; as demais devem ser claras sozinhas.
5. **Tom:** professor experiente, caloroso e direto. Nem manual técnico, nem advogado.
6. **Generalizações:** revise "always/never/every/no one/any variety". Exemplo: p38, "have no puff in any variety of English" → "have little or no puff in English".

**Reescritas obrigatórias (localizadas):**

| Local | Original | Sugestão |
|---|---|---|
| Capa | "Cognates, the sounds that change the word, the grammar English sets, and the Portuguese people actually say." | "Cognates and false friends, the sounds that change meaning, the grammar traps English sets, and how Brazilians really talk." (o original pode ser lido como "o povo português") |
| p4 | "Read for the move." | "Read each section for one thing you can use: a Portuguese phrase to say, an English habit to avoid, or a pair of sounds to listen for." |
| p10 | "Spend the early hours on the far part." | "So spend your first hours on what is far: everyday phrases and sounds." |
| p10 | "…then stall in conversation while the grammar rules land quickly." | "…and then stall in conversation, even though the grammar turns out to be manageable." (retira afirmação sem fonte) |
| p11–12 | Parágrafo do "83%" ("That share is a count… The figures count words. The step from those counts to speaking is this book's reading of them, not a claim the source makes.") | "The everyday core is different. About 83% of the most frequent English words are native English words, not French or Latin ones [F10] — words like *get, want, take, home*. They have no Portuguese twin, which is why a Portuguese news article can feel half-familiar while a chat at a bus stop does not. (The percentages describe English vocabulary; the link to conversation is this book's inference.)" — **sujeito à verificação do número na §20** |
| p18 | "A right answer does not have to repeat a percentage." | remover |
| p89 | "That is a documented mismatch of readings in that project. It is not a portrait of Americans, and it is not a claim that Brazilians share one social style. It is not an instruction to stop being clear." | "That was one project's finding, not a portrait of all Americans or all Brazilians — and it is no reason to stop being clear." |
| p93 | "…the closeness between the people talking, not the speaker's self-confidence." | "…the closeness between the people talking." (a menção a self-confidence vem de uma tradução errada de "confiança") |
| p82 | "Two percentages in this chapter measure different things. They do not contradict each other." | Integrar: "Two studies point the same way, measuring different things." |
| p101 | "This chapter is the reconfiguration." | "This chapter helps you retune your Spanish habits for Portuguese." |
| p103 | "Keep five or six lines, not a museum." | "Keep the list short — five or six lines." |
| p122 | "The chapter is not the practice. The cards are." | "The cards, not the chapter, are your practice." |

**Amostra-modelo de reescrita de ritmo (p13; usar como referência de tom):**
- Original: "Stress GAH. Keep every vowel still. Portuguese vowels do not slide the way English vowels do. The 'oh' of 'go' has a w-like slide at the end. A Portuguese o does not."
- Sugestão: "Put the stress on GAH and keep every vowel steady. English vowels tend to glide — the 'oh' in *go* ends with a little w — but Portuguese vowels hold still from start to finish."

**Aceitação da §6.2:** "is not a" ≤ 12 ocorrências no livro (de 42); nenhum parágrafo com mais de uma negação defensiva; as metáforas internas listadas foram explicadas ou removidas; um revisor nativo de inglês confirma a fluidez em amostras dos caps. 1, 4 e 7 (registrar como pendência humana).

### 6.3 Ressalvas de direção dos estudos e de "fonte secundária"

Hoje elas aparecem no texto, no autoteste e no gabarito (exemplos: [F24] nas p38, p114, p126; 93% nas p51 e p58; "not a quota" ×3). **Regra:** a ressalva aparece **uma vez**, junto da primeira menção ao número, em no máximo uma frase. Exemplo (p38): "These measurements come from Brazilians learning English — the reverse of your situation — so treat them as a rough guide." Retire as repetições nos gabaritos (p46, p58, p59, p75, p87, p99–100, p108–109, p120).

### 6.4 Boxes de espanhol — boilerplate repetido

A frase "If Spanish is also yours, you will reach for it while you learn Portuguese, whether you learned Spanish or English first [F62]" aparece **9 vezes** (caps. 1–9), e a frase sobre o b, d, g "soft" aparece em quase todos os boxes. **Ação:** manter a frase completa só no cap. 1 e no cap. 8. Nos demais boxes, abrir direto com "Three traps in this chapter:". Retirar dos boxes dos caps. 2, 5, 6, 7 e 9 o parágrafo final sobre b, d, g, conforme o próprio plano (o drill fica só nos caps. 3, 4 e 8). Remover o box do cap. 8, redundante dentro do capítulo sobre espanhol ("This whole chapter is the long form. Here is the card." — p106), ou transformá-lo num resumo de três linhas sem o boilerplate.
- Aceitação: a frase de [F62] aparece ≤ 2 vezes; o drill *cada/lado/fogo* aparece só nos caps. 3, 4 e 8 e no cartão opcional do cap. 9.

### 6.5 Terminologia (glossário mínimo + uniformização)

Crie, no fim de "How to use this book", um **mini-glossário de 6 termos**, cada um com uma linha em linguagem simples: *stress*, *nasal vowel*, *tap*, *strong r*, *respelling*, *broad transcription*. E aplique:
- "coda" aparece nas figuras IMG06 e IMG07 e nunca no texto → nas figuras, trocar por "end of syllable" ("l at the end of a syllable", "s at the end of a syllable").
- puff / aspiration / voice onset time: usar "puff" no texto; "aspiration" só no título do cap. 3 e numa linha que o defina; "voice onset time" só no parágrafo da medição.
- "would form" / "conditional" / "past future" / "futuro do pretérito": "the 'would' form" no texto, com a definição dos três nomes uma única vez (p89).
- "accent only" vs "accent-only": hífen só quando funciona como adjetivo antes de substantivo.
- tap / quick tap / flap: "tap" para o r português; "flap" só para o t do inglês americano.

---

## 7. CORREÇÕES DAS TRADUÇÕES (critério: "se o aluno memorizar e usar, a equivalência é confiável?")

| ID | Arquivo · pág. | Original | Problema | Correção |
|---|---|---|---|---|
| T1 | cap. 6 · p81 | Pão na chapa = "A grilled cheese roll" | Significado errado | §4 P0-03 |
| T2 | cap. 5 · p74–75 | "an old map" → "O mapa antigo / O mapa é antigo" | Artigo e sentido errados | §4 P0-02 |
| T3 | cap. 5 · p63 | "Fica quieto. Stay still." | *Quieto* aqui é sobretudo "quiet" | "Fica quieto. — Be quiet / Keep still." |
| T4 | cap. 6 · p83 | "Fica aqui, né? It stays here, right?" | "Stays" engana | "Fica aqui, né? — It's around here, right?" (ou trocar por *É aqui, né?*) |
| T5 | cap. 6 · p77–81 | Tabela: *tá* = "is, are"; depois "Tá, então a gente espera" | Falta o sentido "OK" | Acrescentar na tabela: "tá — also 'OK' on its own: Tá, then. = OK." e glosar a linha do diálogo: "Tá, então a gente espera. — OK, so we'll wait." |
| T6 | cap. 9 · p114 | "Você vem no sábado?" → "Gostaria muito, mas **hoje** não vai dar." | Incoerência temporal | "Gostaria muito, mas no sábado não vai dar." (ver também §8 sobre "Gostaria muito") |
| T7 | cap. 2 · p27 | "Preciso de alguém para ajudar. I need someone to assist." | Inglês forçado | "Preciso de alguém para me ajudar. — I need someone to help me." (o ensino está em "to assist → ajudar") |
| T8 | cap. 2 · p27 e p33; apêndice | "Eu como peixe eventualmente. I eat fish now and then." | Correto, mas *eventualmente* nesse sentido é mais formal; o comum é *de vez em quando* | Acrescentar: "In everyday speech, *de vez em quando* is more common for 'now and then'." |
| T9 | cap. 7 · p91; cap. 9; apêndice | "Só para eu me organizar: é um sim, ou ainda não dá? — Just so I can plan: is it a yes, or does it still not work?" | "É um sim" soa decalcado do inglês | Propor ao revisor nativo: "Só pra eu me organizar: vai dar ou não?" ou "…: você consegue ou não vai dar?" Manter a atual até a validação; registrar como pendência |
| T10 | cap. 7 · p95 etc. | "Gostaria muito, mas hoje não vai dar. — I'd really like to, but today won't work." | Correto, um pouco rígido na fala | Acrescentar a variante oral: "Bem que eu queria, mas hoje não vai dar." Validar com nativo |
| T11 | cap. 5 · p65 | "Se eu como peixe, eu fico bem. If I eat fish, I'm fine." | Natural mas semanticamente estranho ("fico bem" = "I feel fine"?) | Trocar por "Se chove, a gente fica em casa. — If it rains, we stay home." (condição geral) |
| T12 | cap. 6 · p79 | "Pois é … close to 'tell me about it'" (cap. 2) | Correto, incompleto | Acrescentar "or 'exactly / yeah, right'" |

Regras gerais de tradução: toda frase em português tem tradução idiomática, não literal; quando houver equivalência imperfeita, uma frase curta explica a diferença; frases de registro informal recebem tradução informal ("You going?", "OK"); frases formais, tradução formal.

Aceitação: T1–T12 aplicadas e propagadas; nenhuma tradução nova sem entrar na lista de revisão nativa.

---

## 8. CORREÇÕES DO PORTUGUÊS BRASILEIRO (naturalidade e registro)

1. **Frases de teste pouco naturais (P1-12).**
   - Cap. 2, autoteste Q1 (p33) e gabarito 1: "Read: Vou pretender viajar em maio." → "Read: Pretendo viajar em maio." Gabarito: "The speaker intends to travel in May [F39]. To pretend is fingir."
   - Cap. 9, autoteste Q4 (p119) e gabarito 4: "Read: Atualmente vou pretender viajar." → "Read: Atualmente eu trabalho em casa, mas pretendo voltar para o escritório." Gabarito: "At the moment I work from home, but I intend to go back to the office. Atualmente is 'currently', not 'actually' (na verdade). Pretender is 'to intend'; 'to pretend' is fingir."
2. **Assistir (P2-06)** — cap. 2 (p25–28), apêndice (p123): manter *assistir a um filme* como forma escrita e cuidada e acrescentar uma frase: "In everyday speech most Brazilians say *assistir o filme*, without a. Both are understood; use *assistir a* in careful writing." (Coerente com a postura do livro de não chamar a fala de erro.)
3. **Existencial no passado (P2-07)** — cap. 5 (p70) e gabarito 9 (p76): acrescentar "In speech you will also hear *teve*: Teve uma fila grande ontem. *Havia* is more common in writing." Verificar [F72] antes de manter "haver is favored in the past"; se a fonte se referir à escrita, dizer isso.
4. **Polidez cotidiana (P2-08)** — cap. 7, depois de *Gostaria de um café* (p90): acrescentar "In a café or shop, the most common polite order is *Eu queria…* — Eu queria um café, por favor. The past form here is politeness too." Propagar para o apêndice "Verb patterns" (uma linha) e opcionalmente para o autoteste 9.
5. **Obrigado/obrigada (P1-15)** — cap. 1, logo depois de "obrigado = o-bree-GAH-doo" (p13): "A man says *obrigado*; a woman says *obrigada* (o-bree-GAH-dah). The word matches the speaker, not the person you thank." Repetir em "Before you start" (p5–6) e em "Survival phrases" (apêndice p130: acrescentar a linha "Obrigado / Obrigada — Thank you (said by a man / by a woman)").
6. **Constipação (P2-19)** — cap. 8 (p104) e gabarito 3: reordenar: "In Brazil, *constipação* usually means constipation — an English look-alike too. A cold is *resfriado* (or, loosely, *gripe*). The 'cold' sense of constipação is European Portuguese [F48]." Confirmar com dicionário brasileiro.
7. **Ser/estar com distância (P1-27)** — cap. 9 (p113): "Front: the airport is far. Back: O aeroporto é longe, or O aeroporto fica longe. For a fixed distance, not estar. You will hear *Ainda está longe?* ('Are we nearly there?') when the distance is measured from where you are now."
8. **Sei lá** — cap. 6 (p79): o respelling "sê LAH" está certo para a fala rápida; acrescentar "(sei is often said like sê in fast speech)".

Toda frase nova → lista de revisão nativa.

---

## 9. CORREÇÕES GRAMATICAIS (explicações)

1. **Imperfeito do subjuntivo** — §4 P0-05.
2. **Gênero: -ma (P1-13)** — cap. 5 (p69–70) e gabarito 8. Substituir o segundo marcador por:
   > "Many nouns from Greek that end in *-ma* are masculine: o problema, o sistema, o tema, o programa, o drama, o idioma, o clima. Plenty of other words ending in -ama or -ema are feminine — a cama (bed), a fama, a chama (flame) — so the ending alone cannot decide. O mapa is masculine too."
   Gabarito 8: remover "it ends in -apa, so it is not the pattern example for -ama. The pattern examples are o drama and o programa." e deixar: "Mapa is masculine. Store the article with the noun."
3. **Acento tônico (P2-21)** — cap. 4 (p53): "One description of Brazilian Portuguese points to stress on one of the last two syllables" → "Most Brazilian Portuguese words are stressed on one of the last two syllables, but some are stressed on the third-to-last [F28]." (Verificar se [F28] sustenta "most"; senão, remover o código e deixar a regra como descrição geral.)
4. **Vogais do inglês (P1-07)** — cap. 3 (p39): "English has one sliding e, the vowel of 'day', and one sliding o, the vowel of 'go'." → "The English vowels closest to Portuguese ê and ô — the vowels of *day* and *go* — glide at the end. Portuguese has two e sounds and two o sounds, and all four stay still."
5. **Conversor de cognatos (P1-14)** — cap. 2, tabela (p23) e texto. Acrescentar três linhas e corrigir o texto:
   | English ending | Portuguese ending | Examples |
   |---|---|---|
   | -ence, -ency | -ência | science → ciência, emergency → emergência |
   | -ble | -vel | possible → possível, incredible → incrível |
   | -ty | -dade | city → cidade, university → universidade |
   - Trocar "One Portuguese spelling does not come from an English ending, and it is the one people miss. A word that ends in -vel makes its plural in -veis…" por "Words in *-vel* (from English *-ble*) make their plural in *-veis*, not *-vels*: possível → possíveis, incrível → incríveis [F11]."
   - Trocar "Learn one exception on day one. English 'difference' is diferença…" por "Learn one exception on day one: *-ence* usually becomes *-ência*, but 'difference' is *diferença*, with a cedilla — not *diferência* [F11]."
   - Verificar se [F11]/[F12] sustentam as linhas novas; se não, citar outra fonte confiável ou marcar como padrão do autor.
   - Propagar para IMG02 (§29) e para o autoteste Q10 do cap. 2.

---

## 10. CORREÇÕES SEMÂNTICAS

- *Atualmente / eventualmente / realizar / pretender / parentes / particular / oficina / assistir / livraria / puxar*: os significados estão certos. **Preservar.** Só corrigir o respelling de *livraria* (§13) e a nota sobre *assistir* (§8.2).
- *Eventually* em inglês ≠ *por fim*: correto. Manter.
- *Compromisso/educado*: corretos. Manter.

---

## 11. REVISÃO DE FALSOS COGNATOS

1. Fonte: [F12] (*Practice Portuguese*) é um site de **português europeu** ("Learn Portuguese from Portugal") e é a fonte mais citada do livro (15 citações), inclusive para *oficina* e *particular*. **Substitua [F12]** por dicionário brasileiro (Michaelis, Aulete Digital, Houaiss ou Dicio, já usado em [F39]–[F42]) para cada sentido; mantenha [F12] apenas se citado para os padrões ortográficos e com a nota "(a European Portuguese site; the patterns hold for Brazil)".
2. A lista estendida ([F47], AJE) e os "seis usual traps" estão corretos. Para cada item, acrescentar o dicionário brasileiro que o sustenta e remover a frase "The article supports the existence of a 22-item list, not a separate proof of each gloss" assim que cada glosa tiver fonte.
3. Opcional, se couber sem inflar: *atender* (to answer the phone / serve, not "attend"), *lanche* (snack, not "lunch"), *pasta* (folder/briefcase). Só incluir com fonte.
4. Aceitação: nenhum sentido brasileiro apoiado apenas em fonte europeia.

---

## 12. REVISÃO DE FONÉTICA E IPA

1. **r em fim de sílaba (P1-04)** — contradição entre o cap. 1 (p16: "The r written in por is a light h in much of Brazil, or it nearly disappears") e o cap. 4 (p52: *tarde* [ˈtaɾdʒi], "TAH-r-jee. The r is one tap"). **Solução:** no cap. 4, seção do r (p50), inserir um parágrafo único sobre o r em coda:
   > "Before a consonant or at the end of a word, r varies by region: an h-like sound in Rio de Janeiro, Belo Horizonte and much of the North and Northeast; a tap in the city of São Paulo and in the South; an r close to the American one in inland São Paulo and parts of the Center-West. At the end of verbs it often disappears everywhere. This book writes it as a light h or leaves it out (ĩ-poh-TÃ-chee, TAH-jee). Any of these is understood."
   - *tarde*: IPA [ˈtahdʒi] (com a nota "or [ˈtaɾdʒi] in São Paulo"), respelling **TAH-jee** (sem "TAH-r-jee").
   - Propagar: cap. 4 gabaritos, `research.md` (pendências), cap. 2 nota sobre infinitivos, p17/p19 (*importante*).
2. ***tom/dom/bom* (P1-05)** — uniformizar. Recomendação: [tõ], [dõ], [bõ]; respelling TÕ, DÕ, BÕ; nota uma vez: "Many speakers add a light w-glide: [bõw̃]." Alternativa aceitável: glide nas três. **Em todas as ocorrências:** p38, p40 (bom [bõw̃] BÕW), p46, p47, p126–127, IMG14 (retirar também o acento [ˈtõ] → [tõ], porque monossílabos não levam a marca no texto), `research.md`.
3. **Glifos IPA (P1-08)** — [ɐ̃] e [w̃] renderizam com o til deslocado (p40, p46, p127, IMG05, IMG14), porque a fonte de fallback não posiciona o diacrítico combinante. **Ação:** envolver todo IPA em `<span class="ipa" lang="und-fonipa">` e usar uma fonte com bom suporte (Charis SIL, Gentium Plus ou Doulos SIL; licença OFL) no texto **e** no HTML das figuras. Conferir a 300% de zoom.
4. **Exemplo do Rio (P1-03)** — cap. 4 (p52). Substituir:
   > "In Rio de Janeiro and some nearby accents, s at the end of a syllable sounds like 'sh' before a voiceless consonant or a pause — festa ≈ FESH-tah, mais ≈ MAYSH — and like the middle sound of 'measure' before a voiced one: mesmo ≈ MÊZH-moo. Learn the z-voicing first; it travels. Treat the Rio sound as something to recognize."
5. **Âncoras do inglês para ó e ô (P1-06)** — cap. 1 (p14 e tabela p14–15), cap. 3 (p37 e box p43), cap. 4 box (p55). Substituir "If your 'law' and your 'note' are the same vowel…" por:
   > "English 'law' is a risky model. In much of North America it rhymes with 'pa' — too open and unrounded. In southern England and Australia it is closer to Portuguese ô — too closed. Use it only if it survives the avô/avó test in Chapter 3. Otherwise, think of ó as an o with the mouth more open than for ô, and learn it from the pairs."
   - Na tabela-chave, coluna "How to say it" do ó: "an o with the mouth open wider than for ô; close to 'aw' in *law* for some speakers — test it on avó (Chapter 3)".
   - Para ô "the vowel of 'note'": acrescentar "(for British speakers, the start of 'note' is too central — aim for a pure o)".
6. **Exemplo de vogal pretônica (P2-03)** — cap. 4 (p54): *caminhada* não serve, porque o a antes de m é nasalizado/alçado no PB. Trocar por *batata* (bah-TAH-tah) ou *Paraná* (pah-rah-NAH): "say each a as a short 'ah', not the schwa of 'about'".
7. **Diacríticos dos ditongos (P2-04)** — "Pois é = poys É" (p31) → **pôys É**, coerente com NÔY-chee (p53) e DÔYS (p51).
8. **Vogais átonas (P2-05)** — regra única: marcar ê/ô em sílaba átona **apenas** quando a qualidade fechada for relevante e estável (vô-SÊ, ah-VÔ); caso contrário, letra simples (o-bree-GAH-doo, pre-tẽ-DÊ, e-vẽ-too-aw-MẼ-chee). Aplicar a todos os respellings e registrar a regra em uma frase na chave do cap. 1.
9. **O strong r** — [h] como notação larga está ok; acrescentar uma vez (cap. 4, p50): "Depending on the region it ranges from the h of 'house' to a sound like the ch of Scottish 'loch'."
10. **Box "non-rhotic" (P2-10)** — retitular os boxes dos caps. 3 e 4 como **"If your English is not North American"** e, na primeira linha: "This box is for British, Irish, Scottish, Australian, New Zealand and South African English." Mover do box do cap. 3 a frase "Chapter 4 offers a second bridge, the quick tap in 'butter'…" (é sobre o r, não sobre o "puff") para o box do cap. 4 (P2-20).
11. **Lista de consistência obrigatória** — gerar uma tabela (entregável E4) com cada palavra que tenha IPA ou respelling e todas as suas ocorrências (texto, tabela, figura, autoteste, gabarito, apêndice). Zero divergências não justificadas.

---

## 13. REVISÃO DAS TRANSCRIÇÕES SIMPLIFICADAS (respelling)

- *livraria* (cap. 2, p25): "lee-vah-REE-ah" → **lee-vrah-REE-ah** (P1-02).
- *tarde*: **TAH-jee** (§12.1).
- Retirar pontuação de dentro dos respellings (P3-01): "Pois é. = poys É." → "Pois é = pôys É."
- Conferir todos os respellings dos caps. 2, 6 e 7 contra a regra da §12.8 e a chave do cap. 1.
- Aceitação: script da §36 confirma que cada palavra tem um único respelling no livro.

---

## 14. CORREÇÕES PEDAGÓGICAS

1. **Autotestes com perguntas meta (P1-24).** Regra: no máximo **2 de 10** perguntas por capítulo podem ser sobre método ou limites; as outras exigem ler, escrever, escolher ou transformar português.
   - Cap. 1 (p18–20): substituir Q1, Q2 e Q10 por itens de uso. Sugestões:
     - "Guess the Portuguese for 'information', 'nervous' and 'normally', then say which part of each word changed." (Gabarito: informação, nervoso, normalmente.)
     - "Mark the stressed syllable: obrigado, você, importante." (o-bree-GAH-doo, vô-SÊ, ĩ-poh-TÃ-chee.)
     - "A woman thanks you. What does she say?" (Obrigada.)
   - Manter Q7 (sabia/sabiá) e Q9 (mão).
   - Cap. 9: trocar Q2 ou Q3 (método) por um item de produção.
2. **Gabarito visível (P2-14).** Os gabaritos ficam logo depois das perguntas, muitas vezes na mesma página ou na mesma visualização em tela, o que anula "Cover the key". **Opção A (recomendada):** mover todos os gabaritos para uma seção "Answer keys" no fim do livro, com link do autoteste para o gabarito e de volta. **Opção B:** forçar quebra de página antes de cada "Answer key". Escolha e aplique de forma consistente.
3. **Audição agora testável:** com o áudio em corgly.app, acrescentar o bloco "Listening check" aos autotestes dos caps. 3 e 4, com faixas de teste e gabarito (§4A.5). Nos autotestes dos caps. 6 e 7, um item pode usar uma faixa de diálogo ("Play A6.xx. What does the speaker ask for?").
4. **Box do cap. 8 dentro do cap. 8:** §6.4.
5. **Mixed review do cap. 9 (p115–116):** manter; ajustar Q1/A1 se T6/T10 mudarem a frase de recusa.

---

## 15. CONTEÚDOS AUSENTES (só o que prejudica uso real)

- *obrigada* (§8.5).
- *Eu queria…* como pedido (§8.4).
- *tá* = OK (§7 T5).
- Linhas -ência / -vel / -dade no conversor (§9.5).
- Mini-glossário (§6.5).
- Definição de "false beginner" (§3).
- Uma página final curta, **"What to do next"** (antes do apêndice ou no início dele, ≤ 1 página): rotina semanal resumida (baralho diário de 10 min, 1 diálogo/semana, 2 conversas/semana com correção) e como escolher o próximo material. Sem prometer resultados.
- Página legal e créditos (§35).
- Sistema de áudio complementar: códigos ▶, um link por capítulo para corgly.app, "Listening check" e a seção "How to use the companion audio" (§4A).

Não acrescentar capítulos novos nem listas longas de vocabulário.

---

## 16. REORGANIZAÇÃO

- A ordem dos capítulos funciona. **Não reordenar.**
- Front matter: Capa → **folha de rosto** → **página de copyright/créditos** → **Contents** → How to use this book (P2-15). Hoje o sumário vem depois de "How to use" (p9).
- O sumário deve listar "How to use this book", os 9 capítulos, o Appendix, "Sources" e, se criadas, "Answer keys" e "What to do next". Logo abaixo do sumário, uma linha: "Companion audio: corgly.app/[caminho-a-definir]".
- Corrigir a quebra do título do cap. 3 no sumário, em que o "36" fica sozinho numa linha: usar `leader` com hifenização desligada e permitir duas linhas com o número alinhado à última.
- Apêndice "Ten to know cold" (p123–124) duplica a tabela do cap. 2 (P2-24): manter a tabela compacta (Word / Meaning / Not this), remover as 5 frases-exemplo repetidas e remeter ao cap. 2 para os exemplos.

---

## 17. CORREÇÃO DOS EXERCÍCIOS

| Cap. | Item | Ação |
|---|---|---|
| 1 | Q1, Q2, Q10 | Substituir por itens de uso (§14.1) |
| 2 | Q1 | *Pretendo viajar em maio* (§8.1) |
| 2 | Q10 | Se o conversor mudar, incluir "-ence → -ência; exceção diferença" |
| 4 | Q4–Q5 | Conferir respellings (desde DÊZ-jee ok) |
| 5 | Q8 | "an old map" → gabarito *Um mapa antigo* (P0-02) |
| 6 | Q10 | Ok; se T5 for aplicada, acrescentar uma pergunta sobre *Tá* = OK, ou integrar à Q1 |
| 7 | Q4 | Se T10 for aplicada, aceitar *Gostaria muito…* e *Bem que eu queria…* |
| 8 | Q3 | Ajustar ao novo texto sobre *constipação* (§8.6) |
| 9 | Q4 | *Atualmente, pretendo trabalhar de casa* (§8.1) |
| 9 | Cartões p113–114 | "the airport is far" (§8.7); "Você vem no sábado?" (T6) |

Regra: quando houver mais de uma resposta natural, o gabarito lista as aceitas ("Either X or Y counts").

## 18. CORREÇÃO DOS GABARITOS

- Cap. 5, gabarito 8 (P0-02 e §9.2).
- Cap. 5, gabarito 3: remover qualquer leitura de "passado" para *Se eu tivesse tempo*.
- Cap. 5, gabarito 9: acrescentar *teve* (§8.3), se aplicado.
- Cap. 2, gabarito 1; cap. 9, gabarito 4 (§8.1).
- Cap. 8, gabarito 3 (§8.6).
- Todos: remover ressalvas repetidas (§6.3).
- Revisar todos os gabaritos de forma independente após as mudanças: cada resposta deve responder exatamente à pergunta numerada correspondente (conferir 1:1).

---

## 19. MELHORIA DO SISTEMA DE REVISÃO (P2-18)

Hoje o sistema é ambíguo: "counted from the day you first studied the item" (o "dia 1" é o próprio dia ou o seguinte?); não diz o que acontece depois do dia 27; "several correct answers" não é definido; "Cap the deck at ten minutes" e "The deck is finished when reviewing it takes less than ten minutes" convivem.

**Substituir por uma regra operacional única, escrita uma vez em "How to use this book" e só referenciada nos outros capítulos:**
> "Day 0 is the day you first study an item. Review it on day 1, day 3, day 8 and day 27. If you answer instantly and correctly, the card moves to the next date. If you hesitate or miss, it goes back to day 1. After a correct answer on day 27, retire the card; if the mistake shows up again in real use, make a new card. Keep the deck small enough to review in about ten minutes a day."

- Cap. 9 (p111–112, p115): alinhar o texto com essa regra; remover "several".
- Cap. 8 (p103): "Review the list on the dates at the end of the chapter" → "Review the list on the rhythm in How to use this book." (P1-26)
- Imagem IMG13: manter; a legenda deve dizer "A miss goes back to day 1".
- Descrição de [F90] (Cepeda et al., 2008) — P1-17. Substituir nas p4 e p112 e no gabarito 3 do cap. 9 (p120):
  > "That study varied the gap between two study sessions and found that the best gap grows with how long you need to remember: a few days for a test a week away, a few weeks for a test months away [F90]. The day 1, 3, 8, 27 rhythm is this book's adaptation of that idea; the study did not test this schedule."
  Remover "That study measured one gap between two sessions."

---

## 20. REVISÃO DAS PESQUISAS E REFERÊNCIAS

**Regra:** cada número no texto deve ser conferido no documento original (não no resumo de `research.md`) antes de permanecer. Se não puder abrir o original, remova o número ou rebaixe a afirmação, e registre.

| Código | Problema | Ação |
|---|---|---|
| [F9] Wikipedia, lexical similarity (0,20 PT–EN; 0,89 PT–ES; 0,80 PT–IT) | Wikipedia como fonte; o valor PT–EN não foi verificado e pode não constar da tabela | Conferir na página e na fonte primária citada por ela (Ethnologue ou outra). Se 0,20 não estiver lá, remover o valor PT–EN da figura IMG01 e do texto e reformular ("English is far lower") ou usar outra fonte primária. Citar a fonte primária |
| [F10] Wikipedia (28,30% francês, 28,24% latim, 83% nativo) | Wikipedia | Citar a fonte primária (Finkenstaedt & Wolff, 1973, *Ordered Profusion*) e conferir o 83% e a que conjunto de palavras se refere (ex.: "the 1,000 most frequent words"). Ajustar o texto ao recorte exato |
| [F12] Practice Portuguese | Site de português europeu | §11 |
| [F20] Wikipedia, Portuguese phonology | Wikipedia | Trocar por Barbosa & Albano (2004), "Brazilian Portuguese", *Journal of the International Phonetic Association* 34(2), ou Cristófaro Silva, *Fonética e fonologia do português* |
| [F21] estudo com 1 falante, usado para "five nasal vowels" (p40) | Desproporcional; enfraquece um fato bem estabelecido | Citar a descrição de referência (Barbosa & Albano 2004) para as cinco vogais nasais; manter [F21] só se for para os ditongos nasais, ou remover. Remover "and that description rests on one speaker" |
| [F24] VOT 55/70/80 × 12/18/38 ms | Não verificado | Conferir valores e população; manter a ressalva uma vez |
| [F25] "deletion in 93% of attempts" | Não verificado; risco de o 93% se referir a coda/final de palavra, em que nativos também apagam; "informantes inglesas" pode significar mulheres da Inglaterra, não "English-speaking women" | Conferir o contexto. Se for coda, reescrever: "In one small study, English learners dropped the strong r in most of their attempts in [context]"; se não for possível verificar, remover o número |
| [F27] "more than 10 years" | Não verificado | Conferir; manter apenas se exato |
| [F28] crítica a Roy Major | Usado para "English 'uh'… does not create a new word" (p48–49) | Conferir se sustenta; senão, retirar o código e marcar como observação do autor |
| [F50] Wikipedia, fossilization | Wikipedia | Citar Selinker (1972), "Interlanguage", *IRAL* 10, ou Han (2004), *Fossilization in Adult Second Language Acquisition* |
| [F64] trabalho de graduação com corpus escrito, usado para fala | Fraco e desalinhado | Substituir por estudo de fala (ex.: Duarte 1986, sobre o objeto nulo e "ele" acusativo no PB) — **verificar a existência e o conteúdo antes de citar**; ou manter com a ressalva atual, uma vez |
| [F78], [F79] | Corpora de Minas Gerais (*ocê* é típico de lá) e isso não é dito; números não verificados | Conferir; acrescentar "in a corpus from Minas Gerais" (p82, gabarito 6 do cap. 6) |
| [F81] "Leituras pragmáticas… em língua espanhola" | Trata de ensino de espanhol; usado para afirmar que a dificuldade de dizer "não" e o diminutivo afetivo são brasileiros | Ler e confirmar que fala de brasileiros; se não, substituir por fonte sobre o diminutivo no PB ou rebaixar a afirmação |
| [F87] matéria de notícia (Life & Letters) | Fonte secundária | Citar o trabalho de Orlando Kelm (*Brazilians Working with Americans*, COERLL/UT Austin) diretamente |
| [F88] COERLL | O livro lista 4 títulos que a fonte "não itemiza"; *Língua da Gente* pode não ser do COERLL | Verificar cada título e URL; atribuir corretamente; remover os que não existirem |
| [F107] página de curso de Middlebury | Não sustenta "very fast progress" | Remover a afirmação e a fonte, ou trocar por fonte com dado |
| [F108] slides de 2009 | Fraco | Manter só se não houver alternativa; preferir artigo publicado sobre portunhol e fossilização em hispanofalantes |
| [F110] Pimsleur | Só existia para contrastar com "um livro sem áudio" | Remover junto com a seção do apêndice (§4A.4) |
| [F109] | Falta o autor | "Whitlam, J. *Modern Brazilian Portuguese Grammar: A Practical Guide*, 3rd ed. Routledge, 2022." (conferir) |

**Formato das referências (P2-17):** renumerar de forma contínua **na ordem de primeira citação** ([1], [2]…) ou manter F-códigos sem lacunas. Cada entrada traz autor(es), ano, título, veículo e URL ou DOI. Hoje faltam autor e ano na maioria e há lacunas (F8, F16, F19, F22, F31, F37, F49, F52, F54, F74, F85, F86, F89, F91–93, F95–96, F98–101, F105–106).
- **Links internos:** cada código [n] no texto vira link para a entrada correspondente (hoje só o sumário tem links internos).
- **Links quebrados (P1-01):** §36, teste T-URL.

---

## 21. REFORMULAÇÃO DE EXPLICAÇÕES EXCESSIVAMENTE ACADÊMICAS

- Cap. 1, "The vocabulary score…" (p10–11): reduzir para 3–4 frases; o conceito pode ser dito uma vez ("a rough measure of how many words look alike").
- Cap. 3, parágrafo de VOT (p38): manter os números, com uma única ressalva, em ≤ 4 frases.
- Cap. 6, parágrafo das porcentagens de *cê/você* (p82): ≤ 4 frases, com a menção a Minas Gerais.
- Cap. 8, parágrafos de modelos de transferência L3 (p101–102): ≤ 5 frases no total; termos técnicos só se definidos.

---

## 22. REFINAMENTO DA CAPA (P1-22)

- **Resolução:** a ilustração tem 832 × 1248 px (≈151 ppi na página). Gerar ou obter a arte em **≥ 1600 × 2400 px** (proporção 2:3) e exportar também a capa para loja (ex.: 1600 × 2560 px, se o canal exigir 1,6:1), sem distorcer.
- **Texto:** manter título, subtítulo e autor; substituir o slogan (§6.2). O rótulo "FALSE BEGINNERS" no topo só deve ficar se o termo estiver definido no livro e na descrição da loja; alternativa: "FOR ENGLISH SPEAKERS WHO HAVE STARTED BEFORE".
- **Ilustração:** a cena é coerente e legível. Ao regenerar, corrigir a mancha rosada na borda da xícara do homem (artefato) e manter "PADARIA" como única palavra pintada, com a ortografia correta. Teste de miniatura: título legível a 160 px de largura.
- **Áudio na capa (opcional):** um selo discreto "With companion audio" só pode entrar quando o áudio estiver no ar. Não inclua o domínio na capa se o autor não pedir.
- **Não** afirmar que a nova capa aumentará vendas.
- Aceitação: arquivo de capa ≥ 1600 px de largura; título legível na miniatura; slogan novo; créditos da imagem na página de créditos.

## 23. IDENTIDADE VISUAL — preservar

Paleta, boxes por função (amarelo = espanhol, rosa = "Where to spend your time", verde = autoteste, branco com borda = gabarito, azul = box de variedades do inglês). Não introduzir novas cores. Verificar contraste AA (≥ 4,5:1) do texto dos cabeçalhos de tabela (branco sobre azul-petróleo — ok) e do running head azul de ~7 pt.

## 24. TIPOGRAFIA

- Aspas: trocar aspas retas por tipográficas (“ ” ‘ ’) no texto inglês (P2-23), sem tocar em código ou URLs.
- Quebra "-\nveis" (p23): impedir quebra de linha após hífen inicial (usar U+2011 só nesse token ou `white-space: nowrap` no span).
- IPA: fonte dedicada (§12.3).
- Tabelas em sans 8–9,2 pt: aceitável; não reduzir mais. A tabela de 4 colunas do cap. 2 (p25–26) é estreita demais (coluna "Say this instead" com 1–2 palavras por linha): reestruturar para 3 colunas (Word + respelling / Meaning / Say this instead) ou deixar a tabela em largura total com fonte 8,5 pt e coluna de respelling mais estreita.
- **Respelling com U+2011:** hoje todos os respellings usam hífen inseparável (217 ocorrências). Isso evita quebras, mas impede a busca por "GAH-doo" no PDF e pode atrapalhar leitores de tela. Preferir hífen comum dentro de `<span class="resp" style="white-space:nowrap">`. **Nunca** aplicar a substituição a URLs.

## 25. CORES

Sem mudanças de paleta. Conferir que nenhuma informação dependa só de cor (ex.: letras coloridas em IMG05 e IMG12): o contraste precisa estar também no texto ou no rótulo.

## 26. DIAGRAMAÇÃO (página a página)

- **Páginas quase vazias (P2-13):** p21 (22% usada), p60 (55%), p76 (48%), p88 (38%), p110 (26%), p122 (26%), p140 e p105. Ação: "Come back to this chapter" não deve ocupar página própria; permitir que fique na página anterior (remover `break-before`/`page-break-inside: avoid` excessivos do box) ou integrá-lo ao fim do gabarito.
- **Boxes partidos:** autotestes e gabaritos quebram entre páginas sem indicação (p19–20, p33–35, p45–47, p57–60…). Se mantiver os gabaritos no capítulo, acrescentar "(continued)" no topo do fragmento ou evitar a quebra em boxes com menos de ½ página.
- **Tabela da p77:** cabeçalho com só duas linhas no pé da página — exigir no mínimo 3 linhas antes da quebra (`orphans`) ou mover a tabela inteira.
- Figuras: sempre na mesma página ou na seguinte à primeira menção. Conferir após o reflow.

## 27. TABELAS

- Cap. 1, chave do respelling (p14–15): ok; atualizar as linhas ó/ô (§12.5).
- Cap. 2, falsos amigos (p25–26): reestruturar (§24).
- Cap. 4, tabela de duas colunas (p48–49): ok.
- Cap. 6, formas curtas (p77–78): acrescentar *tá* = OK.
- Apêndice, "Verb patterns" (p131): acrescentar *Eu queria…* (polidez) e, se aplicado, *Teve* (existencial, fala).

## 28. GRÁFICOS

- **IMG01** (p11): se [F9] não sustentar 0,20, remover a barra "English" ou trocá-la por dado verificado (§20). O subtítulo "Share of word forms that look alike" é uma simplificação aceitável; manter "rough score" coerente com o texto.

## 29. ILUSTRAÇÕES E DIAGRAMAS — ficha por figura

Para toda figura alterada: atualizar `images-plan.md`, a legenda, o texto alternativo e a referência no texto, e regenerar o PNG a partir do HTML-fonte (não editar o bitmap).

| Figura | Pág. | Ação | Aceitação |
|---|---|---|---|
| IMG01 | 11 | Condicional à §20 | Dado verificado |
| IMG02 | 24 | Trocar "-ation → -ação" por "-tion → -ção" (coerente com a tabela); aumentar a coluna de padrões da direita (hoje ≈5 pt) para ≥ 7 pt; se o conversor ganhar "-ence → -ência", usar "difference → diferença (not diferência)" como exceção desse padrão | Rótulos ≥ 7 pt na página; padrões idênticos aos da tabela |
| IMG03 | 28 | Manter; avaliar se acrescenta algo à tabela (redundante). Se ficar, manter como está | — |
| IMG04 | 39 | Manter | — |
| IMG05 | 42 | Corrigir os glifos de [mɐ̃w̃] e [lɐ̃]; aumentar os rótulos "closed / open" e "nasal / oral" (≈6 pt) para ≥ 7 pt; recortar o espaço vazio inferior | Til centrado; rótulos legíveis |
| IMG06 | 50 | Trocar "coda l" → "l at the end of a syllable" e "coda s" → "s at the end of a syllable" | Sem jargão não definido |
| IMG07 | 53 | **Refazer ou remover.** Hoje é um oval sem dentes, alvéolo, palato, véu palatino nem glote, com traços que não correspondem à articulação. Se refizer: corte sagital simples com rótulos (lips, teeth, ridge, palate, soft palate, voice box). Tap: ponta da língua tocando brevemente o alvéolo. Strong r [h]: atrito na glote, língua em repouso. s→z: lâmina perto do alvéolo + símbolo de vibração na glote. l vocalizado: dorso da língua elevado atrás, lábios arredondados, ponta **sem** tocar o alvéolo. **Validação por foneticista obrigatória.** Se não houver validação, substituir por uma tabela de 4 linhas (som, exemplo, o que a boca faz) | Diagramas anatomicamente coerentes e validados, ou figura removida e texto/legenda ajustados |
| IMG08 | 63 | §4 P0-04 | Coerente com o texto |
| IMG09 | 67 | Separar ou corrigir: riscar **"Tenho visto esse filme"** (não a frase inglesa) — "I've seen this movie → Já vi esse filme (not *tenho visto*)". Para *quando*: mostrar "English: When I **get** home… / Portuguese: Quando eu **chegar** em casa…" sobre a linha do tempo. Legenda: "After quando for a future event, Portuguese uses chegar, not chego. 'I've seen this movie' is Já vi esse filme, not tenho visto." | Nenhum inglês correto riscado |
| IMG10 | 82 | Manter; o título do texto diz "six lines" e a figura mostra duas — legenda "Two of the six lines, on the page and said aloud" | Coerência |
| IMG11 | 96 | Recortar ~45% de espaço vazio; legenda: "A request and a refusal, three ways: direct, polite, and what you may hear"; se T10 mudar a recusa, atualizar | Sem área vazia > 15% |
| IMG12 | 106 | Manter; garantir que o "d" colorido tenha também contraste tipográfico | — |
| IMG13 | 118 | Legenda e texto: "A miss goes back to day 1" (§19) | Coerente com o método |
| IMG14 | 128 | *tom/dom* conforme §12.2 (sem acento em monossílabo); glifos IPA; recortar o espaço vazio | Bate letra por letra com o apêndice |

**Novas ilustrações:** nenhuma obrigatória. Única proposta justificável: substituir IMG07 por diagramas válidos (acima). Não acrescentar imagens decorativas.

## 30. DIAGRAMAS FONÉTICOS

Ver IMG07 (§29). Qualquer diagrama articulatório precisa passar por revisão fonética antes da publicação; registrar no pacote de revisão.

## 31. LEGENDAS

- Todas as legendas devem descrever o que a figura mostra e bater com o texto. Corrigir as de IMG08, IMG09, IMG10, IMG11 e IMG13 (§29).
- O texto de "How this book was made" afirma que as figuras "match the chapters"; só manter depois de rodar o teste T-FIG (§36).

## 32. NAVEGAÇÃO

- Marcadores: manter; acrescentar folha de rosto/copyright, "Answer keys" e "What to do next", se criados.
- Sumário: §16.
- Links de citação [n] → Sources (§20).
- Se os gabaritos forem para o fim (§14.2), links de ida e volta.
- Rótulos de página: opcional usar PageLabels (romanos no front matter).

## 33. ACESSIBILIDADE (P1-25)

- Gerar **PDF marcado** (tags) com as opções do WeasyPrint para PDF/UA ou tags (ex.: `--pdf-variant pdf/ua-1` ou a opção de tags da versão em uso — confirme na documentação da versão instalada).
- Texto alternativo (`alt`) para as 15 imagens, descrevendo o conteúdo didático (ex.: IMG05: "Two pairs that differ by an open or closed vowel: avô [aˈvo] grandfather and avó [aˈvɔ] grandmother; pôde and pode. Two pairs that differ by a nasal vowel: mão and mau; lã and lá."). A capa: "Illustration of two adults talking at a café table on a Brazilian street, with a bakery awning reading PADARIA."
- `lang="pt-BR"` em todo trecho em português (palavras, frases, células de tabela) para que leitores de tela troquem a pronúncia; IPA com `lang="und-fonipa"`.
- Manter o idioma principal `en-US`.
- Ordem de leitura: conferir que boxes e figuras entram na ordem lógica no PDF marcado.
- Contraste: §23.
- Áudio: links para corgly.app com texto descritivo ("Audio for Chapter 3 on corgly.app"); o ícone ▶ com alt "Audio track"; a transcrição de cada faixa já está no livro — a plataforma deve exibi-la junto da faixa (pedido ao autor, registrar em E8).

## 34. METADADOS

- Título: manter. Acrescentar **Author** (Pedro Corgnati), **Subject** (descrição de uma frase), **Keywords** (Brazilian Portuguese; English speakers; pronunciation; false friends; grammar; self-study), data de criação e de edição, e XMP (WeasyPrint lê `<meta name="author">`, `description`, `keywords`, `dcterms.created`, `dcterms.modified`).
- Versão do documento na página de copyright (ex.: "Edition 1.0, [month year]").

## 35. PREPARAÇÃO COMERCIAL

1. **Folha de rosto** (título, subtítulo, autor).
2. **Página de copyright/créditos:** © [ano] Pedro Corgnati; todos os direitos reservados; edição e versão; ISBN ou identificador da loja (ou o placeholder `[ISBN]` — não inventar); aviso de que o livro é material educacional; contato para errata; **créditos:** ilustração de capa (gerada com [ferramenta]), diagramas (criados pelo autor), fontes tipográficas (EB Garamond — SIL OFL; Noto Sans — SIL OFL; a fonte IPA escolhida — OFL; **"Fig-UI": confirmar origem e licença de embutimento; se não for confirmável, trocar por uma fonte OFL equivalente**, P2-25); menção a marcas (Pimsleur e Celpe-Bras são nomes de terceiros, citados só como referência).
3. Declaração de uso de IA: manter, de forma breve e factual (já existe), junto aos créditos.
4. Página final "About the author" (opcional, 3–4 linhas, sem alegações não verificáveis).
5. **Áudio (P2-22) — DECIDIDO:** áudio complementar na plataforma **corgly.app**. Implementar conforme a §4A. Na página de copyright/créditos: "Companion audio: corgly.app. Recorded by [nomes dos locutores ou 'native speakers of Brazilian Portuguese'], [ano]." Acrescentar uma linha sobre disponibilidade e acesso **somente com os termos confirmados pelo autor** (`[A DEFINIR]`). A descrição da loja (E7) pode citar o áudio apenas quando estiver no ar.
6. Renomear `credits.md` → `00-how-to-use-this-book.md` e criar `00-front-matter.md` e `credits.md` reais (P3-02).
7. Texto de descrição para a loja (entregável E7, ≤ 150 palavras), coerente com o conteúdo, com o termo "false beginner" definido e sem promessas de resultado.

---

## 36. TESTES AUTOMATIZADOS (rodar antes e depois; anexar a saída no relatório)

Use Python (pypdf, pdfplumber) e `pdffonts`/`pdfinfo`/`pdfimages`.

- **T-URL:** extrair todas as URIs das anotações do PDF; falhar se alguma contiver caractere não ASCII ou `%E2%80%91`; comparar o conjunto com as URLs dos .md (devem ser idênticos). Testar resposta HTTP de cada URL quando houver rede (registrar 200/301/403/404).
- **T-UNICODE:** contar U+2011 no texto extraído; falhar se aparecer fora de respellings (padrão de sílabas com MAIÚSCULA tônica) ou em qualquer URL.
- **T-CITE:** todo código citado no corpo existe em Sources, toda entrada de Sources é citada, numeração sem lacunas.
- **T-RECON:** cada frase dos .md (≥ 25 caracteres alfanuméricos) aparece no texto do PDF (ignorando cabeçalhos e rodapés e juntando hifenizações); linhas de tabela conferidas visualmente.
- **T-IPA:** extrair todos os pares palavra → [IPA] e palavra → RESPELLING de todos os .md e do HTML das figuras; falhar se uma palavra tiver mais de uma forma (exceções justificadas numa lista branca: *sede/sede*, *sabia/sábia/sabiá*).
- **T-FIG:** para cada figura com texto, comparar o texto do HTML-fonte com o capítulo (palavra, glosa, IPA); falhar em divergência.
- **T-BANNED:** falhar se aparecer: "grilled cheese", "O mapa antigo, or O mapa é antigo", "a past that did not happen", "meSH-mah", "lee-vah-REE", "TAH-r-jee", "Vou pretender", "vou pretender", "If your \"law\" and your \"note\"", "English has one sliding e", "measured one gap", "dates at the end of the chapter", "Ser, not estar", "self-confidence", "-ation → -ação", "coda l", "coda s", "no audio", "has no audio", "no QR code", "no QR codes", "does not contain one", "does not grade your ear", "commercial audio course".
- **T-AUDIO:** listar todos os códigos ▶ do PDF; falhar se houver código duplicado, código sem linha no roteiro E10, linha do roteiro sem código no livro, ou capítulo com códigos e sem link para corgly.app. Testar cada link de corgly.app (200 OK) quando o áudio estiver no ar; antes disso, falhar se o PDF de lançamento ainda contiver `[A DEFINIR]` ou `[caminho-a-definir]`.
- **T-STYLE:** contar "is not a" (meta ≤ 12), "If Spanish is also yours" (≤ 2), "Between vowels, b, d and g" (só caps. 3, 4, 8 e cartão do 9).
- **T-PAGES:** medir a área usada de cada página; falhar se houver página de miolo com < 40% de uso, exceto as finais de capítulo com justificativa.
- **T-TECH:** `pdfinfo` → Tagged: yes; Author preenchido; `pdffonts` → todas embutidas; imagem da capa ≥ 1600 px de largura; idioma en-US.

## 37. INSPEÇÃO VISUAL DO PDF FINAL

Renderize **todas** as páginas a ≥ 100 dpi (folhas de contato) e, a ≥ 200 dpi, todas as páginas com IPA, tabelas e figuras. Confira: glifos IPA (til centrado em ɐ̃, w̃, ẽ, ĩ, õ, ũ); figuras com rótulos ≥ 7 pt efetivos; nenhuma página quase vazia; nenhuma tabela com cabeçalho órfão; boxes partidos com "(continued)"; capa nítida em 100% e em miniatura. Registre no relatório as páginas inspecionadas e o que foi visto. Não declare inspeção que não fez.

## 38. VALIDAÇÃO CRUZADA (regressão)

Para cada mudança da tabela abaixo, confirme todas as dependências:

| Mudança | Verificar também |
|---|---|
| *livraria* | cap. 2 tabela, apêndice, research.md |
| r em coda / *tarde* | cap. 1 (*importante*, p16 e gabarito 6), cap. 2 (nota sobre infinitivos), cap. 4 texto e gabaritos, research.md |
| *tom/dom/bom* | caps. 3 e 4, apêndice, IMG14, research.md |
| âncora do ó/ô | cap. 1 chave, cap. 3 tabela e box, cap. 4 box, apêndice (nota de leitura) |
| Rio s | cap. 4, research.md |
| conversor de cognatos | cap. 2 tabela e texto, IMG02, autoteste Q10, research.md |
| gênero -ma | cap. 5 texto, gabarito 8, cap. 9 Q8 (*A problema*) |
| subjuntivo imperfeito | cap. 5 texto e gabarito 3, apêndice "Verb patterns" (não incluir lá) |
| pão na chapa | cap. 6 |
| tá = OK | cap. 6 tabela, diálogo, autoteste, cap. 9 cartões de registro |
| recusa (T6, T10) | cap. 7 texto, três versões, IMG11, autoteste e gabarito 4, cap. 9 cartões e mixed review |
| ser/estar distância | cap. 5, IMG08, cap. 9 cartão, apêndice "Verb patterns" |
| método de revisão | How to use, caps. 1–9 "Come back", cap. 8 p103, cap. 9, IMG13 |
| áudio corgly.app | How to use (p7), cap. 1 limites e Q10, cap. 3 (p36, p42, p45–47), cap. 4 (p55, p59), cap. 6 (p77), cap. 8 (p105), cap. 9 (p113 e versos dos cartões), apêndice (p128–129, remoção de [F110]), sumário, créditos, outline.md, roteiro E10 |
| qualquer frase ou palavra gravada que mude depois da gravação | roteiro E10 e a faixa correspondente (regravar) |
| [F12] e demais fontes | todas as ocorrências do código; Sources; research.md |
| renumeração das fontes | todos os códigos no texto; links internos |
| gabaritos movidos | links, marcadores, sumário |

## 39. CRITÉRIOS DE APROVAÇÃO (todos obrigatórios)

1. P0-02 a P0-05 corrigidos e propagados; P0-01 com pacote de revisão pronto e status "bloqueado até a revisão humana".
2. Todos os P1 corrigidos ou justificados por escrito.
3. Testes T-URL, T-CITE, T-IPA, T-FIG, T-BANNED, T-TECH passam; T-STYLE dentro das metas; T-PAGES sem falhas não justificadas.
4. Nenhuma frase portuguesa nova fora da lista de revisão nativa.
5. Nenhum número sem verificação ou ressalva registrada.
6. Inspeção visual completa registrada.
7. Nada da lista PRESERVAR alterado sem justificativa.
8. Nenhuma afirmação de "no audio" no livro; sistema ▶ completo; T-AUDIO passando (ou publicação marcada como bloqueada até o áudio estar no ar).

## 40. ENTREGÁVEIS

- **E1** — Arquivos .md corrigidos (todos) e HTML/CSS e figuras regenerados.
- **E2** — PDF final regenerado.
- **E3** — Relatório de mudanças: tabela ID → arquivo → antes → depois → dependências atualizadas → status.
- **E4** — Tabela de consistência fonética (palavra × IPA × respelling × todas as ocorrências).
- **E5** — Saída dos testes automatizados (antes e depois).
- **E6** — Pacote de revisão humana: (a) PT-BR nativo: todas as frases em português com tradução, página e marcação das novas ou alteradas; (b) fonética: IPA, respellings, IMG07; (c) inglês nativo: amostras de 3 capítulos + todas as frases reescritas.
- **E7** — Texto de descrição para loja (≤ 150 palavras).
- **E8** — Lista de pendências: fontes não verificadas; decisões e dados do autor (endereço das páginas em corgly.app, modelo de acesso ao áudio, QR sim/não, locutores, capa, ISBN, licença da Fig-UI).
- **E9** — `images-plan.md` e `research.md` atualizados (incluindo a remoção das entradas resolvidas em "Pending native-speaker review" somente após a revisão humana).
- **E10** — Roteiro de gravação do áudio complementar (§4A.3): código ▶, texto em português, tradução, respelling, IPA, página, velocidade, vozes e região dos locutores; mais a lista das faixas de teste dos "Listening checks" com a ordem de gabarito.

## 41. ORDEM DE EXECUÇÃO

1. Rodar os testes da §36 no PDF atual (linha de base).
2. P0-02 a P0-05 (conteúdo errado).
3. Correções do pipeline: URLs (U+2011), fonte IPA, `lang`, tags, metadados.
4. Fonética e respelling (§12–13), com a tabela E4.
5. Traduções, português e gramática (§7–9), com a lista de revisão nativa.
6. Fontes e referências (§20) e renumeração.
7. Sistema de revisão e pedagogia (§14, §19), autotestes e gabaritos (§17–18).
8. Voz editorial (§6), capítulo a capítulo, sem alterar o conteúdo já corrigido.
9. Figuras (§29) e legendas e alt text.
9a. Áudio (§4A): reescrever as afirmações de "no audio", inserir códigos ▶ e links por capítulo, criar os "Listening checks", gerar o roteiro E10. A gravação acontece **depois** dos passos 2–8, com o texto já final.
10. Front matter, back matter, créditos, capa (§16, §22, §35).
11. Diagramação e reflow (§26), sumário e navegação.
12. Gerar o PDF; rodar os testes; inspeção visual (§37); validação cruzada (§38).
13. Entregáveis E1–E9.

## 42. CHECKLIST FINAL

- [ ] "an old map" → *Um mapa antigo*
- [ ] *Pão na chapa* = buttered roll toasted on the griddle
- [ ] IMG08 sem *Onde fica* na coluna ESTAR
- [ ] *Se eu tivesse tempo* explicado como hipótese sobre o presente
- [ ] 4 URLs ASCII e funcionando; nenhum U+2011 em URL
- [ ] *livraria* = lee-vrah-REE-ah
- [ ] r em coda: regra regional única; *tarde* = TAH-jee
- [ ] *tom/dom/bom* uniformes em texto, apêndice e IMG14
- [ ] IPA com til bem posicionado (fonte dedicada)
- [ ] Exemplo do Rio = *festa*/*mesmo*
- [ ] Âncora do ó reescrita para as variedades
- [ ] "English has one sliding e" corrigido
- [ ] IMG07 refeita e validada, ou removida
- [ ] IMG09 risca *tenho visto*, não o inglês
- [ ] Cartão do sábado coerente
- [ ] *Pretendo viajar…* nos testes
- [ ] Gênero -ma restrito aos de origem grega
- [ ] Conversor com -ência, -vel, -dade
- [ ] *obrigada* ensinado
- [ ] *tá* = OK glosado
- [ ] *Eu queria…* incluído
- [ ] Cepeda [F90] descrito corretamente
- [ ] [F12] substituído para os sentidos brasileiros
- [ ] Wikipedia trocada por fontes primárias; números verificados ou removidos
- [ ] Ressalvas não repetidas; "is not a" ≤ 12; boilerplate de espanhol ≤ 2
- [ ] Inglês americano consistente
- [ ] Autotestes com ≤ 2 perguntas meta
- [ ] Gabaritos fora da vista das perguntas
- [ ] Método de revisão com regra única
- [ ] Folha de rosto, copyright, créditos, licenças de fonte e de imagem
- [ ] Capa ≥ 1600 px e slogan novo
- [ ] PDF marcado, alt text, `lang="pt-BR"`, metadados completos
- [ ] Sem páginas quase vazias; sumário reordenado e completo
- [ ] Testes passando; inspeção visual registrada
- [ ] Pacote de revisão humana entregue; P0-01 marcado como bloqueado até a revisão
- [ ] Nenhum "no audio" / "no QR codes" no livro; seção Pimsleur e [F110] removidas
- [ ] Códigos ▶ em todos os itens do roteiro; um link para corgly.app por capítulo; ícone com alt text
- [ ] "Listening check" com gabarito nos caps. 3 e 4
- [ ] Roteiro E10 entregue; gravação só após o texto final; várias vozes nos pares mínimos
- [ ] Detalhes de acesso à plataforma confirmados pelo autor (sem placeholders no PDF de lançamento)
