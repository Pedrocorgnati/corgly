# PROMPT MESTRE DE CORREÇÃO — v2 (com programa de redesign visual)
## Ebook «Portoghese brasiliano per italofoni» (Pedro Corgnati) — versão auditada de 123 páginas

> **Como usar.** Este documento é autossuficiente e substitui a versão anterior do prompt. Entregue-o à IA executora (Codex ou Grok) junto com o PDF de 123 páginas, os arquivos-fonte do livro e o acesso à pasta `../corgly-desktop/public/`. As citações do livro estão em italiano e português; as instruções, em português do Brasil; os **prompts de imagem estão em inglês**, que é a língua em que os geradores de imagem respondem melhor.
>
> **IDs.** `PEND-xx` = correção pedida na auditoria anterior que ainda não foi aplicada. `NEW-xx` = problema novo desta versão. `VIS-xx`, `IMG-xx`, `SVG-xx`, `LAY-xx` = programa visual. Registre todos no `CHANGELOG.md`, mantendo a cadeia **Achado → Prioridade → Correção → Validação**.
>
> **Prioridades.** P0 = bloqueia a publicação · P1 = obrigatória antes da venda · P2 = melhoria importante · P3 = refinamento.

---

# PARTE A — MISSÃO E CONTEXTO

## A.1 A obra
Ebook em italiano que ensina português brasiliano (PB) a italófonos, com abordagem **contrastiva e seletiva**: cada capítulo parte de um erro típico de quem fala italiano, explica poucos pontos, pratica recuperação ativa e fecha com a chave. Ensina a pronúncia com uma **transcrição aproximada em letras italianas** (cap. 3) e tem **áudio complementar em corgly.app**. Formato: PDF de 140 × 210 mm gerado com WeasyPrint; EB Garamond (texto) + Source Sans 3 (tabelas e rótulos).

**Mapa atual (v2, 123 p.):** Capa 1 · Crediti 2 · Indice 3 · Orientamento 4–7 · Cap. 1: 8–11 · Cap. 2: 12–17 · Cap. 3: 18–25 · **Fondamenti 26–30** · Cap. 4: 31–35 · Cap. 5: 36–40 · Cap. 6: 41–45 · Cap. 7: 46–56 · Cap. 8: 57–61 · Cap. 9: 62–66 · Cap. 10: 67–72 · Cap. 11: 73–78 · Cap. 12: 79–83 · Cap. 13: 84–88 · Cap. 14: 89–95 · Cap. 15: 96–101 · Cap. 16: 102–111 · Allegati A–H: 112–123.

## A.2 O que mudou desde a auditoria anterior
A versão v2 aplicou a maior parte das correções de conteúdo: convenção única de nasalidade (*sì'*, *chèi'*, *ò'gi*), transcrições corrigidas (*ghèha*, *gìa*, *nè*, *vièh*, *fìgliu*, *vosê*, *hede'tòh*), acentuação (*fácil*, gráfico de *Brasil*), gabaritos (*delicioso*, *logo*), tradução do infinitivo pessoal, subtítulo da capa, metadados (título, autor, assunto), Fondamenti depois do cap. 3 com as formas que faltavam, novo plano de 12 semanas, novos diálogos dos cap. 14 e 15, falsos amigos (*câmera*, *estância*, *cômodo*, *massa*), *a gente* × *gente*, Allegati reordenados (A–H), Scheda sem fontes não citadas e áudio (9 faixas).

**A camada visual quase não mudou:** das 51 imagens do PDF, 48 são idênticas às da versão anterior; só 3 infográficos foram retocados. O livro está **visualmente monótono**: 104 das 123 páginas (85%) não têm nenhuma imagem; só 3 páginas têm ilustrações reais (p.14, 48, 50); os 16 «infográficos» são cartões de texto rasterizados; há trechos de 7 a 20 páginas seguidas só de texto e tabelas (p.2–8, 15–20, 22–31, 43–47, 51–57, 69–73, 75–79, 91–96, 98–102, 104–123).

## A.3 Missão desta rodada
1. Aplicar as correções de conteúdo que ficaram pendentes (PARTE C–L).
2. Corrigir os problemas novos da v2 (NEW-xx).
3. **Executar um programa completo de redesign visual** (PARTE M–P): sistema visual, elenco de personagens recorrentes, ilustrações de abertura e de cena, ilustrações de vocabulário, diagramas vetoriais didáticos, mapas, ícones, componentes de página. Use o **banco de imagens em `../corgly-desktop/public/`** e a **geração de imagens do Codex/Grok**.

O objetivo visual não é «enfeitar»: cada imagem precisa **ensinar, orientar ou situar** (significado de uma palavra, cena de um diálogo, mecanismo de um som, escolha gramatical, região do Brasil, plano de estudo) e deixar a leitura mais agradável.

## A.4 Arquivos
- **PDF auditado:** `portoghese-brasiliano-per-italofoni.pdf` (v2, 123 p.).
- **Fontes `.md` disponíveis na auditoria:** correspondem à versão anterior (128 p.), **não** à v2. Trabalhe sobre as fontes atuais do projeto (as que geraram a v2). Se só houver as antigas, reconstrua a v2 a partir do PDF (`pdftotext -layout`) e registre isso.
- **Banco de imagens:** `../corgly-desktop/public/` (caminho relativo à pasta do projeto do ebook). **A auditoria não teve acesso a essa pasta** (não estava vinculada a esta sessão). O inventário dela é a primeira tarefa visual (M.2).
- **Geradores de imagem:** os que estiverem disponíveis ao executor (Codex e/ou Grok).

## A.5 Regras de execução
1. Corrija nas fontes, reconstrua o PDF e **inspecione o PDF renderizado**. Nada conta como feito se não aparecer corretamente no PDF.
2. Preserve o que funciona (B.2). Não reescreva parágrafos corretos.
3. **Não invente** fatos, URLs, dados de acesso ao áudio, ISBN, ano, editora, nomes de revisores nem resultados de testes. Informação ausente vai para `PENDENZE.md`, **não para o texto do livro** (ver NEW-01).
4. Nunca afirme revisão humana, teste com leitores, verificação de fonte ou licença de imagem que não tenham ocorrido.
5. Ordem: inventário/backup → pendências de conteúdo → NEW → sistema visual → elenco → geração/seleção de imagens → diagramas vetoriais → diagramação → build → inspeção visual → testes → relatórios.
6. Toda alteração entra no `CHANGELOG.md` (ID, arquivo, antes, depois, motivo).
7. Decisões menores: siga a recomendação deste documento e registre. Pare para perguntar só sobre direitos, decisões comerciais ou arquivos indispensáveis ausentes.

---

# PARTE B — DIAGNÓSTICO GERAL

## B.1 Síntese
O conteúdo melhorou muito e quase todos os erros que ensinavam algo falso foram eliminados. Restam: (a) uma dúzia de correções não aplicadas (traduções dos cap. 7, 9, 10, 11 e 13; *fiz/vi* ausentes no cap. 10; resquícios de terminologia; links quebrados; idioma do PDF); (b) **frases de bastidor visíveis ao leitor** («…non sono in questa edizione», «Quale città userà la pista non è deciso…»), que soam como produto inacabado; (c) **promessa de áudio maior do que o áudio existente** (9 faixas, uma delas sem marcador no capítulo); (d) **pobreza visual severa**, hoje o principal problema percebido pelo leitor.

## B.2 Preservar
- Eixo contrastivo, estrutura dos capítulos, honestidade sobre limites (sem nível garantido, sem certificação, áudio que não mede a pronúncia, as «quattro capacità»).
- Convenção de transcrição da v2 (apóstrofo sozinho = nasal; *z* = *s* sonora; *sh*; monossílabos tônicos com acento) — **não a altere**, só complete (PEND-08).
- Novos conteúdos da v2: Fondamenti ampliado (pedir, vir, trazer, ver, dizer; imperativo; *seu/sua* × *dele/dela*), regra *ir/levar* em direção ao interlocutor, diálogos novos dos cap. 14 e 15, tabela *festa/mesmo* SP–Rio, Allegato B em ordem alfabética, novo plano de 12 semanas.
- Paleta e tipografia base (G.3), as 17 ilustrações «soft 3D» de vocabulário e a cena da capa.

## B.3 Limitações desta auditoria
- Sem acesso a `../corgly-desktop/public/`, ao corgly.app e às páginas web das fontes (sem permissão de acesso). Itens que dependem deles estão marcados «a verificar».
- Inspeção visual: as 123 páginas em pranchas de contato a 50 dpi e 7 páginas a 100 dpi (1, 21, 27, 37, 69, 90 e as de imagem). Comparação v1 × v2 por diff automático de frases e hash das imagens.
- Nenhuma revisão humana nativa houve; o livro continua dizendo isso (corretamente).

---

# PARTE C — PROBLEMAS CRÍTICOS (P0)

