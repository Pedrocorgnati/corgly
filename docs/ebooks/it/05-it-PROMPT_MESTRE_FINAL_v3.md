# PROMPT MESTRE — RODADA FINAL (v3 → versão de venda)
## Ebook «Portoghese brasiliano per italofoni» (Pedro Corgnati) — PDF auditado de 139 páginas

> **Como usar.** Documento autossuficiente para a IA executora (Codex CLI). Entregue-o junto com o PDF de 139 páginas e o repositório do livro (fontes, CSS, `assets/`). Instruções em português do Brasil; textos do livro em italiano e português; **prompts de imagem em inglês**, prontos para o `$imagegen` do Codex CLI (PARTE M).
>
> **IDs:** `F-xx` = correção de texto · `T-xx` = transcrição · `IMG-xx` = imagem · `SVG-xx` = diagrama em código · `LAY-xx` = diagramação · `TEC-xx` = técnica. Registre cada ID no `CHANGELOG.md` (antes, depois, motivo).
>
> **Prioridades:** P0 = bloqueia a venda · P1 = obrigatória · P2 = recomendada · P3 = refinamento.

---

# PARTE A — CONTEXTO E ESTADO ATUAL

**A obra.** Curso contrastivo, escrito em italiano, de português brasiliano (PB) para italófonos: erro típico → poucos pontos → recuperação ativa → chave. A pronúncia é ensinada com uma transcrição em letras italianas (cap. 3) e há áudio complementar em corgly.app. PDF de 140 × 210 mm gerado com WeasyPrint; EB Garamond + Source Sans 3.

**Mapa (v3, 139 p.):** Capa 1 · Crediti 2 · Indice 3 · Orientamento 5–8 · Cap. 1: 9–12 · Cap. 2: 13–18 · Cap. 3: 19–27 · Fondamenti 28–33 · Cap. 4: 34–38 · Cap. 5: 39–43 · Cap. 6: 44–48 · Cap. 7: 49–63 · Cap. 8: 64–68 · Cap. 9: 69–74 · Cap. 10: 75–82 · Cap. 11: 83–88 · Cap. 12: 89–94 · Cap. 13: 95–100 · Cap. 14: 101–107 · Cap. 15: 108–115 · Cap. 16: 116–125 · Allegati A–H: 126–139.

**O que a v3 já resolveu (não mexa, só preserve):**
- Quase todas as pendências de conteúdo das rodadas anteriores: traduções dos cap. 7, 9, 10, 11 e 13; *fiz/vi* e passados irregulares no cap. 10; exercícios *pedir/perguntar* do cap. 8; terminologia («Ripasso», «Traccia», «è sbagliata»); fim das frases de bastidor; [F46] no cap. 11; transcrições *ci lìgu*, *co'prèi*, *u'*.
- Técnica: `/Lang it`, PDF com tags, metadados, links da Treccani e de F61 (agora riviste.unimi.it) corrigidos, `corgly.app` clicável.
- Áudio: cerca de 37 faixas marcadas ao lado dos blocos e listadas no Allegato H.
- Visual: 63 imagens novas (17 aberturas, 12 cenas, cerca de 34 objetos), cartões «Diresti / In portoghese» em todos os capítulos, legenda visual da transcrição, coluna «Si legge» no Allegato B. Páginas com imagem raster passaram de 19 para 40.

**O que esta rodada precisa fazer:**
1. Corrigir os erros de texto e de transcrição que restam (PARTE C–H). O mais grave: **10 transcrições erradas no Allegato B**.
2. Corrigir a **colocação das 19 aberturas**, que hoje caem na última página do capítulo anterior (LAY-01).
3. Fazer o **QA das imagens**: substituir duplicatas, imagens fora do modelo, estilos misturados e erros de sentido; regenerar com o `$imagegen` as que faltam ou falharam (PARTE M).
4. Trocar os 6 «diagramas-cartão» mais fracos por diagramas reais em SVG (PARTE N).
5. Reduzir páginas desperdiçadas e preparar a versão de venda (PARTE O–V).

---

# PARTE B — DIAGNÓSTICO GERAL

## B.1 Síntese
O conteúdo está quase pronto; os erros que restam são pontuais, mas visíveis (transcrições no anexo de consulta, um rótulo italiano errado, legendas que descrevem coisas inexistentes). O visual mudou de patamar, mas tem quatro defeitos sistemáticos:
- **Aberturas no lugar errado:** as 19 caem na última página do capítulo anterior, sob o cabeçalho do capítulo errado.
- **Estilos misturados no vocabulário:** objetos em massinha, personagens de desenho 3D infantil e objetos com fundo creme quadrado.
- **Repetição:** três pares de cenas quase idênticas, e várias cenas verticais reaproveitam o fundo da capa (cortinas, toldo, prédios).
- **Personagens fora do modelo:** Bruno muda de rosto, e Luca e Ana estão diferentes na p.112.

## B.2 Preservar
- Todo o texto que não estiver listado aqui.
- A convenção de transcrição: apóstrofo sozinho = nasal; *z* = *s* sonora; *sh*; *ch* = /k/; acento grave só na sílaba tônica.
- Os cartões «Diresti / In portoghese», as tabelas, os boxes e as cores.
- As imagens aprovadas em M.3, a capa atual (até a nova estar aprovada) e as 17 ilustrações «soft 3D» originais.

## B.3 Limitações desta auditoria
- Sem acesso ao corgly.app (não foi possível confirmar se as ~37 faixas existem) nem ao banco `../corgly-desktop/public/`.
- A sintaxe do `$imagegen` vem de documentação de terceiros (M.1): confirme na sua instalação.
- Inspeção: as 139 páginas em pranchas de 50 dpi; 15 páginas a 90 dpi; as 80 imagens extraídas, vistas uma a uma.
- Não houve revisão humana nativa (o livro continua declarando isso, corretamente).

---

# PARTE C — BLOQUEADORES DE VENDA (P0)

**P0-01 — Revisão humana.** Os Crediti dizem, com razão: «Non è ancora stato rivisto da un madrelingua brasiliano, né da un revisore editoriale italiano.» Antes de vender, atualize `REVISIONE_MADRELINGUA_PB.md` e `REVISIONE_EDITORIALE_IT.md` com todas as frases da v3. Só mude a frase dos Crediti quando o autor informar quem revisou e quando.