### P0-01 — Revisão humana nativa ainda ausente (permanece)
Os Crediti dizem: «Non è ancora stato rivisto da un madrelingua brasiliano, né da un revisore editoriale italiano.» Correto, e deve continuar assim até a revisão ocorrer. Atualize os pacotes `REVISIONE_MADRELINGUA_PB.md` e `REVISIONE_EDITORIALE_IT.md` com **todas** as frases da v2 e as novas desta rodada. As **gravações do corgly.app**, se feitas por falantes nativos, ajudam a validar transcrições (AUD-04), mas não substituem a revisão de texto.

*Não há outros P0 abertos:* todos os P0 da auditoria anterior (nasalidade, *fácil*/*Brasil*, *gèha*/*già*/*nè'*/*viê*, *delicioso*, *logo*, *Antes de sairmos*, subtítulo da capa, título interno) foram verificados como corrigidos no texto da v2. Valide-os de novo após o redesign (T10).

---

# PARTE D — ITALIANO (pendências e novos)

**PEND-01 (P1) — Terminologia que sobrou.**
- «Ripresa» (cabeçalho da tabela do plano, p.105–106; «la colonna «Ripresa» dice che cosa torna», p.106; «Ripresa del capitolo 3», p.105) → «Ripasso» / «la colonna «Ripasso» dice che cosa torna» / «Ripasso del capitolo 3».
- «ti tornano», «ti torna» (tabela do plano, p.105–106; 5 ocorrências) → «ti riescono», «superi la verifica».
- Cap. 8, p.58: «*Peço onde fica o banheiro* non sta in piedi» → «*Peço onde fica o banheiro* è sbagliata».
- Legenda do infográfico p.103: «Il punto verde è la ripresa di quella settimana» (o infográfico será refeito: SVG-16).

**PEND-02 (P2) — Cap. 3, p.23.** «Se una parola ti esce «italiana», torna alla riga della tabella, non alla velocità.» → «Se una parola ti esce «all'italiana», torna alla riga della tabella invece di accelerare.»

**PEND-03 (P1) — Legendas de infográficos sem sentido ou enganosas** (os infográficos serão substituídos; a legenda deve sumir junto):
- p.85: «Il trattamento segue la scena. Non lo decide l'età di chi disegni.»
- p.63: «Ser classifica. Estar è lo stato. Ficar localizza. Non è permanente contro temporaneo.»
- p.80: «Ne e ci non si traducono. Resta il numero, o lá.» → se mantido: «*Ne* e *ci* non hanno un pronome corrispondente: resta il numero, o *lá*, o niente.»

**NEW-01 (P1) — Frases de bastidor no texto do leitor.** O executor anterior colocou no livro as pendências de produção. Para quem compra, isso soa como produto inacabado.
| Local | Texto atual | Ação |
|---|---|---|
| Crediti, p.2 | «Il PDF non contiene i file.» · «L'indirizzo preciso, il modo di accesso, chi registra e se la pista c'è già al lancio non sono in questa edizione.» | Remover. Substituir por: «L'audio complementare è su corgly.app[/PERCORSO]. [ISTRUZIONI DI ACCESSO]. [VOCI].» — com os campos preenchidos pelo autor |
| Crediti, p.2 | «I diritti del testo e delle illustrazioni sono di Pedro Corgnati. Anno, numero di edizione e contatto non sono in questa edizione: non c'è un ISBN.» | «© [ANNO] Pedro Corgnati. Tutti i diritti riservati. [EDIZIONE]. [CONTATTO].» Sem ISBN, **não mencionar ISBN**. Ver também NEW-08 |
| Cap. 3, p.23 | «Queste letture non sono ancora state confrontate con una registrazione.» | Remover do livro; manter em `PENDENZE.md` até AUD-04 |
| Cap. 6, p.43 | «Quale città userà la pista non è deciso in questa edizione.» | Remover; depois da gravação, escrever «Nella traccia ▶ 06-01 senti prima San Paolo, poi Rio» (ou o que for gravado) |
| Allegato H, p.123 | «Il PDF non le contiene.» · «L'indirizzo preciso… non sono in questa edizione.» | Mesma solução dos Crediti |

**Regra de build:** o PDF de venda não pode conter `[` + palavra em maiúsculas + `]` (T1-g). Enquanto os campos não forem preenchidos, gere apenas PDFs de revisão.

**NEW-02 (P2) — «pista» × «traccia».** O livro usa «Pista ▶ 03-01», «Piste», «la pista» e também «Ascolta la traccia». Em italiano, para o áudio de um livro, o termo corrente é **traccia**. Padronize: «Traccia ▶ 03-01», «le tracce», «ascolta la traccia».

---

# PARTE E — PORTUGUÊS BRASILEIRO (pendências e novos)

**NEW-03 (P2) — Cap. 8: os exercícios novos não testam *pedir* × *perguntar*.** O objetivo diz «scegli, in cinque situazioni nuove, tra *pedir* e *perguntar*», mas as respostas («*A que horas abre o museu?*», «*A conta, por favor.*», «*O cardápio, por favor.*») não usam nenhum dos dois verbos. **Mantenha** esses itens como parte (b), «Che cosa dici nella scena?», e acrescente uma parte (a) que exige a escolha, usando *ir* + infinitivo (ensinado nos Fondamenti):
> a) Dici a un amico che cosa stai per fare. Completa con *pedir* o *perguntar*.
> 1. Al museo: *Vou ___ a que horas abre.* 2. Al ristorante: *Vou ___ a conta.* 3. Al collega: *Posso te ___ um favor?* 4. Al passante: *Vou ___ se tem uma farmácia aqui perto.* 5. Al cameriere: *Vou ___ o cardápio.*
>
> Chiave: 1 *perguntar* · 2 *pedir* · 3 *pedir* · 4 *perguntar* · 5 *pedir*.

**PEND-04 (P1) — Cap. 10: faltam os passados irregulares.** O objetivo promete «racconti che cosa hai fatto ieri», mas *fiz* não aparece; *vi* é usado nos cap. 12 e 14 sem ser ensinado. Acrescente ao cap. 10, após a tabela «Infinito / Io, ieri», uma tabela compacta «Passati da riconoscere» (eu / ele-ela-você): *fazer* fiz/fez · *ter* tive/teve · *estar* estive/esteve · *ver* vi/viu · *vir* vim/veio · *dizer* disse/disse · *poder* pude/pôde · *querer* quis/quis · *trazer* trouxe/trouxe; e a 3.ª pessoa regular: *falou*, *comeu*, *partiu* (necessária para *chegou* e *ficou*, já usados). Acrescente o exercício: «Scrivi tre frasi su ieri con *fiz*, *fui* e un verbo regolare» (chave-modelo: *Ontem eu fiz um bolo. Fui ao mercado. Comprei pão.*). Inclua no pacote de revisão nativa.

**PEND-05 (P2) — Cap. 13, exercício 1** continua pedindo para decorar o percentual do estudo («nella maggior parte dei casi?» → «83,5%»). Memorizar dados de um estudo não é saber português. → «Parli con la nonna di un'amica brasiliana, poi con un collega. Quale trattamento scegli con ciascuno, e perché?» Chave: «Con la nonna, *a senhora*; con il collega, *você* o il nome. È la scelta di questo libro: la scena può cambiarla.»

---

# PARTE F — TRADUÇÕES (pendências)

| ID | Local (v2) | Original | Substituição |
|---|---|---|---|
| PEND-06 (P1) | Cap. 7, p.54 | «Vuoi un caffè? — Lo voglio. Però il bicchiere è sporco. — Ne prendo un altro.» e «*Quero* non è la parola «sì». Ripete *quer*: vale «lo voglio».» | «Vuoi un caffè? — Sì, grazie. Però il bicchiere è sporco. — Te ne prendo un altro.» e «*Quero*, alla lettera «(lo) voglio», è il modo normale di dire sì a un'offerta: ripete il verbo *quer*.» |
| PEND-07 (P1) | Cap. 13, p.87 | «Mi scusi, sa dov'è la farmacia? — Lo so, è lì all'angolo. — Grazie mille.» | «Mi scusi, sa dov'è la farmacia? — Sì, è lì all'angolo. — Grazie mille.» e, na nota sobre *Sei*: «alla lettera «(lo) so»: qui vale «sì».» |
| PEND-08a (P2) | Cap. 9, p.65 | «La sala è sporca, adesso. Questo fiume è sporco, di natura. Ieri tutti sono diventati stanchi.» | «La sala è sporca, adesso. Questo fiume è sporco (è sempre così). Ieri si sono stancati tutti.» |
| PEND-08b (P2) | Cap. 11, p.75 | «Se eu puder, vou. … «Se potrò, vado.»» | ««Se posso, ci vado.» L'italiano si accontenta del presente; il portoghese, per un fatto futuro ed eventuale, vuole *puder*.» |
| PEND-08c (P2) | Cap. 10, ex. 8 (p.71) | «Da bambino abitavi in campagna.» | «Da bambino abitavi in provincia, lontano dalla grande città.» (*interior* ≠ «campagna») |

---

# PARTE G — PRONÚNCIA, TRANSCRIÇÃO E ÁUDIO

**PEND-08 (P1) — Três transcrições fora da convenção:**
- Cap. 11, p.75: «quà'du èu scegà, **ti** lìgu» → «quà'du èu scegà, **ci** lìgu» (*te* átono = [tʃi], regra do cap. 5).
- Cap. 12, p.82: «**comprèi** pàu'» → «**co'prèi** pàu'» (*com* nasal).
- Cap. 7, p.54: «vosê chè **un** cafè?» → «vosê chè **u'** cafè?» (convenção: *um* artigo = *u'*).

**NEW-04 (P1) — Áudio prometido maior do que o existente.**
- Cap. 1 (p.10): «I testi di lettura hanno un audio complementare su corgly.app». Existem só 9 faixas; a maioria dos textos de leitura, diálogos e pares mínimos não tem faixa.
- A faixa ▶ 06-01 está no Allegato H e no plano, mas **não há marcador no cap. 6**.
- As faixas 03-01 e 03-02 estão marcadas na seção «L'audio e le altre voci», longe dos textos a que se referem.
- **Correção recomendada:** ampliar o roteiro para cobrir todo bloco que se lê em voz alta e marcar cada faixa **ao lado** do seu bloco. Proposta (≈ 40 faixas; o autor confirma):

| Faixa | Conteúdo |
|---|---|
| 03-01 / 03-02 | Primo e secondo testo |
| 03-03 | Palavras da «Tabella lettere e suoni» |
| 03-04 | Exemplos da legenda (*casa, você, não, rua, sonho, filho, chave, já, quem, queijo, guerra, aguentar, linguiça, tranquilo, festa*) |
| F-01 / F-02 / F-03 | Apresentação; frases dos verbos frequentes; perguntas |
| 04-01 / 04-02 | *lã/lá*, *mão/mau*; tabela das nasais |
| 05-01 / 05-02 / 05-03 | *tia, dia, onde, leite*; *casa, carro* + acentuação (*café, fácil, música, Brasil*); *avô/avó* |
| 06-01 / 06-02 / 06-03 | *festa/mesmo* SP e Rio (duas vozes, se possível); *caro/carro, falar, comer, bar, mar, senhor, favor*; *Brasil, mal, sul, papel, casa, sapato* |
| 07-01…07-04 | As duas cenas, o mini-diálogo, as palavras das tabelas de falsos amigos |
| 08-01 / 08-02 | Frases de *pedir/perguntar*; diálogos Ana–Bruno |
| 09-01 / 09-02 | Frases com *ficar*; texto de leitura |
| 10-01 | Texto breve |
| 11-01 / 11-02 | *vier/sairmos*; *puder/chegar/chover* |
| 12-01 / 12-02 | *Você tem caneta?*; texto de leitura |
| 13-01 | Diálogo «In strada» |
| 14-01 / 14-02 / 14-03 | Exemplos de objeto e próclise; frases fixas; mini-diálogo |
| 15-01 / 15-02 / 15-03 | Diálogo do bar; três cenas; recusas |
| D-01 | Frases do Allegato D |

  Se o autor decidir **não** ampliar: mude o cap. 1 para «Alcuni testi di lettura hanno un audio complementare: li riconosci dal simbolo ▶.» e acrescente o marcador 06-01 no cap. 6.
- Gere `COPIONE_AUDIO.md` (ID | página | texto PT exato | transcrição do livro | indicação de velocidade/variante).

**NEW-05 (P2) — `corgly.app` não é clicável** em nenhuma ocorrência. Transforme em link (`https://corgly.app/…`, após o autor confirmar o caminho) e teste em T4.

---

# PARTE H — FALSOS AMIGOS (pendências)
- **PEND-09 (P2)** — Sistema «†»: 127 adagas (antes 134). Continua marcando equivalentes básicos (*manteiga*, *carro*, *jantar*) e até o sentido **italiano** de *figa*. Confira cada equivalente num dicionário de PB (Aulete, já citado; ou Houaiss/Michaelis), registre o dicionário em `research.md` e remova as adagas confirmadas; mantenha † só onde a escolha for de fato editorial.
- **PEND-10 (P2)** — Allegato B: falta a coluna «Si legge» com a transcrição da forma portuguesa.
- **NEW-06 (P2)** — Os falsos amigos ganham ilustrações (IMG-VOC, PARTE M): cartões «trappola → giusta».

---

# PARTE I — PEDAGOGIA (pendências)
- **PEND-11 (P1)** — Cap. 11, p.73: «uno studio sull'insegnamento del portoghese in Italia **le** cita tra le difficoltà … [F46][F33]» → [F46] sustenta só o futuro do subjuntivo: «uno studio sull'insegnamento del portoghese in Italia cita il futuro del congiuntivo tra le difficoltà di chi parte da questa lingua [F46]. Nessuna delle due forme esiste in italiano [F33][F35].»
- PEND-04 (passados irregulares) e NEW-03 (exercícios do cap. 8): ver acima.
- **NEW-07 (P2)** — Valor visual da abertura de cada capítulo: o «errore tipico», ponto de partida declarado do método, hoje está escondido no texto. Transformá-lo num componente visual (LAY-03).

---

# PARTE J — EXERCÍCIOS · PARTE K — GABARITOS
Pendências: NEW-03, PEND-04, PEND-05. Depois de aplicá-las, refaça T3 (cada chave responde ao enunciado atual; nenhuma verificação cobra conteúdo de semana posterior). Nos exercícios situacionais (cap. 8, 13, 15, prova final), acrescente **ícones de cena** (museu, restaurante, farmácia, cardápio, telefone, e-mail) do conjunto SVG-ICON (M.6) para tornar a página menos densa.

# PARTE L — PLANO DE ESTUDOS
O novo plano está coerente. Pendências: PEND-01 (terminologia) e o redesign visual da tabela de 12 semanas (SVG-16), da série de flashcards (SVG-20) e da flashcard (SVG-21).

---

# PARTE M — PROGRAMA DE ILUSTRAÇÕES (núcleo desta rodada)

## M.1 Metas mensuráveis
| Indicador | Hoje (v2) | Meta |
|---|---|---|
| Páginas dos cap. 1–16 + Fondamenti com ilustração ou diagrama | 16 de ~104 (≈ 15%) | **≥ 55%** |
| Maior sequência de páginas só de texto dentro de um capítulo | até 7 | **≤ 2** (exceto chaves e notas) |
| Abertura ilustrada por capítulo | 0 | **19** (Orientamento, cap. 1–16, Fondamenti, Allegati) |
| Diálogos e textos de leitura com cena ou avatares | 0 de ~14 | **todos** |
| Diagramas com texto vivo (vetor) | 0 de 16 | **todos** |
| Imagens com texto/pseudotexto gerado por IA | — | **0** |
| Páginas totais | 123 | **≤ 135** (absorver as páginas quase vazias primeiro) |
| Tamanho do PDF | 6,5 MB | **≤ 35 MB** |

## M.2 Passo 1 — Inventário do banco `../corgly-desktop/public/` (obrigatório, antes de gerar qualquer imagem)
1. Liste recursivamente `png, jpg, jpeg, webp, svg, gif, avif`. Para cada arquivo: caminho, formato, dimensões, tamanho, hash MD5 e hash perceptual (`imagehash`). Elimine duplicatas.
2. Gere pranchas de contato por subpasta (ex.: 6 × 5 miniaturas com o nome do arquivo) e **olhe-as**.
3. Classifique cada imagem: `personagem` · `objeto/comida` · `lugar/cena` · `ícone` · `ilustração de palavra` · `UI/captura de tela` · `logo/marca` · `outro`. Registre o estilo (soft 3D, flat, foto, aquarela…) e a qualidade (1–3).
4. **Proveniência e direitos:** procure `LICENSE`, `README`, `CREDITS`, `package.json` e comentários. Para cada grupo, registre: gerado pelo projeto Corgly / biblioteca de terceiros (qual licença: MIT, CC-BY com atribuição, etc.) / desconhecido. **Não use em livro comercial imagens de origem desconhecida, logos de terceiros nem capturas de tela de terceiros** sem confirmação do autor.
5. Saída: `INVENTARIO_BANCO.csv` + `INVENTARIO_BANCO.md` (resumo com pranchas) + tabela de correspondência banco → necessidade (M.7): para cada IMG-ID, «usar arquivo X», «adaptar X (img2img para o estilo do livro)» ou «gerar».
6. **Prioridade:** banco (se o significado for exato, a qualidade for ≥ 2 e o estilo compatível) → adaptação do banco → geração nova.