**P0-02 — Áudio prometido precisa existir.** O livro promete faixas ▶ 03-01 … D-01 em `https://corgly.app`, mas não diz **onde** no site nem **como acessar**. Se as faixas não estiverem no ar no lançamento, a promessa é falsa. Antes da venda, o autor confirma:
- o caminho exato da página;
- o modo de acesso (aberto, login, código);
- a disponibilidade de todas as faixas listadas no Allegato H.

  Depois disso, atualize Crediti, cap. 1, cap. 3 e Allegato H com uma linha de acesso, sem colchetes nem marcadores no PDF de venda (exemplo: «Le tracce sono su corgly.app/portoghese-brasiliano: accedi con il codice che trovi nella mail d'acquisto.»). Mostre `corgly.app` como texto do link, sem `https://` no corpo do texto (F-12).

---

# PARTE D — ITALIANO: CORREÇÕES PRONTAS

| ID | Prior. | Página | Original | Substituição |
|---|---|---|---|---|
| F-01 | P1 | 96 (cartão do cap. 13) | «**Colega** / você» | «**Collega** / *você*» («Colega» é português) |
| F-02 | P1 | 117 (legenda do calendário do cap. 16) | «Il punto verde è il ripasso di quella settimana. Non è tutto il libro, ogni settimana.» (**não há ponto verde** no diagrama) | Refazer o diagrama (SVG-07). Legenda nova: «Pieno: capitolo nuovo. Contorno: ripasso. Stella: verifica o prova.» |
| F-03 | P2 | 35 (cartão do cap. 4) | «Cambia solo il naso. Mão è la mano. Mau è cattivo.» | «Cambia soprattutto il naso, e la *a* nasale è un po' più chiusa. *Mão* è la mano, *mau* è cattivo.» (o texto do capítulo já diz «soprattutto») |
| F-04 | P2 | 10 (cartões do cap. 1) | «0,80 / Parole simili. Non è la facilità. / Brasiliano / È la variante di questo libro.» | Remover os cartões (o diagrama não acrescenta nada) **ou** reescrever: «0,80 — misura le parole simili, non quanto è facile imparare» / «Brasiliano — la variante di questo libro» |
| F-05 | P2 | 90 (cartões do cap. 12) | «Ne prendo tre / **Il ne non ha pronome.**» | «Ne prendo tre / *Ne*: in portoghese non c'è un pronome.» |
| F-06 | P2 | 76 (cartões do cap. 10) | Legenda «… Non è una misura in secondi.» | Substituído por SVG-04; legenda: «Punto: fatto chiuso. Barra: sfondo, abitudine o azione in corso.» |
| F-07 | P2 | 76 («Passati da riconoscere») | «Non sono da coniugare tutti oggi. Servono per leggere e per raccontare ieri.» | «Non devi impararli tutti oggi: ti servono per leggere e per raccontare che cosa hai fatto ieri.» |
| F-08 | P3 | 59 (cartão *figa*) | «amuleto portafortuna, non volgare» | «amuleto portafortuna: in Brasile non è volgare» |
| F-09 | P3 | 109 (cartões do cap. 15) | Rótulo «Controllo» (para *Vou ver se consigo e te aviso*) | «Verifico e ti dico» |
| F-10 | P3 | 132 (Allegato C) | «Il presente di *ser, estar, ter, ir, fazer, querer, poder, precisar* e *saber* sta nei Fondamenti.» | «… *ser, estar, ter, ir, fazer, querer, poder, precisar, saber, pedir, vir, trazer, ver* e *dizer* sta nei Fondamenti.» |
| F-11 | P2 | 59–60 | A frase de abertura «Alcune precisazioni che le tabelle, da sole, non danno.» fica sozinha no fim da p.59, e os parágrafos seguem na p.60 | Prender a frase ao parágrafo seguinte (`break-after: avoid`) ou transformá-la em subtítulo «Precisazioni» |
| F-12 | P3 | 2, 5, 11, 25, 118, 121, 138 | URL completa no corpo do texto: «su https://corgly.app» | Texto visível «corgly.app» (link mantido). Não usar `https://` no corpo |
| F-13 | P3 | 2 | «© Pedro Corgnati. Tutti i diritti riservati.» | «© 2026 Pedro Corgnati. Tutti i diritti riservati.» (**ano confirmado pelo autor**; sem confirmação, manter como está) |

**Estilo (P3, opcional):** o texto ainda usa muitas negações curtas em série («Non è…», «Non è…»). Não reescreva capítulos; se houver tempo, reduza só nas aberturas de capítulo, sem mudar o conteúdo.

---

# PARTE E — PORTUGUÊS BRASILEIRO
Nenhum erro novo de PB foi encontrado no texto corrido da v3. Mantenha tudo para a revisão nativa (P0-01), incluindo as frases novas desta rodada (Fondamenti: *Você vem aqui?*, *Traz o livro.*, *Vejo a Ana.*, *Me diz.*; cap. 10: *Ontem eu fiz um bolo. Fui ao mercado. Comprei pão.*; cap. 8: os itens com *Vou ___*).

# PARTE F — TRADUÇÕES
Todas as traduções apontadas antes foram corrigidas e conferidas na v3. Não há novas. **Não altere** as traduções atuais.

---

# PARTE G — TRANSCRIÇÕES: ALLEGATO B (P1)

A nova coluna «Si legge» do Allegato B (p.127–131) tem 10 erros, que contradizem a legenda do cap. 3. Corrija exatamente assim:

| ID | Nº | Palavra | Atual | Correto | Regra violada |
|---|---|---|---|---|---|
| T-01 | 5 | *manteiga* | mà'tèiga | **ma'tèiga** | Um só acento grave por palavra (a tônica é *tei*) |
| T-02 | 9 | *querido* | querìdu | **cherìdu** | *qu* + *e* = /k/ → *ch* (como *quem* → chèi'); em italiano *que* se lê /kwe/ |
| T-03 | 10 | *jantar* | jà'tà | **ja'tà** | Um só acento grave (tônica *tar*) |
| T-04 | 13 | *especialista* | especialìsta | **espesialìsta** | *c* + *i* = *s* sorda; em italiano *cia* se lê /tʃa/ |
| T-05 | 16 | *marmita* | màrmita | **marmìta** | A tônica é *mi* (mar-MI-ta) |
| T-06 | 17 | *olhar* | olgà | **oglià** | *lh* = *gli*; *-r* do infinitivo cai |
| T-07 | 24 | *macarrão* | macaràu' | **macahàu'** | *rr* = *r* forte = *h* |
| T-08 | 25 | *pêssego* | pèssegu | **pêsegu** | Sem consoante dupla (*ss* = *s* sorda e breve); *ê* fechado |
| T-09 | 37 | *delicioso* | delisciòzu | **delisiòzu** | *ci* + vogal = *s*; *sci* em italiano = /ʃ/ |
| T-10 | 40 | *puxar* | puscà | **puscià** | *x* = som de *scena*; *sca* em italiano se lê /ska/ («la trappola di *scàvi*», cap. 3) |

**Validação T1:** depois de corrigir, rode o lint de transcrição sobre **toda** a coluna «Si legge» e todos os spans de transcrição. Zero ocorrências de: dois acentos graves numa palavra; `que`/`qui` sem *ch* quando a *u* não se pronuncia; `ss`; `sci`/`sce` representando /s/; `sca`/`sco`/`scu` representando /ʃ/; `rr`; vogal + `n'`.

---

# PARTE H — FALSOS AMIGOS
- **H-01 (P2)** — Ainda há 127 adagas «†», inclusive em equivalentes básicos (*manteiga*, *carro*, *jantar*) e no sentido **italiano** de *figa*. Confira cada equivalente num dicionário de PB (Aulete, já citado em F23–F27), registre o dicionário em `research.md` e retire a adaga das palavras confirmadas. Mantenha † só onde a escolha é de fato editorial.
- **H-02** — Os cartões de vocabulário dependem das correções de imagem da PARTE M (M.4).

# PARTE I–L — PEDAGOGIA, EXERCÍCIOS, GABARITOS, PLANO
Coerentes na v3. Depois de qualquer mudança de página, confira de novo as remissões («capitolo N», «Allegato X», «settimana N») e o alinhamento exercício ↔ chave (T3). O calendário do cap. 16 é refeito em SVG-07.

---

# PARTE M — IMAGENS: QA, CORREÇÕES E GERAÇÃO COM O CODEX CLI (`$imagegen`)

## M.1 Como gerar no Codex CLI (confirme na sua versão)
Segundo a documentação de terceiros consultada ([Daniel Vaughan, «Codex CLI Visual Workflows», jun. 2026](https://codex.danielvaughan.com/2026/06/04/codex-cli-visual-workflows-image-input-gpt-image-2-generation-asset-pipelines-v0137/)):
- O pedido começa com `$imagegen`; modo não interativo: `codex exec '$imagegen …'`. Modelo padrão: gpt-image-2.
- Arquivos gerados vão para `$CODEX_HOME/generated_images/` (padrão `~/.codex/generated_images/`); **mova-os** para `assets/…` com o nome do ID.
- Não há flag de tamanho: **escreva o tamanho no prompt**. Restrições: lados múltiplos de 16, lado maior ≤ 3840 px, proporção ≤ 3:1. Tamanhos usados aqui: **2048×1024** (aberturas 2:1), **1536×1024** (cenas 3:2), **1024×1024** (objetos), **1600×2560** (capa).
- **Fundo transparente:** o skill gera sobre um fundo verde chapado; depois rode o script incluído:
  ```bash
  python "${CODEX_HOME:-$HOME/.codex}/skills/.system/imagegen/scripts/remove_chroma_key.py" \
    --input IN.png --out OUT.png --auto-key border --soft-matte \
    --transparent-threshold 12 --opaque-threshold 220 --despill
  ```
- **Imagens de referência** (até 16 por chamada): a sintaxe não está documentada na fonte. Verifique em `codex --help` se a sua versão aceita anexar imagens (ex.: `-i/--image`). Se aceitar, anexe as fichas do elenco (M.2); se não, repita a descrição fixa do personagem.
- Limites: conta no plano do ChatGPT (sem plano Free); faça pausas entre chamadas em lote; `/status` mostra o saldo.

**Antes de gerar:** confirme o caminho real do script, a forma de anexar referências e onde os arquivos são salvos (`ls ~/.codex/skills/.system/imagegen/`, `codex --help`). Ajuste o script M.6 se algo for diferente.

## M.2 Estilo e elenco (cole literalmente em cada prompt)
```bash
STYLE_SCENE="Warm editorial gouache illustration for an adult language-learning book, matching the style of the reference cover: soft painterly brush texture, gentle natural light, calm friendly mood, clean composition with negative space. Palette: deep forest green #1F3A33, teal green #126B55, petrol blue #285E78, terracotta #B07050, warm cream #F4EFE6, soft gold #E5B45C, natural skin tones. Contemporary Brazil, realistic everyday details, no clichés. Do NOT reuse the cover background (no window curtains, no striped awning seen through a window). No text, no letters, no numbers, no readable signage, no logos, no watermark. Correct hands with five fingers."
STYLE_OBJECT="Soft 3D clay-style render of a single everyday object, centered, three-quarter view, matte materials, rounded friendly forms, soft studio light from the upper left, gentle contact shadow, square composition with a 12% margin, on a flat solid chroma-key green background (to be removed). No people, no hands, no characters, no text, no logos. Same style as the reference vocabulary images (butter dish, donkey, soup bowl)."
ANA="Ana: Brazilian woman, early 30s, warm light-brown skin, dark brown wavy hair in a low bun, small gold hoop earrings, cream short-sleeved blouse, olive trousers."
LUCA="Luca: Italian man, late 30s, light olive skin, short dark brown hair, clean-shaven, light blue polo shirt, grey trousers."
BRUNO="Bruno: Brazilian man, mid 30s, dark brown skin, short black curly hair, short neat beard, white shirt with rolled sleeves."
LUCIA="Dona Lúcia: Brazilian grandmother, mid 70s, tan skin, short silver hair, floral blouse, warm smile."
RAFAEL="Rafael: young Brazilian waiter, early 20s, medium brown skin, short curly black hair, dark green apron over a white shirt."
ANTONIO="Sr. Antônio: Brazilian man, mid 60s, fair skin, grey hair and grey mustache, red checked short-sleeved shirt."
```
**Fichas de referência:** recorte do PDF/`assets` as versões aprovadas e salve em `assets/cast/`:
- `ref-ana.png` ← p.23
- `ref-luca.png` ← p.4
- `ref-bruno.png` ← p.27 (Bruno de pele escura, cabelo crespo)
- `ref-lucia.png` ← p.48
- `ref-rafael.png` ← p.111
- `ref-antonio.png` ← p.98

Use-as como referência em toda cena com esses personagens.

## M.3 QA das imagens existentes — decisão por imagem

**Aberturas** (hoje todas na página anterior ao capítulo; ver LAY-01):
| Pág. | ID | Estado | Ação |
|---|---|---|---|
| 4 | OP-00 Orientamento | Bom, 1280×720 | **Manter**; recortar para 2:1 e mover para o topo da p.5 |
| 8 | OP-01 Cap. 1 (videochamada) | Bom | Manter, recortar e mover |
| 12 | OP-02 Cap. 2 (padaria/asno) | Bom (humor funciona) | Manter, recortar e mover |
| 18 | OP-03 Cap. 3 (leitura em voz alta) | Bom | Manter, recortar e mover |
| 27 | OP-F Fondamenti | Bom | Manter, recortar e mover |
| 33 | OP-04 Cap. 4 (espelho, novelo) | Bom | Manter, recortar e mover |
| 38 | OP-05 Cap. 5 (padaria cheia) | Vertical 832×1248, ocupa 156 mm | **Regenerar 2:1** (IMG-01) |
| 43 | OP-06 Cap. 6 (Rio/SP) | Vertical; não mostra São Paulo | **Regenerar 2:1** (IMG-02) |
| 48 | OP-07 Cap. 7 (jantar) | Bom | Manter, recortar e mover |
| 63 | OP-08 Cap. 8 (díptico) | Bruno fora do modelo (pele clara, sem cachos) | **Regenerar** (IMG-03) |
| 68 | OP-09 Cap. 9 (professora + cansada) | Vertical | **Regenerar 2:1** (IMG-04) |
| 74 | OP-10 Cap. 10 (foto antiga + dança) | Vertical | **Regenerar 2:1** (IMG-05) |
| 82 | OP-11 Cap. 11 (chuva) | Vertical, sozinha numa página | **Regenerar 2:1** (IMG-06) |
| 88 | OP-12 Cap. 12 (feira) | Vertical; quase igual à p.92 | **Regenerar 2:1** (IMG-07) |
| 94 | OP-13 Cap. 13 (almoço) | Vertical; fundo da capa reaproveitado | **Regenerar 2:1** (IMG-08) |
| 100 | OP-14 Cap. 14 (amigos no café) | Vertical; quase igual à p.105 e à capa | **Regenerar 2:1** (IMG-09) |
| 107 | OP-15 Cap. 15 (garçom) | Vertical; quase igual à p.111 | **Regenerar 2:1** (IMG-10) |
| 115 | OP-16 Cap. 16 (escrivaninha) | Vertical, sozinha numa página | **Regenerar 2:1** (IMG-11) |
| 125 | OP-ALL Allegati | Vertical | **Regenerar 2:1** (IMG-12) |

**Cenas internas:**
| Pág. | ID | Estado | Ação |
|---|---|---|---|
| 23 | SC-03a Ana se apresenta | Bom, mas vertical, 156 mm de altura | **Regenerar 3:2** (IMG-13) ou recortar 3:2 se a figura couber |
| 24 | SC-03b Ana e a mãe | Bom, mas vertical | **Regenerar 3:2** (IMG-14) |
| 52 | SC-07a presunto + copo | **Sentido errado**: presunto fora do prato, copo limpo (o texto diz «*O presunto está no prato. O copo está sujo.*») | **Regenerar** (IMG-15) |
| 55 | SC-07b gaveta | As «calças» parecem um binóculo | **Regenerar** (IMG-16) |
| 61 | SC-07c Ana oferece café | Bom, vertical | Recortar 3:2 |
| 72 | SC-09 sala depois da festa | Bom. Confira a janela: se aparecer uma estátua sobre o morro (Cristo Redentor), regenere sem ela | Manter |
| 79 | SC-10 Ana dança, Luca estuda | Baixa resolução (832×555) | **Regenerar 3:2** (IMG-17) |
| 92 | SC-12 feira | Quase igual à abertura | **Regenerar com outra cena** (IMG-18) |
| 98 | SC-13 na rua | Fundo da capa reaproveitado (cortina) | **Regenerar 3:2** (IMG-19) |
| 105 | SC-14 diálogo do café | Quase igual à abertura | **Regenerar com outra cena** (IMG-20) |
| 111 | SC-15a garçom | Quase igual à abertura | **Regenerar com outra cena** (IMG-21) |
| 112 | SC-15b escritório | Luca e Ana fora do modelo | **Regenerar** (IMG-22) |

**Vocabulário** (cap. 2, 4, 7). Há três estilos misturados: objetos em massinha (aprovados), personagens de desenho 3D infantil e objetos com fundo creme quadrado.
| Pág. | Palavra | Problema | Ação |
|---|---|---|---|
| 15 | *guardar* | Menina fazendo mala (personagem infantil) | Objeto: caixa com tampa e roupas dobradas (IMG-23) |
| 15 | *olhar* | Menina **lendo** (= *ler*, não «guardare») | Objeto: binóculo (IMG-24) |
| 36 | *lã* | Fundo creme quadrado | Fundo transparente (IMG-25) |
| 51 | *gramado* | Fundo rosado diferente | Fundo transparente (IMG-26) |
| 51 | *pesca* | Pescador infantil | Objeto: vara com molinete (IMG-27) |
| 51 | *pêssego* | Menina colhendo | Objeto: pêssego (IMG-28) |
| 54 | *lenço* | Mulher espirrando (lenço de papel) | Objeto: lenço de pano dobrado (IMG-29) |
| 54 | *lençol* | Parece cobertor dobrado | Objeto: cama com lençol branco (IMG-30) |
| 55 | *estância* | Fundo creme quadrado | Fundo transparente (IMG-31) |
| 57 | *palestra* | Homem infantil com microfone | Objeto: púlpito com microfone (IMG-32) |
| 59 | *subir* | Idoso na escada | Objeto: escada subindo (IMG-33) |
| 59 | *sair* | Menino saindo, relógio | Objeto: porta aberta para a luz do dia (IMG-34) |
| 59 | *roxo* | Fundo creme quadrado | Fundo transparente (IMG-35) |
| 59 | *sede* | Mulher bebendo | Objeto: copo de água com gotas (IMG-36) |
| 59 | *macio* | Mão no travesseiro | Objeto: travesseiro fofo, sem mão (IMG-37) |
| 59 | *figa* | Fundo creme; **falta o polegar entre o indicador e o médio**, que define a figa | Regenerar (IMG-38) |
| 15 | *máquina*, *ponte* | Mais realistas que o resto | P3: regenerar no estilo massinha (IMG-39, IMG-40) |
| 1 | Capa | 832×1248 (151 ppi); fundo reaproveitado em várias cenas internas | **Nova capa** 1600×2560 (IMG-00) |

## M.4 Regras de aprovação de cada imagem (`IMAGENS_QA.md`)
1. **Sentido:** mostra o significado **português** da palavra ou a cena exata do texto.
2. **Sem texto:** nenhum pseudotexto ou letra; telas e papéis em branco ou com formas abstratas.
3. **Elenco:** personagem igual à ficha (rosto, cabelo, tom de pele, roupa).
4. **Estilo:** cenas em guache; objetos em massinha com fundo transparente.
5. **Variedade:** nenhuma cena repete a composição de outra nem o fundo da capa.
6. **Anatomia:** mãos, olhos e membros corretos.
7. **Cultura:** plausibilidade brasileira, sem estereótipos; **sem o Cristo Redentor** (a Arquidiocese do Rio reivindica o uso comercial da imagem).
8. **Formato:** proporção e tamanho do ID; JPEG q85 para cenas, PNG transparente para objetos.
9. **Alt:** texto alternativo em italiano.

Regenere até passar. Registre o prompt final e o arquivo em `assets/manifest.json`.

## M.5 Prompts de imagem (IDs da PARTE M.3)

**Capa**
- **IMG-00 (P1) — Capa, 1600×2560:** `${STYLE_SCENE} ${ANA} ${LUCA} Ana and Luca talking at a small round café table on a São Paulo sidewalk terrace, two small cups of coffee and an open notebook on the table; behind them a flowering yellow ipê tree, low apartment buildings with balconies and a black-and-white wave-pattern Portuguese stone pavement; golden late-afternoon light. Portrait 1600x2560. Keep the top 30% calm, a plain dark forest-green sky area for the title, and the bottom 10% calm for the author name.` Título, subtítulo e autor em texto vivo, sobre a imagem.

**Aberturas (2048×1024; faixa de 140 × 70 mm no topo da 1.ª página do capítulo)**
- **IMG-01 · Cap. 5:** `${STYLE_SCENE} ${LUCA} Wide 2:1 at 2048x1024. A busy Brazilian padaria (bakery-café) counter at morning rush, people chatting quickly, rhythmic rows of cups, stools and pastries; Luca with a small coffee, listening attentively, a little overwhelmed.`
- **IMG-02 · Cap. 6:** `${STYLE_SCENE} Wide 2:1 at 2048x1024. Split composition with a soft vertical divide: left, Rio de Janeiro seaside promenade with black-and-white wave-pattern stone pavement, palm trees and green hills with no statue; right, a São Paulo street with tall apartment buildings and pink ipê trees. A small vintage car drives across the divide.`
- **IMG-03 · Cap. 8:** `${STYLE_SCENE} ${ANA} ${BRUNO} Wide 2:1 at 2048x1024. Diptych with two rounded panels: left, Ana at home on a sofa holding a phone; right, Bruno at an office desk holding a hardcover book. A dotted path connects the panels.` (referência: `ref-bruno.png`)
- **IMG-04 · Cap. 9:** `${STYLE_SCENE} ${ANA} Wide 2:1 at 2048x1024. Left two-thirds: Ana teaching in a classroom in front of a blank blackboard, confident. Right third, separated by a soft vertical edge: the same Ana tired on a sofa at night under a warm lamp.`
- **IMG-05 · Cap. 10:** `${STYLE_SCENE} ${ANA} ${LUCA} Wide 2:1 at 2048x1024. Left: an old printed photograph lying on a table showing a little girl in a small inland Brazilian town square with a white colonial church. Right: present day, Ana dancing joyfully in a living room while Luca studies at the table.`
- **IMG-06 · Cap. 11:** `${STYLE_SCENE} ${LUCA} Wide 2:1 at 2048x1024. Luca standing at a large window holding his phone, looking at heavy rain over São Paulo rooftops; a closed umbrella leans by the door; thoughtful mood.`
- **IMG-07 · Cap. 12:** `${STYLE_SCENE} ${LUCA} Wide 2:1 at 2048x1024. A wide view of a Brazilian street market (feira livre) under colourful awnings: stalls of mangoes, papayas, bananas and apples; Luca in the middle distance paying a vendor for three apples, a paper bag with bread under his arm.`
- **IMG-08 · Cap. 13:** `${STYLE_SCENE} ${ANA} ${LUCA} ${LUCIA} ${ANTONIO} Wide 2:1 at 2048x1024. Sunday lunch on a family veranda with plants: Ana hugs Dona Lúcia; Luca shakes hands respectfully with Sr. Antônio; a set table in the background.`
- **IMG-09 · Cap. 14:** `${STYLE_SCENE} ${ANA} ${BRUNO} ${LUCA} Wide 2:1 at 2048x1024. Three friends laughing at an outdoor table of a corner boteco (small bar) on a São Paulo street at late afternoon, casual gestures, glasses of guaraná and coffee.`
- **IMG-10 · Cap. 15:** `${STYLE_SCENE} ${RAFAEL} ${LUCA} Wide 2:1 at 2048x1024. Inside a Brazilian bar counter seen from the side: Luca seated on a stool raises one hand politely; Rafael, behind the counter, prepares a small cafezinho at an espresso machine.`
- **IMG-11 · Cap. 16:** `${STYLE_SCENE} Wide 2:1 at 2048x1024. Top-down view of a tidy wooden desk: a small box of blank flashcards, a kitchen timer, an open notebook with blank pages, a phone with wired earbuds, a pencil, a cup of coffee.`
- **IMG-12 · Allegati:** `${STYLE_SCENE} Wide 2:1 at 2048x1024. Flat lay on a cream desk: two closed books, a small stack of blank flashcards, reading glasses, a pencil and a coffee cup, generous empty space on the right.`

**Cenas internas (1536×1024; largura de 104 mm)**
- **IMG-13 · SC-03a (p.23):** `${STYLE_SCENE} ${ANA} 3:2 at 1536x1024. Ana waving in front of her São Paulo apartment building in the morning, a work bag on her shoulder; her office building is visible two blocks away.`
- **IMG-14 · SC-03b (p.24):** `${STYLE_SCENE} ${ANA} 3:2 at 1536x1024. Ana and her mother (late 50s, similar features, grey-streaked hair, cardigan) at a kitchen table; the mother, a teacher, corrects school notebooks with blank pages; a family photo on the wall.`
- **IMG-15 · SC-07a (p.52):** `${STYLE_OBJECT} 3:2 at 1536x1024. Two objects side by side: slices of cooked ham neatly placed ON a white plate, and next to it a ribbed Brazilian "copo americano" drinking glass with clearly visible fingerprints and a dried coffee stain (dirty).`
- **IMG-16 · SC-07b (p.55):** `${STYLE_OBJECT} 3:2 at 1536x1024. An open wooden drawer seen from above at three-quarter angle with a pair of neatly folded beige trousers inside, the waistband and two legs clearly recognisable.`
- **IMG-17 · SC-10 (p.79):** `${STYLE_SCENE} ${ANA} ${LUCA} 3:2 at 1536x1024. Living room: Ana dancing to music on the left, Luca studying the open book at a table on the right, warm afternoon light.`
- **IMG-18 · SC-12 (p.92), cena diferente da abertura:** `${STYLE_SCENE} ${ANA} ${LUCA} 3:2 at 1536x1024. Luca and Ana walking away from the market chatting; Luca carries a paper bag with a baguette and a wedge of cheese; fruit stalls blurred in the background.`
- **IMG-19 · SC-13 (p.98):** `${STYLE_SCENE} ${LUCA} ${ANTONIO} 3:2 at 1536x1024. On a sunny São Paulo sidewalk Luca politely asks Sr. Antônio for directions; Sr. Antônio points to the corner where a pharmacy is marked only by a green cross sign with no text. No window frame, no curtains.`
- **IMG-20 · SC-14 (p.105), cena diferente da abertura:** `${STYLE_SCENE} ${ANA} ${BRUNO} ${LUCA} 3:2 at 1536x1024. Ana and Bruno meet on the street and look toward a small corner café where Luca waits at an outdoor table and waves.`
- **IMG-21 · SC-15a (p.111), cena diferente da abertura:** `${STYLE_SCENE} ${RAFAEL} ${LUCA} 3:2 at 1536x1024. At a bar table Luca raises his hand toward Rafael, who approaches carrying a bottle of mineral water and a glass on a tray.`
- **IMG-22 · SC-15b (p.112):** `${STYLE_SCENE} ${LUCA} ${ANA} 3:2 at 1536x1024. Open-plan office: Luca stands by Ana's desk and asks for help, pointing at a stack of report pages with only abstract bars and lines, no readable text; a desk calendar with blank squares.` (referências: `ref-luca.png`, `ref-ana.png`)

**Objetos (1024×1024; gerar com fundo verde e remover com o script de M.1)**
| ID | Prompt (após `${STYLE_OBJECT}`) |
|---|---|
| IMG-23 *guardar* | `a lidded storage box with neatly folded clothes inside, lid half open` |
| IMG-24 *olhar* | `a pair of binoculars` |
| IMG-25 *lã* | `a ball of cream wool yarn with a loose strand` (mesmo objeto atual, só o fundo muda) |
| IMG-26 *gramado* | `a small round patch of lawn with visible grass blades and one white daisy` |
| IMG-27 *pesca* | `a fishing rod with a reel and a coiled line` |
| IMG-28 *pêssego* | `a single ripe peach with a small leaf` |
| IMG-29 *lenço* | `a neatly folded white cotton handkerchief with a thin blue border` |
| IMG-30 *lençol* | `a small single bed made with a smooth white bed sheet folded back at the top` |
| IMG-31 *estância* | `a round diorama of a ranch: wooden gate, fence, two cattle, open grassland` |
| IMG-32 *palestra* | `a wooden lectern with a microphone on a small stage` |
| IMG-33 *subir* | `a short wooden staircase going up to the right` |
| IMG-34 *sair* | `an open front door seen from inside with bright daylight outside` |
| IMG-35 *roxo* | `a folded purple wool scarf with fringes` |
| IMG-36 *sede* | `a tall glass of cold water with droplets on the outside` |
| IMG-37 *macio* | `a fluffy white pillow, slightly squashed` |
| IMG-38 *figa* | `a small carved dark-wood Brazilian figa amulet pendant on a brown cord: a closed fist with the THUMB TIP CLEARLY PROTRUDING BETWEEN THE INDEX AND MIDDLE FINGERS, wrist ending in a carved band` |
| IMG-39 *máquina* (P3) | `a vintage sewing machine` |
| IMG-40 *ponte* (P3) | `a small arched stone bridge over a stream, diorama` |

## M.6 Script de lote para o Codex CLI (modelo; adapte depois de M.1)
```bash
#!/usr/bin/env bash
set -euo pipefail
source assets/style/style_vars.sh        # STYLE_SCENE, STYLE_OBJECT, ANA, LUCA, ... (M.2)
GEN="${CODEX_HOME:-$HOME/.codex}/generated_images"
KEY="${CODEX_HOME:-$HOME/.codex}/skills/.system/imagegen/scripts/remove_chroma_key.py"

gen () {  # $1 = ID, $2 = destino, $3 = prompt, $4 = "transparent" (opcional)
  before=$(ls -1t "$GEN" 2>/dev/null | head -1 || true)
  codex exec "\$imagegen $3 Save exactly one image."
  out=$(ls -1t "$GEN" | head -1)
  [ "$out" = "$before" ] && { echo "Falhou: $1"; return 1; }
  if [ "${4:-}" = "transparent" ]; then
    python "$KEY" --input "$GEN/$out" --out "$2" --auto-key border --soft-matte \
      --transparent-threshold 12 --opaque-threshold 220 --despill
  else
    cp "$GEN/$out" "$2"
  fi
  echo "$1 -> $2" >> assets/generation_log.txt
  sleep 15
}

gen IMG-01 assets/openers/OP-05.png "${STYLE_SCENE} ${LUCA} Wide 2:1 at 2048x1024. A busy Brazilian padaria ..."
gen IMG-38 assets/vocab/figa.png "${STYLE_OBJECT} 1024x1024. a small carved dark-wood Brazilian figa amulet ..." transparent
# … uma linha por ID de M.5
```
Gere **uma imagem por chamada**, confira-a (M.4) antes da próxima e registre no `manifest.json`. As cenas com personagens recorrentes devem usar as referências de `assets/cast/`.

---

# PARTE N — DIAGRAMAS: TROCAR CARTÕES FRACOS POR SVG (P2)

Os cartões HTML funcionam como resumo, mas seis deles não mostram o conceito. Gere em código (SVG inline ou arquivo), com texto vivo ≥ 8 pt, a paleta do livro e `<title>`/`aria-label` em italiano. **Não use o gerador de imagens para diagramas.**

| ID | Pág. | Substitui | Especificação |
|---|---|---|---|
| SVG-01 | 35 | Cartões «lá · orale / lã · nasale» | Dois perfis de cabeça simplificados (linhas e formas simples). Esquerda «*lá* — orale»: palato mole levantado, uma seta saindo pela boca. Direita «*lã* — nasale»: palato mole abaixado, duas setas (boca e nariz). Transcrições *là* / *là'* embaixo |
| SVG-02 | 65 | Cartões Ana/Bruno | Mapa: casa de Ana à esquerda, escritório de Bruno à direita, livro no escritório, seta escritório → casa. Balões: Ana «*Traz o livro!*» (seta chegando: «verso chi parla»), Bruno «*Vou levar o livro.*» (seta saindo: «via da chi parla»). Faixa inferior: «*Você vem?*» — «*Vou!*» (it.: «Vengo!») |
| SVG-03 | 70 | Cartões «Chi è? / Come sta adesso? / Dove, o che cambia?» | Árvore de decisão: «In italiano dici "è" o "sono"» → três ramos: «Che cos'è, com'è fatto?» → **ser** (*Ana é professora*) · «Com'è adesso, dov'è adesso?» → **estar** (*Estou cansado*) · «Luogo fisso / cambiamento / restare» → **ficar** (*Onde fica o banheiro? · Ficou nervoso · Fiquei em casa*) |
| SVG-04 | 76 | Cartões «Ieri, chiuso / Allora / Adesso» | Linha do tempo horizontal com marca «adesso»: **ponto** (*Ontem trabalhei*), **barra longa** no passado (*Quando era criança, morava…*), **barra interrompida por um ponto** (*Estava estudando quando ele chegou*), **traços repetidos** até «adesso» (*Tenho falado*), **barra** que cruza «adesso» (*Estou estudando*) |
| SVG-05 | 96 | Cartões Colega/Nonna/Signore | Eixo horizontal «vicinanza ↔ distanza» com três marcadores e avatares recortados das fichas: *você* (collega), *a senhora* (nonna), *o senhor* (signore anziano, sconosciuto). Nota: «La scena decide, non solo l'età» |
| SVG-06 | 97–98 (nota regional) | — (novo) | Mapa do Brasil (base pública: Natural Earth ou IBGE) com o uso de *tu* segundo [F41]: «più comune» (RS, SC, parte do PR, Nordeste exceto gran parte della Bahia), «molto frequente» (Norte, Rio), «quasi assente» (São Paulo). Legenda: «Indicativo, secondo [F41]» |
| SVG-07 | 117 | Barra 1–12 sem pontos e com legenda falsa | Matriz semanas (1–12) × unidades: cheio = nuovo, contorno = ripasso, estrela = verifica/prova, ▶ = traccia; dados idênticos à tabela do plano (p.119–120) |
| SVG-08 | 117 | — (novo, ao lado da tabela das flashcards) | Linha 0 → 1 → 3 → 8 → 21 dias, com «lunedì → martedì → venerdì → sabato dopo → sabato di tre settimane dopo» |

Mantenha os cartões das p.22 (legenda), 39 (sílabas), 45 (três hábitos), 102 (registros) e 109 (funções, com F-09), que cumprem a função.

---

# PARTE O — DIAGRAMAÇÃO E SISTEMA DE PÁGINA

**LAY-01 (P1) — Aberturas no lugar certo.** Hoje, para os 19 capítulos, a imagem de abertura fica na **página anterior** ao título, sob o cabeçalho do capítulo anterior (ex.: a padaria do cap. 2 está na p.12, «Capitolo 01 · La scelta»), e às vezes sozinha numa página (p.4, 33, 82, 115). Correção:
```css
.chapter { break-before: page; }                      /* a quebra vem ANTES da figura */
.chapter > .opener { margin: -18mm -18mm 6mm; height: 70mm; overflow: hidden; }
.chapter > .opener img { width: 100%; height: 100%; object-fit: cover; }
.chapter > .opener + .kicker { break-before: avoid; }
```
A figura `.opener` deve ser o **primeiro filho** da seção do capítulo, e nenhuma regra `break-before` pode ficar no `h1`. Faixa de 140 × 70 mm (sangria lateral), seguida de rótulo, título, «Obiettivo» e cartão «Diresti / In portoghese». Use as aberturas 2:1 (2048×1024); as atuais 1280×720 recortadas para 1280×640 são aceitáveis (≈ 232 ppi).

**LAY-02 (P1) — Altura das cenas internas.** Imagens verticais de 104 × 156 mm ocupam ¾ da página. Cenas internas em 3:2, com 104 mm de largura (≈ 69 mm de altura). Previsão: −6 a −10 páginas.

**LAY-03 (P2) — Cartões de vocabulário.** Todas as imagens com fundo transparente sobre o bege do cartão; mesma altura de imagem (32 mm); sem quadrados creme visíveis.

**LAY-04 (P2) — Componentes que funcionam:** cartões «Diresti / In portoghese», legenda visual (p.22), tabelas por cor de tipo. Não altere.

**LAY-05 (P2) — Quebras.** Mantenha juntas as tabelas com ≤ 8 linhas e as caixas com ≤ 8 itens; nenhuma frase de abertura sozinha no pé da página (F-11).

**LAY-06 (P3) — Marcadores do PDF:** os títulos continuam colados («Capitolo 01 · La scelta Perché il portoghese…»). Use `bookmark-label: "1. Perché il portoghese brasiliano e non quello europeo"`.

---

# PARTE P — PÁGINA A PÁGINA (v3)
| Pág. | Problema | Ação |
|---|---|---|
| 1 | Capa 832×1248 (151 ppi) | IMG-00 |
| 4, 33, 82, 115 | Páginas só com a imagem de abertura | LAY-01 |
| 8, 12, 18, 27, 38, 43, 48, 63, 68, 74, 88, 94, 100, 107, 125 | Abertura do capítulo seguinte no fim do capítulo | LAY-01 |
| 10 | Cartões 0,80 | F-04 |
| 15, 36, 51, 54, 55, 57, 59 | Estilos e fundos de vocabulário misturados | M.3 (vocabulário) |
| 23–24, 61, 98 | Cenas verticais altas | LAY-02 / IMG-13, -14, -19 |
| 35 | Cartão contradiz o texto | F-03 / SVG-01 |
| 52, 55 | Imagens com sentido errado | IMG-15, IMG-16 |
| 59–60 | Frase de abertura órfã | F-11 |
| 65, 70, 76, 96 | Cartões fracos | SVG-02…05 |
| 88/92, 100/105, 107/111 | Pares quase idênticos | IMG-07/18, IMG-09/20, IMG-10/21 |
| 112 | Personagens fora do modelo | IMG-22 |
| 117 | Diagrama sem pontos, legenda falsa | F-02 / SVG-07 |
| 127–131 | Transcrições do Allegato B | T-01…T-10 |

---

# PARTE Q — FONTES
- **Q-01 (P2)** — Confira no original (registre em `research.md`): F19 (0,80), F41 (distribuição do *tu*, usada também em SVG-06), F59/F60 (percentuais do cap. 15), F61 (se os percentuais do cap. 13 descrevem o PB ou o italiano de aprendizes brasileiros), F63, F65, F67.
- **Q-02 (P3)** — Para as afirmações centrais de fonética e gramática (hoje Wikipedia), acrescente uma fonte de autoridade **depois de verificar os dados bibliográficos**: Barbosa & Albano 2004 (*JIPA*), Cristófaro Silva (*Fonética e fonologia do português*), Castilho (*Nova gramática do português brasileiro*).

# PARTE R — TÉCNICA
- **TEC-01 (P2)** — PDF de 28 MB: depois das novas imagens, mantenha ≤ 35 MB (JPEG q85 para cenas; PNG só para objetos transparentes; lado maior ≤ 2048 px).
- **TEC-02 (P2)** — Com tags: confira se toda imagem tem `alt` em italiano e se os SVG têm `<title>`. Valide com veraPDF/PAC, se disponível; senão, registre que não foi validado.
- **TEC-03 (P3)** — Se houver versão impressa (decisão do autor): imagens a 300 ppi no tamanho final, sangria de 3 mm, capa separada com lombada.
- **TEC-04** — `qpdf --check` e abertura em dois visualizadores após o build.

# PARTE S — ARQUIVOS
- `assets/style/style_vars.sh`, `assets/cast/ref-*.png`, `assets/openers/`, `assets/scenes/`, `assets/vocab/`, `assets/diagrams/*.svg`.
- `assets/manifest.json`: id, arquivo, origem (mantida | regenerada | nova), prompt final, data, página, alt, status QA.
- `assets/generation_log.txt` (M.6).
- Toda imagem do PDF está no manifest, e vice-versa.

---

# PARTE T — VALIDAÇÃO
- **T1 — Lint de transcrição** (G): zero violações em toda a coluna «Si legge» e em todos os spans de transcrição.
- **T2 — Lint de texto:** «Colega» = 0; «Il punto verde» = 0; «Cambia solo il naso» = 0; «Il ne non ha» = 0; «Non sono da coniugare» = 0; «https://» no corpo do texto = 0 (só na Scheda delle fonti).
- **T3 — Exercícios ↔ chaves** e remissões cruzadas, depois da nova paginação.
- **T4 — Aberturas:** script que, para cada capítulo, confirma que a primeira imagem larga está **na mesma página** do título do capítulo, com o cabeçalho certo; nenhuma página só com imagem.
- **T5 — Imagens:** `IMAGENS_QA.md` com o checklist M.4 preenchido para as ~40 imagens novas ou regeneradas; prancha do elenco lado a lado (Ana, Luca, Bruno em todas as cenas em que aparecem).
- **T6 — Duplicatas:** hash perceptual entre todas as cenas; nenhum par com distância < 10 (pHash) sem justificativa.
- **T7 — Inspeção visual obrigatória:** renderize todas as páginas (`pdftoppm -r 60`) em pranchas, mais as páginas com imagem a 110 dpi; olhe-as; corrija; reexporte até passar. Anexe as pranchas finais.
- **T8 — Métricas:** páginas totais ≤ 139 (meta 130–135); PDF ≤ 35 MB; nenhuma página com ocupação < 40%, exceto fim deliberado de seção.
- **T9 — Regressões:** as correções das rodadas anteriores seguem válidas (lint de *vosê*, *fìgliu*, *ghèha*, *gìa*, *nè*, *vièh*, *fácil*, *Prima che usciamo*, *logo*, *delicioso*, metadados, `/Lang it`, tags, links).

# PARTE U — ENTREGÁVEIS
1. PDF final reconstruído e pranchas de contato (T7).
2. Fontes e CSS atualizados; `assets/` completo; `manifest.json`; `generation_log.txt`.
3. `IMAGENS_QA.md`, `CHANGELOG.md`, `PENDENZE.md` (P0-01, P0-02, Q-01, decisões do autor), `RELAZIONE_FINALE.md` com os resultados T1–T9 e o que ficou de fora.
4. `REVISIONE_MADRELINGUA_PB.md` e `REVISIONE_EDITORIALE_IT.md` atualizados.

# PARTE V — CRITÉRIOS DE APROVAÇÃO
**Pronto para a revisão final:** todos os P1 desta rodada resolvidos; T1–T9 aprovados; aberturas no lugar; nenhuma imagem com sentido errado, pseudotexto, personagem fora do modelo ou duplicata; vocabulário num único estilo.

**Pronto para venda:** além disso, P0-01 concluído pelas revisões humanas registradas pelo autor; P0-02 confirmado (faixas no ar, caminho e acesso descritos no livro); Crediti verdadeiros.

---

# PARTE W — MATRIZ POR CAPÍTULO

| Parte | Texto | Imagens / diagramas | Layout |
|---|---|---|---|
| Capa, Crediti | F-12, F-13, P0-02 | IMG-00 | — |
| Orientamento | F-12 | OP-00 mantida | LAY-01 (p.4 → p.5) |
| Cap. 1 | F-04, F-12 | OP-01 mantida | LAY-01 |
| Cap. 2 | — | OP-02 mantida; IMG-23, IMG-24; IMG-39/40 (P3) | LAY-01, LAY-03 |
| Cap. 3 | F-12 | OP-03 mantida; IMG-13, IMG-14 | LAY-01, LAY-02 |
| Fondamenti | — | OP-F mantida | LAY-01 |
| Cap. 4 | F-03 | OP-04 mantida; SVG-01; IMG-25 | LAY-01 |
| Cap. 5 | — | IMG-01 | LAY-01 |
| Cap. 6 | — | IMG-02 | LAY-01 |
| Cap. 7 | F-08, F-11, H-01 | OP-07 mantida; IMG-15, -16, -26…-38; SC-07c recortada | LAY-01, LAY-03, LAY-05 |
| Cap. 8 | — | IMG-03; SVG-02 | LAY-01 |
| Cap. 9 | — | IMG-04; SVG-03 | LAY-01 |
| Cap. 10 | F-06, F-07 | IMG-05; IMG-17; SVG-04 | LAY-01 |
| Cap. 11 | — | IMG-06 | LAY-01 |
| Cap. 12 | F-05 | IMG-07; IMG-18 | LAY-01 |
| Cap. 13 | F-01 | IMG-08; IMG-19; SVG-05; SVG-06 | LAY-01, LAY-02 |
| Cap. 14 | — | IMG-09; IMG-20 | LAY-01 |
| Cap. 15 | F-09 | IMG-10; IMG-21; IMG-22 | LAY-01 |
| Cap. 16 | F-02, F-12 | IMG-11; SVG-07; SVG-08 | LAY-01 |
| Allegati | F-10, T-01…T-10, H-01, P0-02 | IMG-12 | LAY-01, LAY-06 |

---

**INSTRUÇÃO FINAL À IA EXECUTORA:** comece pelas correções de texto e de transcrição (C–H) e pela correção estrutural das aberturas (LAY-01). Em seguida confirme a sintaxe do `$imagegen` (M.1), monte as referências do elenco (M.2) e gere **uma imagem de cada vez**, aprovando cada uma com o checklist M.4 antes da próxima. Construa os diagramas em SVG, reconstrua o PDF e **olhe as páginas renderizadas** até todos os testes da PARTE T passarem. Registre cada mudança com o seu ID. Não declare revisões humanas, faixas de áudio ou verificações de fonte que não tenham acontecido.