## M.3 Sistema visual (três famílias, uma identidade)
| Família | Uso | Estilo | Origem |
|---|---|---|---|
| **Cenas** | Aberturas de capítulo, diálogos, situações | Ilustração editorial em guache, quente, igual à **capa atual** | Geração (um único modelo para toda a família) |
| **Objetos** | Vocabulário e falsos amigos | «Soft 3D» igual às 17 ilustrações atuais (p.14, 48, 50) | Banco ou geração com as atuais como referência |
| **Diagramas e ícones** | Pronúncia, gramática, mapas, plano, ícones de caixas | Vetor plano, texto vivo, paleta do miolo | **Código** (SVG/HTML), nunca gerador de imagem |

**Regra de consistência:** não misture modelos dentro de uma mesma família. Escolha Codex **ou** Grok para todas as cenas (e o mesmo para todos os objetos novos). Gere primeiro 3 testes, compare com a capa e com as ilustrações soft 3D atuais, escolha o modelo e mantenha-o.

**Paleta (medida no PDF atual):** texto `#252B2A` · papel `#FAF9F6` · bege `#F4EFE6` · rosa-claro `#F8EBE7` · verde-petróleo `#126B55` · azul-petróleo `#285E78` · terracota-escuro `#6E3A30` · ouro `#E5B45C` · verde-floresta da capa `#1F3A33`.

## M.4 Prefixos de estilo (copie literalmente em cada prompt)
```
[STYLE-SCENE]
Warm editorial gouache illustration for an adult language-learning book. Soft painterly brush
texture, gentle natural daylight, calm and friendly mood, clean composition with generous negative
space. Limited palette: deep forest green #1F3A33, teal green #126B55, petrol blue #285E78,
terracotta #B07050, warm cream #F4EFE6, soft gold #E5B45C, natural skin tones. Contemporary Brazil
with realistic everyday details; no clichés (no carnival, no favela, no beach-bikini, no football,
no parrots). Same visual style as the reference cover illustration. No text, no letters, no numbers,
no readable signage, no logos, no watermark. Anatomically correct hands with five fingers.
```
```
[STYLE-OBJECT]
Soft 3D clay-style render of a single everyday object, centered, three-quarter view, matte
materials, rounded friendly forms, soft studio light from the upper left, gentle contact shadow,
plain warm beige background #F4EFE6, square 1:1 composition with a 12% margin around the object.
Same style as the reference vocabulary images. No text, no letters, no logos, no people, no hands.
```

## M.5 Elenco recorrente (gere as fichas de personagem ANTES das cenas)
A capa já mostra uma brasileira e um italiano conversando; transforme-os no elenco do livro. Os nomes Ana e Bruno já aparecem no texto (Diagnosi, cap. 3, 8, 12, 14, 15). Luca é o **avatar do leitor italiano**: aparece nas cenas de erro típico.

| ID | Descrição fixa (copie literalmente) |
|---|---|
| CAST-ANA | `Ana — Brazilian woman, early 30s, warm light-brown skin, dark brown wavy hair in a low bun, small gold hoop earrings, cream short-sleeved blouse, olive trousers; expressive and friendly.` (= mulher da capa) |
| CAST-LUCA | `Luca — Italian man, late 30s, light olive skin, short dark brown hair, clean-shaven, light blue polo shirt; attentive, curious.` (= homem da capa) |
| CAST-BRUNO | `Bruno — Brazilian man, mid 30s, dark brown skin, short black curly hair, neat short beard, white shirt with rolled sleeves; relaxed and kind.` |
| CAST-LUCIA | `Dona Lúcia — Brazilian grandmother, mid 70s, tan skin, short silver hair, reading glasses on a chain, floral blouse, warm smile.` |
| CAST-RAFAEL | `Rafael — young Brazilian waiter, early 20s, medium brown skin, short wavy black hair, dark green apron over a white T-shirt.` |
| CAST-ANTONIO | `Sr. Antônio — Brazilian man, mid 60s, fair skin with sun lines, grey hair and grey mustache, short-sleeved checked shirt.` |
| CAST-MAE | `Ana's mother — Brazilian woman, late 50s, features similar to Ana, grey-streaked hair, cardigan.` |

**Ficha de personagem (IMG-CHAR-xx, não impressa):** `[STYLE-SCENE] Character reference sheet of [CAST-…]: full body front view, three-quarter view, and three head close-ups (neutral, smiling, puzzled), plain cream background.` Use a capa como referência de estilo e, quando o gerador aceitar **imagem de referência**, use a ficha em todas as cenas do personagem. Quando não aceitar, repita a descrição fixa literalmente. Recorte das fichas os **avatares circulares** para os diálogos (LAY-04).

## M.6 Regras de geração e controle de qualidade
- **Sem texto dentro da imagem.** Placas, telas, cadernos e lousas ficam em branco ou com formas abstratas. Toda palavra (PT/IT) entra como texto vivo no HTML.
- **Tamanhos:** abertura 2:1, alvo 2048 × 1024 px (mínimo 1654 × 827 = 140 × 70 mm a 300 ppi); cena 3:2, mínimo 1600 px de largura; objeto 1:1, mínimo 1024 px. Se o gerador não tiver a proporção exata, gere a mais próxima com margem e recorte. Ampliação só com upscaler de qualidade e conferência visual.
- **Formato no PDF:** cenas em JPEG q82–85 (lado maior ≤ 2000 px); objetos em PNG com fundo bege (ou JPEG, se o fundo for chapado).
- **Checklist de cada imagem** (registrar em `IMAGENS_QA.md`): significado exato (bate com o sentido **português** e com a legenda?) · mãos/olhos/membros corretos · nenhum pseudotexto · personagem consistente com a ficha (rosto, cabelo, roupa, tom de pele) · paleta e estilo da família · plausibilidade cultural brasileira · ausência de estereótipos · nenhum monumento protegido ou marca (**não desenhe o Cristo Redentor**: o uso comercial da imagem é reivindicado pela Arquidiocese do Rio; ilustre o Rio com calçadão de pedra portuguesa, morros e palmeiras) · recorte seguro para o layout · texto alternativo escrito.
- Regenere até passar. Guarde o prompt final, o modelo, a data e a semente (se houver) em `assets/manifest.json`.

## M.7 Lista de imagens (com prompts)

### M.7.1 Capa — IMG-COVER (P1)
Mantenha a composição atual (Ana e Luca à mesa de um café), com sinais brasileiros sutis e resolução de loja.
```
[STYLE-SCENE] [CAST-ANA] and [CAST-LUCA] talking at a small round café table by a large open window,
two small coffee cups (one a ribbed Brazilian "copo americano" glass of coffee), an open notebook.
Outside: a São Paulo street with a flowering yellow ipê tree, low apartment buildings with balconies,
and a black-and-white wave-pattern Portuguese stone sidewalk. Golden late-afternoon light.
Portrait 2:3, leave the top 30% calm and dark green for the title. No text.
```
Saída: 1600 × 2560 px (lojas) + versão para a página 1 do PDF. Título, subtítulo e autor em texto vivo. Remova o sobretítulo «PER CHI PARLA ITALIANO» (repete «per italofoni») ou troque-o por «Corso contrastivo». Ocupe a faixa vazia inferior. Teste a legibilidade com 160 px de largura.

### M.7.2 Aberturas de capítulo — IMG-OP (P1)
Faixa no topo da primeira página de cada capítulo, 140 × 70 mm (sangria lateral), acima do cabeçalho. Cada prompt começa com `[STYLE-SCENE]`, wide 2:1 e as descrições fixas dos personagens citados.

| ID | Página | Cena (prompt em inglês, após os prefixos) | Alt (IT) |
|---|---|---|---|
| OP-00 | 4 Orientamento | `Luca at a home desk in Italy (moka pot, geraniums on the balcony behind), an open book, a notebook, a smartphone with wired earbuds, a wall calendar with twelve blank squares; morning light, sense of a fresh start.` | Luca comincia il percorso alla scrivania. |
| OP-01 | 8 Cap. 1 | `Luca in his Italian apartment on a video call on a laptop; on the screen Ana waves from a sunny São Paulo apartment full of tropical plants; both smiling.` | Luca parla in videochiamata con Ana, in Brasile. |
| OP-02 | 12 Cap. 2 | `A Brazilian bakery counter (padaria). Luca points at a butter dish on the counter; behind the counter Rafael looks amused, with a thought bubble above his head containing a small grey donkey (picture only). Gentle humour.` | Luca chiede il burro; il cameriere pensa a un asino. |
| OP-03 | 18 Cap. 3 | `Luca reads the open book aloud at a kitchen table; soft abstract sound-wave ribbons (no letters) flow from his mouth; Ana sits beside him listening and making a small encouraging gesture.` | Luca legge ad alta voce, Ana ascolta. |
| OP-F | 26 Fondamenti | `An office kitchenette on a first workday: Luca introduces himself shaking hands with Bruno; Ana holds two coffee cups and smiles; blank ID badge on a lanyard.` | Luca si presenta a Bruno e Ana. |
| OP-04 | 31 Cap. 4 | `Luca practises in front of a bathroom mirror, one finger lightly touching the side of his nose; on the shelf a ball of cream wool yarn (visual pun on "lã").` | Luca prova le vocali nasali allo specchio. |
| OP-05 | 36 Cap. 5 | `A busy São Paulo bakery-café at morning rush: people chatting quickly at the counter, rhythmic repetition of cups and stools; Luca with a coffee, listening attentively, slightly overwhelmed.` | Una padaria affollata: la frase «mangiata». |
| OP-06 | 41 Cap. 6 | `Split composition with a soft vertical divide: left, Rio de Janeiro seaside promenade with black-and-white wave-pattern stone pavement, palm trees and green hills (no statue); right, a São Paulo street with tall apartment buildings and ipê trees. A small car drives across the divide.` | Rio e San Paolo: due modi di dire la *s*. |
| OP-07 | 46 Cap. 7 | `Family dinner at Ana's home: Dona Lúcia serves rice and beans, Ana and Bruno at the table; Luca holds up a ribbed drinking glass looking puzzled while the others laugh kindly; plates, bread, salad, a checked tablecloth.` | A cena da Ana: Luca scopre che *copo* è il bicchiere. |
| OP-08 | 57 Cap. 8 | `Diptych: left, Ana at home on a sofa holding a phone; right, Bruno at an office desk holding a hardcover book; a dotted path connects the two panels.` | Ana a casa, Bruno in ufficio, un libro da spostare. |
| OP-09 | 62 Cap. 9 | `Two moments of Ana: large, Ana teaching in a classroom in front of a blank blackboard; inset at right, the same Ana tired on a sofa at night.` | Ana è insegnante; stasera è stanca. |
| OP-10 | 67 Cap. 10 | `An old printed photo on a table shows Ana as a child in a small inland Brazilian town square with a white church; around it, present day: Ana dancing in the living room while Luca studies at the table.` | Ieri, da bambina, adesso. |
| OP-11 | 73 Cap. 11 | `Luca at a window holding his phone, looking at heavy rain over São Paulo rooftops; a closed umbrella leans by the door. Thoughtful mood.` | Se piove, non vado. |
| OP-12 | 79 Cap. 12 | `A Brazilian street market (feira livre): stalls of mangoes, papayas, bananas and apples; Luca buys three apples from a smiling vendor; a paper bag with bread under his arm.` | Alla feira: tre mele, del pane. |
| OP-13 | 84 Cap. 13 | `Sunday lunch on a family porch: Ana hugs Dona Lúcia; Luca shakes hands respectfully with Sr. Antônio; warm, affectionate atmosphere.` | Chi chiamare *você*, chi *o senhor*. |
| OP-14 | 89 Cap. 14 | `Friends chatting and laughing at an outdoor table of a corner café-bar: Ana, Bruno and Luca, casual gestures, late afternoon.` | Parlare tra amici. |
| OP-15 | 96 Cap. 15 | `At a bar counter, Rafael brings a small coffee cup and a plate of round golden "pão de queijo" cheese rolls to Luca, who smiles and raises a hand politely.` | Al bar: chiedere con cortesia. |
| OP-16 | 102 Cap. 16 | `Top-down view of Luca's tidy desk: a small box of blank flashcards, a kitchen timer, the open book, a phone with earbuds, a pencil, a coffee cup, a wall calendar.` | Il kit dello studio quotidiano. |
| OP-ALL | 112 Allegati | `Flat lay on a cream desk: the book, a dictionary, flashcards, reading glasses, a pencil, a coffee cup.` | Gli strumenti da consultare. |

### M.7.3 Cenas de diálogo e leitura — IMG-SC (P1)
Largura 90–120 mm, 3:2, junto ao bloco correspondente. `[STYLE-SCENE]` + descrições fixas.

| ID | Página / bloco | Cena | Alt (IT) |
|---|---|---|---|
| SC-03a | 22 Primo testo | `Ana in front of her São Paulo apartment building in the morning, waving, a work bag on her shoulder; her office is visible a few blocks away.` | Ana si presenta: abita e lavora a San Paolo. |
| SC-03b | 22 Secondo testo | `Ana and her mother at a kitchen table; her mother, a teacher, corrects school notebooks (blank pages); a family photo on the wall.` | Ana e sua madre, insegnante. |
| SC-07a | 48 Scena «O presunto está no prato…» | **Objeto composto**, `[STYLE-OBJECT]`: `slices of cooked ham on a white plate next to a ribbed drinking glass with visible smudges.` | Il prosciutto sul piatto, il bicchiere sporco. |
| SC-07b | 50 «A calça está na gaveta» | `[STYLE-OBJECT]`: `an open wooden drawer with neatly folded trousers inside.` | I pantaloni nel cassetto. |
| SC-07c | 54 Mini-dialogo | `Ana offers coffee to Luca in her kitchen; Luca points at a smudged glass; Ana reaches for a clean one.` | Ana offre un caffè, il bicchiere è sporco. |
| SC-09 | 65 Testo di lettura | `The morning after a party: a messy living room with cups and confetti; friends tired on the sofa, one yawning.` | La sala è sporca, tutti stanchi. |
| SC-10 | 70 Un testo breve | `Split: left, Ana dancing to music in the living room; right, Luca studying with the book at the table.` | Lei balla, lui studia. |
| SC-12 | 82 Testo di lettura | `Luca leaving a market stall with bread and a wedge of cheese in a paper bag, chatting with Ana.` | Pane e un po' di formaggio. |
| SC-13 | 87 In strada | `On a sidewalk, Luca politely asks Sr. Antônio for directions; on the corner a pharmacy marked only by a green cross sign (no text); Sr. Antônio points toward it.` | Luca chiede la farmacia a un signore. |
| SC-14 | 93 Mini-dialogo | `Ana and Bruno meet on the street and look toward a small corner café where Luca waits at a table.` | Ana è al bar all'angolo. |
| SC-15a | 98 Al bar | `Luca at a bar table raises his hand toward Rafael, who comes over with a bottle of water.` | Al bar: un'altra acqua. |
| SC-15b | 99 Al lavoro | `In an open-plan office Luca asks Ana for help, pointing at a stack of report pages (no readable text) and a desk calendar.` | Al lavoro: aiutarmi con il rapporto. |
| SC-15c | 99 Mini-dialogo al bar | Reutilize OP-15 se a página for a mesma; se não, close de Rafael com *cafezinho* e *pão de queijo*. | — |

### M.7.4 Vocabulário e falsos amigos — IMG-VOC (P1/P2)
Família «soft 3D», 1:1. Primeiro procure no banco. Use as 17 imagens atuais como **referência de estilo**. Diagrame em **cartões pareados «trappola → giusta»** (LAY-05), não em grades soltas.

| ID | Prior. | Objeto (prompt após `[STYLE-OBJECT]`) | Card |
|---|---|---|---|
| VOC-GUARDAR | P2 | `a lidded storage box with folded clothes being put away` | *guardar* = mettere via |
| VOC-OLHAR | P2 | `a pair of binoculars` | per «guardare»: *olhar* |
| VOC-MAQUINA | P2 | `a vintage sewing machine` | *máquina* = apparecchio |
| VOC-PONTE | P2 | `a small arched stone bridge over a stream, diorama` | *a ponte* (femminile) |
| VOC-SUBIR | P1 | `a short staircase going up` | «salire» = *subir* |
| VOC-SAIR | P1 | `an open front door with bright daylight outside` | *sair* = uscire |
| VOC-ROXO | P1 | `a purple scarf, folded` | *roxo* = viola |
| VOC-VERMELHO | P1 | `a ripe red tomato` | «rosso» = *vermelho* |
| VOC-SALSA | P1 | `a fresh bunch of flat-leaf parsley` | *salsa* = prezzemolo |
| VOC-MOLHO | P1 | `a small bowl of tomato sauce` | «sugo» = *molho* |
| VOC-PESCA | P2 | `a fishing rod with a reel` | *pesca* = l'attività |
| VOC-PESSEGO | P1 | `a ripe peach` | «pesca», il frutto = *pêssego* |
| VOC-TOALHA | P1 | `a folded bath towel` | *toalha* = asciugamano |
| VOC-TOALHA-MESA | P1 | `a small table covered with a checked tablecloth` | «tovaglia» = *toalha de mesa* |
| VOC-MARMITA | P2 | `a metal lunch tin with lid` | «gavetta» = *marmita* |
| VOC-BOLSO | P1 | `the back pocket of blue jeans, close-up` | *bolso* = tasca |
| VOC-BOLSA | P1 | `a leather handbag` | «borsa» = *bolsa* |
| VOC-LENCO | P2 | `a folded cotton handkerchief` | *lenço* = fazzoletto |
| VOC-LENCOL | P2 | `a bed made with a white sheet` | «lenzuolo» = *lençol* |
| VOC-CAMERA | P2 | `a compact photo camera` | *câmera* = macchina fotografica |
| VOC-QUARTO | P2 | `a small bedroom diorama with a bed and a window` | camera da letto = *quarto* |
| VOC-PALESTRA | P1 | `a lectern with a microphone on a small stage` | *palestra* = conferenza |
| VOC-ACADEMIA | P1 | `dumbbells and a kettlebell` | «palestra» = *academia* |
| VOC-SEDE | P2 | `a glass of cold water with droplets` | «sete» = *sede* |
| VOC-MACIO | P3 | `a fluffy pillow` | «morbido» = *macio* |
| VOC-FIGA | P3 | `a small carved wooden figa amulet pendant on a cord` | *figa* = amuleto |
| VOC-PRESENTE | P3 | `a wrapped gift box with a ribbon` | «dono» = *presente* |
| VOC-ESTANCIA | P3 | `a ranch gate with a few cattle and open grassland, diorama` | *estância* = fattoria |
| VOC-GRAMADO-v2 | P1 | `a patch of lawn with visible grass blades and a small daisy` (substitui o retângulo verde da p.48, irreconhecível) | *gramado* = prato (erba) |
| VOC-LA / VOC-MAO / VOC-PAO | P2 | `a ball of cream wool yarn` · `an open hand, palm up` · `a crusty bread roll` | cap. 4: *lã*, *mão*, *pão* |

Palavras abstratas (*súbito*, *caro*, *esperto*, *acordar*, *assistir*, *galera*, *pronto/Alô*, *rubrica*) **não** precisam de imagem; use um ícone de cena (SVG-ICON) quando ajudar.

## M.8 Texto alternativo e legendas
Toda imagem tem `alt` em italiano, que descreve a **informação** («Il cameriere pensa a un asino: in portoghese *burro* è l'asino»), e legenda curta só quando acrescenta algo. Nada de legendas-bordão do tipo «La forma inganna».

---

# PARTE N — DIAGRAMAS VETORIAIS (substituem os 16 cartões raster)

**Regra:** todos em SVG ou HTML/CSS gerados por código, com texto vivo ≥ 8 pt, paleta do miolo, sem o traço laranja decorativo, com `alt`/`<title>`. Nunca gere diagrama com IA de imagem (ela erra anatomia, mapas e texto).

| ID | Pág. v2 | Hoje | Ação |
|---|---|---|---|
| SVG-01 | 9 | Cartões «0,80 / brasiliano» | **Remover** (a abertura OP-01 já cumpre a função visual) |
| SVG-02 | 12 | 6 cartões de falsos amigos | **Remover** (3.ª repetição das mesmas palavras) |
| SVG-03 | 21 | não/filho/chave | Substituir por **cartão-legenda visual** (SVG-24) |
| SVG-04 | 32 | Cartões mão/mau/lã/lá | **Perfil de cabeça simplificado**, 2 painéis: «*lá* — aria solo dalla bocca» (palato mole levantado, 1 seta) × «*lã* — aria da bocca e naso» (palato mole abaixado, 2 setas); rótulos «orale»/«nasale»; transcrições *là*/*là'* |
| SVG-05 | 37 | Barras *lèici/càza/brazìu* (corrigidas, mas raster; o rótulo «Bra» sai da barra) | Refazer em vetor; rótulos centrados nas barras |
| SVG-06 | 42 | Cartões rua/Brasil/casa | Três mini-esquemas: garganta (*r* forte, *hùa*), lábios arredondados (*l* → *u*, *brazìu*), mão na garganta com ondas (*s* sonora, *càza*) |
| SVG-07 | 50 | Ícones copo/taça | **Remover** (duplica a p.48) |
| SVG-08 | 58 | Cartões Ana/Bruno | **Mapa**: casa de Ana (esq.) e escritório de Bruno (dir.), livro no escritório, seta escritório → casa; balões com avatares: Ana «*Traz o livro!*» (seta chegando: «verso chi parla»), Bruno «*Vou levar o livro.*» (seta saindo: «via da chi parla»); 2.º painel: «*Você vem?*» — «*Vou!*» (it.: «Vengo!») |
| SVG-09 | 63 | 3 cartões ser/estar/ficar | **Árvore de decisão** com as perguntas do capítulo → *ser* / *estar* / *ficar* (três ramos: luogo fisso, cambiamento, restare) |
| SVG-10 | 68 | Linha do tempo com 3 pontos iguais | Linha com marca «adesso»: ponto (*Ontem trabalhei*), barra longa no passado (*Quando era criança, morava…*), barra interrompida por um ponto (*Estava estudando quando ele chegou*), traços repetidos até agora (*Tenho falado*), barra que cruza «adesso» (*Estou estudando*) |
| SVG-11 | 74 | 2 cartões | Quadro 2 × 2: *se*/*quando* × «abituale o già vero → presente» / «futuro ed eventuale → congiuntivo futuro»; à parte: «Domanda diretta: *Quando você vem?*» |
| SVG-12 | 80 | Cartões IT/PT | Manter a ideia: «*Ne prendo tre*» com *ne* riscado → «*Vou levar três*»; nova legenda (PEND-03) |
| SVG-13 | 85 | «Você quer? / O senhor quer? / A gente vai.» (mistura tratamento com 1.ª pessoa) | Eixo «vicinanza ↔ distanza» com avatares: *você* (Bruno, colega) … *a senhora* (Dona Lúcia) … *o senhor* (Sr. Antônio); *a gente* fora do diagrama |
| SVG-14 | 90 | 3 cartões de registro | «Escada» de três degraus com ícones (chat do amigo, balcão, e-mail): *Cê tá onde?* → *Você está onde?* → *Onde você está?* |
| SVG-15 | 97 | 4 cartões de funções | **Semáforo**: verde «accettare» (*Claro! / Pode ser.*), vermelho «rifiutare» (*Hoje não vou poder.*), amarelo «controllo e ti dico» (*Vou ver se consigo e te aviso.*) |
| SVG-16 | 103 | 12 círculos e pontos | Matriz semanas (1–12) × unidades: cheio = nuovo, contorno = ripasso, estrela = verifica/prova, nota musical = traccia audio |
| **Novos** | | | |
| SVG-17 | 86 (cap. 13) | — | **Mapa do Brasil** (base pública: Natural Earth admin-1 ou IBGE) com o uso de *tu* conforme [F41]: «più comune» (RS, SC, parte do PR, Nordeste exceto a maior parte da Bahia), «molto frequente» (Norte, Rio), «quasi assente» (São Paulo). Legenda «indicativo, secondo [F41]». Não desenhe fronteiras dialetais que a fonte não sustenta |
| SVG-18 | 43 (cap. 6) | — | Mini-mapa com dois pinos: São Paulo «*fèsta*, *mèzmu*» × Rio «*fèshta*, *mèjmu*» |
| SVG-19 | 33 (cap. 4) | — | Pino no Espírito Santo para a nota regional veneta [F12] (opcional, P3) |
| SVG-20 | 103 (cap. 16) | — | Linha do tempo das revisões 1 → 3 → 8 → 21 dias, com o exemplo «lunedì → martedì → venerdì → sabato…» |
| SVG-21 | 103 (cap. 16) | — | Flashcard frente/verso: frente «*mão o mau?*», verso «*mão* = mano, nasale, *màu'*» |
| SVG-22 | todas | — | **Conjunto de ícones** (traço 1,5 px, cantos arredondados): obiettivo (alvo), da ricordare (alfinete), attività (lápis), risposte (visto), trappola (triângulo de aviso), nota regionale (pino de mapa), traccia audio (▶ em círculo), 25 minuti (cronômetro), e cenas para exercícios (museu, restaurante/conta, farmácia, cardápio, telefone, e-mail, mercado) |
| SVG-23 | 26–30 | — | Fondamenti: tabela de pessoas com avatares (eu = Luca, você = Ana, ele/ela = Bruno/Ana, a gente/nós = grupo) |
| SVG-24 | 18–21 + Allegato A | — | **Cartão-legenda da transcrição**: 8 «chaves» grandes com exemplo: *à* sillaba forte (*càza*) · *'* naso (*nàu'*) · *h* r in gola (*hùa*) · *z* s sonora (*càza*) · *sh* (*fèshta*) · *gn/gli* brevi (*sògnu*, *fìgliu*) · *sci* (*sciàvi*) · *ch* = k (*chèi'*). Repetir em formato compacto no Allegato A |

---

# PARTE O — SISTEMA DE PÁGINA (refinamento visual)

**LAY-01 (P1) — Abertura de capítulo.** Ilustração OP (140 × 70 mm, sangria lateral) → rótulo do tipo com ícone e cor (Pronuncia, Lessico, Grammatica, Parlato, Piano) → número grande do capítulo em ouro → título → cartão de objetivo (hoje «OBIETTIVO») → cartão «Errore tipico» (LAY-03).

**LAY-02 (P2) — Cor por tipo de capítulo e abas laterais.** Aplique uma cor por tipo de forma coerente: Pronuncia = azul-petróleo `#285E78`; Lessico = terracota `#6E3A30` sobre rosa-claro; Grammatica = verde-petróleo `#126B55`; Parlato = ouro escuro `#8A6424`; Piano/Consulta = verde-floresta `#1F3A33`. Use-a no rótulo, no cabeçalho das tabelas, no ícone e numa **aba lateral** na borda externa (12 × 30 mm, com o número do capítulo), que ajuda a navegar no PDF. Corrija as tabelas fora da cor do tipo (ex.: as tabelas verdes do cap. 5).

**LAY-03 (P1) — Cartão «Errore tipico».** Dois painéis: à esquerda, avatar de Luca e «Diresti» com a forma errada riscada em vermelho-terroso; à direita, avatar de Ana e «In portoghese» com a forma correta em verde. Use **só pares que já estão no texto**:
| Cap. | Diresti | In portoghese |
|---|---|---|
| 2 | *Queria burro* (per il burro) | *Queria manteiga* |
| 3 | *filho* letto «filo» | fìgliu |
| Fond. | *você falo* | *você fala* |
| 4 | *não* chiuso come «anno» | nàu' |
| 5 | *leite* → lèite | lèici |
| 6 | *passo* con la doppia | pàsu |
| 7 | *sair* per «salire» | *subir* |
| 8 | *Peço onde fica o banheiro* | *Pergunto onde fica o banheiro* |
| 9 | *Sou cansado* (oggi) | *Estou cansado* |
| 10 | *Tenho comido* (fatto finito) | *Comi* |
| 11 | *Quando você vem, me avisa* | *Quando você vier, me avisa* |
| 12 | *Ne tenho dois* | *Tenho dois* |
| 13 | *A gente vamos* | *A gente vai* |
| 14 | *Diz-me* | *Me diz* |
| 15 | *Vou ver se consigo* (per dire no) | *Hoje não vou poder* |

**LAY-04 (P1) — Componente de diálogo.** Substitua o bloco «DIALOGO» atual (texto corrido em itálico) por linhas com **avatar circular** (18 mm) do personagem que fala, balão com o PT em negrito, a transcrição embaixo em Source Sans 3 itálico azul-petróleo, o selo «▶ 15-01» no canto e a tradução italiana em bloco separado (cinza, recolhível no PDF de tela). Para falas sem personagem definido, use um avatar neutro.

**LAY-05 (P1) — Cartões de falsos amigos.** Pares lado a lado: à esquerda, «Trappola» (ícone de aviso, imagem do sentido **português**, palavra PT, «non è …»); à direita, «Di'» (imagem do sentido italiano, palavra PT correta). 2 pares por linha, cartões de ~32 mm de altura. Mantenha as tabelas completas depois dos cartões (servem para consulta).

**LAY-06 (P2) — Ícones nas caixas** (SVG-22) em «Obiettivo», «Da ricordare», «Attività», «Risposte», «Nota regionale», «Note e fonti». Remova o traço laranja decorativo dos quadros.

**LAY-07 (P2) — Transcrição distinta.** Todo trecho de transcrição em `<span class="tr" lang="it-x-trascr">`, Source Sans 3 itálico azul-petróleo, sempre igual: o leitor distingue «palavra portuguesa» de «leitura» à primeira vista.

**LAY-08 (P2) — «Regola in una riga».** Em cada capítulo, destaque a regra principal num quadro de citação grande (EB Garamond 14 pt, cor do tipo), retirada do «Da ricordare» (ex.: cap. 9 «Lo stato di adesso è *estar*: *Estou cansado*.»).

**LAY-09 (P2) — Exercícios.** Numeração em círculos coloridos, ícone de cena (SVG-22) nos exercícios situacionais, linhas de resposta para quem imprime. A chave continua no fim do capítulo.

**LAY-10 (P3) — Tipografia de tela.** Se o PDF for vendido sobretudo para tela, suba o texto para 11 pt e as tabelas para 9,5 pt **depois** de absorver as páginas quase vazias (P.1); reavalie a contagem de páginas.

---

# PARTE P — DIAGRAMAÇÃO PÁGINA POR PÁGINA (v2)

| ID | Pág. | Problema | Correção |
|---|---|---|---|
| P-01 | 7 | Página com 2 linhas (fim da chave da Diagnosi) — **nova** na v2 | Reflow; se sobrar espaço, OP-01 pode começar na página seguinte sem página vazia |
| P-02 | 25, 35, 45, 56, 61, 95 | Páginas com 6–20% de ocupação (notas/chave isoladas) | Eliminar quebras forçadas antes de «Note e fonti»/«Chiave»; usar o espaço que sobrar para cenas IMG-SC do capítulo |
| P-03 | 30, 40, 66, 72, 101, 111 | Ocupação 40–60% no fim do capítulo | Idem |
| P-04 | **74–75** | Tabela de conjugação *falar/ir* partida (nós na p.74, vocês na p.75) — **pendente** | `break-inside: avoid` em tabelas com ≤ 8 linhas |
| P-05 | 28–29, 75–76, 112–113 | Tabelas curtas partidas | Idem |
| P-06 | 6–7, 29, 39, 60 | Caixas de exercício com 1–2 itens antes da quebra | `orphans`/`widows` ≥ 3; caixas com ≤ 8 itens sem quebra |
| P-07 | 14, 48 | Imagem órfã na última linha da grade | Grade 4 + 3, ou cartões pareados (LAY-05) |
| P-08 | 9, 12, 50 | Infográficos a remover | SVG-01, -02, -07 |
| P-09 | Marcadores PDF | Títulos colados («Capitolo 01 · La scelta Perché…») | `bookmark-label: "1. Perché il portoghese…"` |

---

# PARTE Q — BIBLIOGRAFIA (pendências)
- **PEND-12 (P1)** — Os links da Treccani **continuam quebrados** no PDF: o texto mostra a URL completa, mas o destino gravado termina em `…_(Enciclopedia-dell` (F33, F35, F38). No `href`, codifique o apóstrofo como `%27`.
- **PEND-13 (P1)** — F61 continua apontando para `test-ojs-unimi-it.archicoop.it`. Localize o artigo no site oficial de *Italiano LinguaDue* e troque, se confirmado; senão, registre.
- **PEND-14 (P1)** — Confirmar se os percentuais de F61 (cap. 13) descrevem o PB ou o italiano de aprendizes brasileiros; e se F59 classifica a justificativa como «non vera» (cap. 15: «Una giustificazione non vera compare nel 49,81%…»). Na dúvida: «una giustificazione (una scusa)».
- **PEND-15 (P2)** — Verificar F19, F41, F46, F63, F65, F67 no original e registrar em `research.md`.
- **PEND-16 (P2)** — Fontes de autoridade para as afirmações centrais (hoje Wikipedia): verificar os dados e então citar, por exemplo, Barbosa & Albano (2004, *JIPA*), Cristófaro Silva (*Fonética e fonologia do português*), Castilho (*Nova gramática do português brasileiro*), Bagno (*Gramática pedagógica do português brasileiro*).
- **SVG-17** usa F41: a legenda deve citá-la.

---

# PARTE R — QUALIDADE TÉCNICA
- **PEND-17 (P1)** — `/Lang` ainda é `pt-BR`: use `<html lang="it">` e `lang="pt-BR"` nos trechos portugueses.
- **PEND-18 (P1)** — PDF sem tags (`Tagged: no`). Gere com tags (`weasyprint --pdf-tags` ou `--pdf-variant pdf/ua-1`, se a versão suportar); `alt` em todas as imagens; diagramas com texto vivo. Não declare acessibilidade sem validação por ferramenta (veraPDF/PAC).
- **PEND-19 (P1)** — Capa ainda em 832 × 1248 px: IMG-COVER.
- **NEW-08 (P2)** — Crediti: «I diritti … delle illustrazioni sono di Pedro Corgnati». Ilustrações geradas por IA e imagens do banco podem ter situação de direitos diferente (termos do serviço, licenças de terceiros). Peça ao autor que confirme com assessoria; se houver imagens de terceiros do banco, acrescente os créditos/atribuições exigidos pela licença.
- **R.1** — Orçamento de peso: JPEG q82–85, lado maior ≤ 2000 px; PDF final ≤ 35 MB. Fontes continuam incorporadas.
- **R.2** — A ferramenta `pypdf` acusa «startxref found while searching for %%EOF»; `qpdf --check` não encontra erros. Depois do novo build, rode `qpdf --check` e abra o PDF em dois visualizadores.

---

# PARTE S — ARQUIVOS E ORGANIZAÇÃO
```
assets/
  style/STYLE_GUIDE.md        # prefixos, paleta, regras (M.3–M.6)
  cast/IMG-CHAR-*.png         # fichas de personagem (não impressas) + avatares recortados
  openers/IMG-OP-*.jpg
  scenes/IMG-SC-*.jpg
  vocab/IMG-VOC-*.png         # incluindo as 17 atuais
  diagrams/SVG-*.svg
  icons/SVG-22-*.svg
  maps/SVG-17.svg, SVG-18.svg (+ fonte dos dados geográficos e licença)
  manifest.json               # id, arquivo, origem (banco|gerado|adaptado), caminho no banco, modelo, prompt, data,
                              # semente, página, legenda, alt, licença/termos, status QA
INVENTARIO_BANCO.csv / .md
IMAGENS_QA.md
```
Toda imagem do PDF deve estar no `manifest.json`, e todo item do manifest com status «usar» deve aparecer no PDF (T12).

---

# PARTE T — VALIDAÇÃO
- **T1 — Lint de conteúdo:** (a) nenhuma vogal + `n'` em transcrição; (b) `ti lìgu`, `comprèi`, `chè un ` = 0; (c) «Ripresa», «ti torna», «non sta in piedi», «Lo voglio», «Lo so, è lì», «di natura», «Se potrò, vado», «in campagna» = 0; (d) «in questa edizione», «Il PDF non», «non è deciso», «non sono ancora state confrontate» = 0; (e) «Pista» = 0 (→ «Traccia»); (f) «le cita tra le difficoltà» = 0; (g) nenhum `[MAIÚSCULAS]` no PDF de venda.
- **T2 — Áudio:** cada ID ▶ do texto existe no Allegato H e no `COPIONE_AUDIO.md`, e vice-versa; cada marcador fica ao lado do bloco correspondente; `corgly.app` é clicável.
- **T3 — Exercícios ↔ chaves**, incluindo NEW-03, PEND-04 e PEND-05.
- **T4 — Links:** todos os externos respondem 200/3xx (registre falhas temporárias); Treccani e F61 corrigidos; internos apontam para a página certa.
- **T5 — Metadados:** `Title`, `Author` ok; `/Lang it`; `Tagged: yes` (se possível).
- **T6 — Inspeção visual (obrigatória):** renderize **todas** as páginas (`pdftoppm -r 60`) em pranchas de contato e as páginas com imagem ou tabela a 110 dpi; **olhe-as**; corrija; reexporte; repita até passar. Anexe as pranchas finais.
- **T7 — Métricas visuais (M.1):** script com `pdfplumber` que calcula, por página, a área de imagens e de desenhos vetoriais; relatório com a % de páginas com visual nos cap. 1–16 + Fondamenti, as maiores sequências sem visual e as páginas com ocupação < 40%.
- **T8 — QA de imagens:** `IMAGENS_QA.md` com o checklist M.6 preenchido para cada imagem, mais uma prancha só com os personagens recorrentes lado a lado (consistência).
- **T9 — Antes × depois:** diff de frases v2 × v3; toda alteração tem ID; nenhuma frase, exemplo ou exercício removido sem ID.
- **T10 — Regressões:** reconfira as correções da v2 (nasalidade, *ghèha*, *gìa*, *nè*, *vièh*, *fácil*, gráfico de *Brasil*, *delicioso*, *logo*, *Prima che usciamo*, subtítulo da capa, metadados).
- **T11 — Ortografia:** `it_IT` no italiano, `pt_BR` nos trechos PT.
- **T12 — Manifest ↔ PDF** (PARTE S).

---

# PARTE U — ENTREGÁVEIS
1. Fontes corrigidas (todos os `.md`/HTML/CSS) e o PDF v3.
2. `assets/` completo (PARTE S), `manifest.json`, `STYLE_GUIDE.md`, fichas de personagem.
3. `INVENTARIO_BANCO.csv/.md` com pranchas de contato e a tabela banco → necessidade.
4. `IMAGENS_QA.md` e o relatório de métricas visuais (T7), com pranchas de contato antes/depois.
5. `COPIONE_AUDIO.md`.
6. `CHANGELOG.md`, `PENDENZE.md`, `RELAZIONE_FINALE.md` (o que foi feito, testes T1–T12, limitações, o que não foi feito e por quê).
7. `REVISIONE_MADRELINGUA_PB.md` e `REVISIONE_EDITORIALE_IT.md` atualizados.

---

# PARTE V — CRITÉRIOS DE APROVAÇÃO
**Pronto para validação editorial:** todas as PEND e NEW de P1 resolvidas; T1–T12 aprovados; metas M.1 atingidas; zero imagens com pseudotexto ou erro anatômico; elenco consistente; nenhum diagrama raster com texto; páginas ≤ 135 e PDF ≤ 35 MB; nenhuma frase de bastidor no texto.

**Pronto para venda:** além disso, revisão nativa de PB e revisão editorial italiana concluídas (P0-01) e registradas pelo autor; campos do áudio preenchidos e faixas no ar, conferidas com as transcrições; direitos das imagens confirmados (banco e IA); Crediti verdadeiros.

---

# PARTE W — MATRIZ POR CAPÍTULO (visual + conteúdo)

| Parte | Visual | Conteúdo pendente |
|---|---|---|
| Capa / Crediti / Indice | IMG-COVER; ícones no índice por tipo | NEW-01 (Crediti), NEW-08, PEND-19 |
| Orientamento (4–7) | OP-00; ícone «Attività» na Diagnosi; P-01 | — |
| Cap. 1 (8–11) | OP-01; remover SVG-01 | Ajustar a frase do áudio (NEW-04) |
| Cap. 2 (12–17) | OP-02; LAY-03; remover SVG-02; cartões VOC (guardar/olhar, máquina, ponte) + os 7 atuais em LAY-05 | PEND-09 (†) |
| Cap. 3 (18–25) | OP-03; SVG-24 (cartão-legenda); SC-03a/b; LAY-07; traccia ao lado de cada texto | PEND-02; NEW-01 (frase das gravações); NEW-02 |
| Fondamenti (26–30) | OP-F; SVG-23; ícone de produção; P-05 | — |
| Cap. 4 (31–35) | OP-04; SVG-04 (perfil boca/nariz); VOC-LA/MAO/PAO; SVG-19 (opc.) | Traccia 04-02 (NEW-04) |
| Cap. 5 (36–40) | OP-05; SVG-05 vetorial; cor das tabelas (LAY-02) | Tracce 05-02/03 |
| Cap. 6 (41–45) | OP-06; SVG-06; SVG-18 | NEW-01 (frase da cidade); marcador ▶ 06-01 (NEW-04) |
| Cap. 7 (46–56) | OP-07; SC-07a/b/c; VOC (≈ 20 cartões LAY-05); VOC-GRAMADO-v2; remover SVG-07; P-07 | PEND-06; PEND-08 (*u'*); PEND-09 |
| Cap. 8 (57–61) | OP-08; SVG-08 (mapa Ana–Bruno); ícones nos exercícios | NEW-03; PEND-01 («non sta in piedi») |
| Cap. 9 (62–66) | OP-09; SVG-09; SC-09 | PEND-08a |
| Cap. 10 (67–72) | OP-10; SVG-10; SC-10 | PEND-04; PEND-08c |
| Cap. 11 (73–78) | OP-11; SVG-11; P-04 | PEND-08b; PEND-08 (*ci lìgu*); PEND-11 |
| Cap. 12 (79–83) | OP-12; SVG-12; SC-12 | PEND-08 (*co'prèi*); PEND-03 (legenda) |
| Cap. 13 (84–88) | OP-13; SVG-13; SVG-17 (mapa do *tu*); SC-13 | PEND-05; PEND-07; PEND-14 |
| Cap. 14 (89–95) | OP-14; SVG-14; SC-14; LAY-04 | — |
| Cap. 15 (96–101) | OP-15; SVG-15 (semáforo); SC-15a/b; LAY-04 | PEND-14 (F59) |
| Cap. 16 (102–111) | OP-16; SVG-16; SVG-20; SVG-21; ícones de semana | PEND-01 (Ripresa, ti torna) |
| Allegati (112–123) | OP-ALL; SVG-24 compacto no A; coluna «Si legge» no B; selos ▶ no H | PEND-10; PEND-12; PEND-13; NEW-01 (H) |

---

# PARTE X — RASTREABILIDADE (resumo)
| IDs | Prior. | Validação |
|---|---|---|
| P0-01 | P0 | V (venda) |
| PEND-01…08, PEND-11…14, PEND-17…19 | P1 | T1, T3, T4, T5, revisões humanas |
| NEW-01, NEW-04 | P1 | T1-d, T1-g, T2 |
| NEW-02, NEW-03, NEW-05…08, PEND-09, PEND-10, PEND-15, PEND-16 | P2 | T1, T3, T4 |
| M (IMG-COVER, OP, SC, VOC), N (SVG), O (LAY), P | P1/P2 | T6, T7, T8, T12 |

---

**INSTRUÇÃO FINAL À IA EXECUTORA:** comece pelo inventário do banco de imagens e pelas fichas de personagem; não gere cenas antes de fixar o elenco e o estilo. Aplique as pendências de conteúdo, construa os diagramas em código, gere ou selecione as imagens com o checklist M.6, monte as páginas com os componentes da PARTE O e **olhe o PDF renderizado** até as metas de M.1 e os testes da PARTE T serem atingidos. Registre tudo com IDs. Não declare revisões, licenças, verificações ou faixas de áudio que não existam.
