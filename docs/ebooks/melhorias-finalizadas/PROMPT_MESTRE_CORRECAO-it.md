# PROMPT MESTRE DE CORREÇÃO
## Ebook «Portoghese brasiliano per italofoni» (Pedro Corgnati) — versão auditada de 128 páginas

> **Como usar este documento.** Ele é autossuficiente. Entregue-o a uma IA executora junto com os mesmos arquivos listados na seção A.3. Nada do que está aqui pressupõe conversa anterior. As citações em italiano e em português estão nas línguas originais; as instruções estão em português do Brasil.
>
> **Convenção de IDs.** Cada achado tem um ID (ex.: `P0-03`, `IT-07`, `PR-12`). Use os IDs no registro de alterações (CHANGELOG) para manter a cadeia **Achado → Prioridade → Correção → Validação**.
>
> **Prioridades.** P0 = bloqueia a publicação. P1 = correção obrigatória. P2 = melhoria importante. P3 = refinamento opcional.

---

# PARTE A — MISSÃO E CONTEXTO

## A.1 A obra

- **Título:** *Portoghese brasiliano per italofoni*. Subtítulo na capa: «Suoni, falsi amici e grammatica che l'italiano non ti prepara».
- **Autor na capa:** Pedro Corgnati. Texto redigido com assistência de IA (declarado nos «Crediti», p. 2).
- **Idioma de redação:** italiano. **Língua ensinada:** português brasileiro (PB). O português europeu aparece só como comparação.
- **Formato:** PDF de 128 páginas, 140 × 210 mm, gerado com WeasyPrint 69.0. Tipografia: EB Garamond (texto, 10,5 pt) e Source Sans 3 (tabelas e rótulos, 8–9 pt).
- **Estrutura:** Capa (p.1) · Crediti (p.2) · Indice (p.3) · «Prima di cominciare» com diagnóstico (p.4–6) · Capítulos 1–7 (p.7–50) · Módulo «Fondamenti, prima dei verbi» (p.51–55) · Capítulos 8–16 (p.56–114) · Allegati A–G (p.115–121) · «F. Scheda delle fonti» (p.122–128).
- **Público declarado:** italófonos (a) sem estudo prévio de português; (b) com noções básicas que erram por interferência do italiano; (c) que já leem bem e têm dificuldade em ouvir e falar.
- **Proposta:** curso **contrastivo e seletivo**: parte do erro típico do italófono, explica pouco, pratica recuperação ativa (exercícios antes de reler, gabarito depois) e organiza tudo num plano de 12 semanas. Sem áudio: a pronúncia é ensinada com uma **transcrição aproximada em letras italianas** definida no capítulo 3.

## A.2 Objetivo desta correção

Levar o ebook a um padrão compatível com venda, **corrigindo de forma seletiva e fundamentada**: erros de pronúncia e de acentuação, convenção de transcrição contraditória, gabaritos e traduções que alteram o sentido, explicações simplificadas que viram falsas, italiano não natural (inclusive na capa), diagramas enganosos, problemas de paginação, metadados e links quebrados, e fontes mal atribuídas. **Não** se trata de reescrever o livro, aumentar o número de páginas nem transformá-lo num curso genérico.

## A.3 Arquivos de trabalho

Recebidos (a versão do PDF corresponde a estes Markdown; ver S.1):

| Arquivo | Conteúdo |
|---|---|
| `portoghese-brasiliano-per-italofoni.pdf` | PDF final auditado (128 p.) |
| `orientamento.md` | «Prima di cominciare» + diagnóstico |
| `01-perche-il-portoghese-brasiliano.md` … `16-piano-di-studio-di-12-settimane.md` | Capítulos 1–16 (o arquivo `08-una-parola-due-verbi.md` contém o capítulo intitulado «Scegliere il verbo giusto») |
| `research.md` | Lista de fontes F1–F82 e lista «Pendente de revisão nativa» |
| `attachment.txt` | Instruções da auditoria (não faz parte do livro) |

**Ausentes** (existem no PDF, mas não há arquivo-fonte): módulo «Fondamenti» (p.51–55), «Allegati» A–G (p.115–121), «Scheda delle fonti» formatada (p.122–128), «Crediti» (p.2), «Indice» (p.3), capa, CSS/templates, script de build, 17 ilustrações de vocabulário (`../../illustrations/vocab/*.png`), **15 infográficos raster** com legendas (não referenciados em nenhum `.md`) e qualquer «plano de imagens». Ver PARTE S.

## A.3-bis Informação nova do autor: áudio complementar

O autor informou, depois da auditoria, que **o livro terá áudio complementar, disponível na plataforma corgly.app**. O PDF auditado diz o contrário em vários pontos («Non c'è audio», «Il libro non ha registrazioni», «non c'è audio e non c'è un esaminatore»). Todas essas passagens precisam ser revistas segundo a **PARTE G2**. Não estão confirmados e **não devem ser inventados**: o endereço exato da página (além do domínio `corgly.app`), o modo de acesso (aberto, login, código incluído na compra), quais conteúdos serão gravados, quem grava (falantes nativos? de qual região?) e se o áudio estará disponível já no lançamento. Use os campos a preencher definidos em G2.1.

## A.4 Regras de execução (obrigatórias)

1. **Trabalhe nos arquivos-fonte e reconstrua o PDF.** Uma correção só conta quando aparece corretamente no PDF exportado.
2. **Preserve o que funciona** (lista em B.2). Não reescreva parágrafos corretos só por estilo, salvo os casos de IT-15.
3. **Não invente fatos, fontes, URLs, ISBN, dados de editora, nomes de revisores nem resultados de testes.** Quando algo depender de informação ausente, registre em `PENDENZE.md`.
4. **Nunca declare** que houve revisão de falante nativo, teste com leitores ou verificação de fonte que não ocorreu de fato. Frases novas em português e transcrições novas devem ser marcadas «da validare» no pacote de revisão nativa (U.6).
5. **Decisões de preferência menor:** escolha a opção recomendada aqui, registre o motivo e siga em frente. Só pare para perguntar ao autor em: direitos/autoria, decisões comerciais (preço, ISBN, editora, versão impressa), ou se um arquivo indispensável estiver ausente e não puder ser reconstruído do PDF.
6. **Ordem de trabalho:** inventário e backup → reconstrução das fontes ausentes → P0 → P1 → P2 → build → inspeção visual → testes da PARTE T → relatórios. Aplique P3 só se não criar regressões.
7. **Toda substituição textual** deve ser registrada no `CHANGELOG.md` com: ID, arquivo, «antes», «depois», motivo.
8. As substituições de transcrição desta auditoria estão escritas **na convenção atual**; a conversão global da nasalidade (PR-01) é aplicada **depois**, numa passagem única e controlada.

---

# PARTE B — DIAGNÓSTICO GERAL

## B.1 Síntese

O livro tem uma proposta pedagógica clara e diferenciada: foco nas interferências do italiano, progressão «erro típico → poucos pontos → recuperação ativa → gabarito», honestidade sobre limites (sem nível garantido, sem preparação para o Celpe-Bras; o PDF auditado também se apresenta «sem áudio», o que muda com o áudio de corgly.app — PARTE G2) e transparência sobre fontes. O texto dos Markdown coincide com o PDF.

Os problemas que impedem a venda hoje são: (1) a **convenção de transcrição**, ferramenta central do livro, contradiz a própria regra (o apóstrofo «não adiciona n», mas a maioria das transcrições escreve *n'*) e contém **leituras que um italiano pronunciará errado** (*gèha*, *già*, *nè'*, *viê*, *vossê*); (2) **erros factuais de acento tônico** (*fácil* «sulla terzultima»; gráfico que põe a sílaba forte de *Brasil* em *Bra*); (3) **gabaritos e explicações que ensinam usos falsos ou pouco naturais** (*delicioso* para um filme; *logo* «non è subito»; *Onde fica* como única resposta possível); (4) uma **tradução que muda o sujeito** justamente no exemplo do infinitivo pessoal; (5) **erro de italiano no subtítulo da capa**; (6) **metadados errados** (título interno «Livro restaurado», idioma «pt-BR» num livro em italiano); (7) a declaração do próprio livro de que **não houve revisão por falante nativo brasileiro** e de que «nessuna di queste letture è stata validata da una voce umana».

Há também problemas de progressão (o presente só aparece na p.51; formas usadas, como *pedir*, *trazer*, *vir*, *vi*, *fiz* e o imperativo, nunca são ensinadas), diálogos artificiais (cap. 14 e 15), infográficos decorativos ou enganosos, nove páginas quase vazias, tabelas curtas partidas entre páginas e 25 fontes listadas que não são citadas em nenhum lugar.

## B.2 Qualidades que DEVEM ser preservadas

- O eixo contrastivo italiano → PB e a estrutura de cada capítulo (abertura pelo erro típico, quadro de objetivo, «Da ricordare», «Esercizi di recupero», «Chiave», «Note e fonti»).
- A honestidade sobre limites: sem certificação, sem promessa de B1, distinção entre as **quatro capacidades** (entender a legenda, reconhecer o som em outra voz, produzi-lo, fazer-se entender) e a procedura de autoavaliação do cap. 3 (ouvir mais de uma voz, gravar-se, reouvir no dia seguinte, «vince la persona che senti»). Com o áudio de corgly.app, a afirmação «sem áudio» deixa de valer (PARTE G2), mas a honestidade continua: o áudio não mede a pronúncia do leitor nem substitui um retorno externo.
- As notas regionais (tu/você, t/d palatalizados ou não, s em coda Rio/SP, r final, veneto em ES) e a postura «non è un errore di nessuno».
- As tabelas de falsos amigos com a coluna «Per il senso italiano, di'» e a separação total/parcial/gramática/registro.
- Os capítulos 8 (levar/trazer, ir/vir com duas pessoas em dois lugares), 9 (ser/estar/ficar por função, com *Ele está morto*), 12 (ne/ci/partitivo), 13 (você/o senhor/a gente como três fatos distintos), a tabela de três registros do cap. 14 e a distinção do cap. 15 entre **recusar** e **«Vou ver se consigo e te aviso»**.
- O cap. 16: flashcards explicados com honestidade (a série 1/3/8/21 é declarada como proposta, não como resultado de [F63]), explicação correta de *g* («non è una percentuale»), rubrica 0–2 da prova final, plano de manutenção.
- O sistema de transparência das fontes (marcadores [Fnn]) — que deve ser **enxugado**, não eliminado.
- A identidade visual base: paleta (verde-escuro, azul-petróleo, rosa-claro, bege), pares tipográficos EB Garamond + Source Sans 3, caixas de seção com rótulos, ilustrações «soft 3D» de vocabulário (a maioria), índice e marcadores PDF clicáveis.

## B.3 Limitações desta auditoria (declare-as no relatório final)

- **Verificação externa limitada:** as páginas web das fontes não puderam ser abertas durante a auditoria (sem permissão de acesso); apenas buscas sem conteúdo. Afirmações atribuídas a F19, F41, F46, F59, F60, F61, F63, F65 e F67 **não foram conferidas no original**. A PARTE Q lista o que verificar.
- As afirmações de fonética e uso do PB marcadas como erro nesta auditoria baseiam-se em conhecimento linguístico consolidado (acentuação gráfica, palatalização, vozeamento de /S/ em coda, timbre de *vier*, *né* oral, sentidos de *logo*). Mesmo assim, **toda frase nova** deve passar pela revisão nativa (U.6).
- Inspeção visual: as 128 páginas foram vistas em pranchas de contato (50 dpi) e 22 páginas foram examinadas em alta resolução (110 dpi): 1, 8, 12, 13, 17, 20, 26, 31, 36, 42, 44, 47, 57, 61, 67, 73, 79, 85, 91, 98, 105, 117. Não houve teste com leitor de tela, prova de impressão ou leitura em e-readers.
- Correspondência PDF ↔ Markdown verificada frase a frase de forma automática para Orientamento e capítulos 1–16. Fondamenti, Allegati, Crediti e Indice só existem no PDF.

---

# PARTE C — PROBLEMAS CRÍTICOS (P0)

### P0-01 — Ausência de revisão humana nativa declarada no próprio livro
- **Localização:** Crediti (p.2): «Non è ancora stato rivisto da un madrelingua brasiliano.» Cap. 3 (p.22): «Nessuna di queste letture è stata validata da una voce umana.» Notas de vários capítulos: «in attesa di revisione di un madrelingua».
- **Impacto:** um produto pago que declara não ter sido revisado por falante nativo perde confiabilidade, e os erros desta auditoria confirmam o risco.
- **Correção:** a IA **não pode** resolver isso sozinha. Produza o **pacote de revisão nativa** (U.6) e o **pacote de revisão editorial italiana** (U.7). Mantenha as frases dos Crediti e do cap. 3 **verdadeiras**: só altere quando a revisão humana tiver ocorrido e houver registro do autor (nome do revisor e data, fornecidos pelo autor).
- **Áudio de corgly.app (PARTE G2):** se for gravado por falantes nativos, ajuda a validar as transcrições (AUD-04), mas não substitui a revisão do texto, da naturalidade e das traduções.
- **Validação:** `PENDENZE.md` lista a revisão nativa como condição de venda; nenhum texto afirma revisão inexistente.

### P0-02 — A convenção de nasalidade contradiz a própria regra
- **Evidência:** a legenda (cap. 3, p.17–18; Allegato A, p.115) diz: «apostrofo — nasalità della vocale o del dittongo. Non cancella una consonante a inizio sillaba e **non aggiunge una n**». Mas a maioria das transcrições escreve uma *n* antes do apóstrofo: *sin'*, *un'*, *ein'*, *chèin'*, *màin'*, *bèin'*, *tèin'*, *vèin'*, *con'*, *òn'gi*, *jèn'ci*, *en'trà*, *òn'da*, *quàn'du*, *lisèn'sa*… Já outras não: *là'*, *nàu'*, *màu'*, *pàu'*, *sàu'*, *amagnà'*. Um italiano lê *sin'* e *un'* com /n/ — exatamente o erro que o livro diz para evitar («non chiudere come *anno*»). Além disso, *un'* coincide com o artigo italiano elidido (*un'altra*), que aparece dezenas de vezes no mesmo texto.
- **Correção:** aplicar a **convenção unificada** definida em PR-01 (apóstrofo sozinho = vogal nasal; nunca *n* antes do apóstrofo) em todo o livro, nos infográficos e no Allegato A; reescrever a legenda.
- **Validação:** teste T1-a (nenhuma sequência *vogal + n'* dentro de transcrições) e leitura humana da legenda.

### P0-03 — Erros de acento tônico (texto e gráfico)
1. **Cap. 5, p.32.** *Original:* «L'accento scritto sposta la regola: *café* sull'ultima, *fácil* sulla terzultima.» *Problema:* *fá-cil* tem duas sílabas: a tônica é a **penúltima**. *Substituição:* «L'accento scritto segnala le eccezioni: *café* ha la sillaba forte sull'ultima; *fácil* sulla penultima (senza accento, con la *l* finale, sarebbe sull'ultima); *música* sulla terzultima.»
2. **Infográfico p.31.** Mostra *Bra* como bloco alto («sillaba forte») e *sil* baixo; a legenda diz «Il blocco alto è la sillaba forte». *Brasil* é oxítona (bra-**SIL**), e a própria transcrição *brazìu* acima do gráfico marca a última. *Correção:* inverter as alturas (*Bra* baixo, *sil* alto); ver DG-05.
3. **Cap. 5, regra de acentuação (p.32).** *Original:* «Se la parola finisce in *a*, *e*, *o*, *em* o in vocale più *s*, la sillaba forte è di solito la penultima: *casa*, *falam*.» *Problema:* *falam* termina em *-am*, que não está na lista; e faltam as terminações oxítonas *-i*, *-u*, *-im*, *-um* (*aqui*, *comi*, *parti*, palavras do próprio livro). *Substituição:* «Se la parola finisce in *a*, *e*, *o* (anche seguite da *s*), in *am*, *em* o *ens*, la sillaba forte è di solito la penultima: *casa*, *nome*, *falam*, *ontem*. Se finisce in *i* o *u* (anche con *s*), in *im*, *um*, *l*, *r*, *z* o in un'altra consonante, è di solito l'ultima: *aqui*, *comi*, *falar*, *papel*, *Brasil*.»
- **Validação:** revisão nativa + conferência do gráfico renderizado.

### P0-04 — Transcrições que levam um italiano a pronunciar errado
| ID | Local | Original | Problema | Substituição |
|---|---|---|---|---|
| P0-04a | Cap. 3, p.19 | *guerra* → gèha | Em italiano *gè* = /dʒɛ/ (*gelato*) | *guerra* → ghèha (e acrescentar: «*gh*, perché *gè* in italiano si leggerebbe come in *gelato*») |
| P0-04b | Cap. 5, tabela p.33 e «Da ricordare» | *dia* → già; «In italiano, vicino a: *già*» | Em *già* o *i* não se pronuncia: o italiano lê /dʒa/, uma sílaba; *dia* tem duas | *dia* → gìa; coluna: «*gi* di *gita*» |
| P0-04c | Cap. 5, tabela p.33; Chiave 4 (p.34); cap. 3 p.19 | *tia* «vicino a *ciao*»; «Cìa, come *ciao*»; «*T* prima di *i* suona come *ci* di «cielo»» | Em *ciao* e *cielo* o *i* é mudo; o modelo apaga o /i/ | «*ci* di *cinema*». Chiave 4: «Cìa: la *ci* di *cinema*, non la *cia* di *ciao*, dove la *i* non si sente [F4].» |
| P0-04d | Cap. 14, p.93–94 | «*Né* chiede conferma, ed è nasale: nè'.» / «èla tà là, nè'?» | *Né* é oral [nɛ] | «*Né* chiede conferma. Si legge nè: la vocale non è nasale, anche se la parola viene da *não é*.» / «nè?» |
| P0-04e | Cap. 11, p.74 | «quàn'du vossê **viê**, mi avìza» | *vier* tem *e* **aberto** (como *quer*); o circunflexo do livro indica vogal fechada | «quàn'du vosê vièh, mi avìza» (*h* = soffio della *r* finale, como em *favòh*) |
- **Validação:** T1 (lint) + revisão nativa.

### P0-05 — Gabaritos que ensinam uso falso ou pouco natural
1. **Cap. 2, exercício 8 e Chiave 8 (p.16).** *Original:* «8. Il film ti è piaciuto moltissimo. *Esquisito* o *delicioso*?» / Chiave: «Per «buonissimo», *delicioso*.» *Problema:* *delicioso* se diz de comida; *o filme é delicioso* não é natural em PB. *Substituição:* exercício: «8. Il piatto ti è piaciuto moltissimo. *Esquisito* o *delicioso*? E se invece il sapore ti sembra strano?» / Chiave: «8. Per «buonissimo», *delicioso*. *Esquisito*, qui, direbbe che il sapore è strano. Se il sapore è strano, *esquisito* è la parola giusta [F23].»
2. ***Logo* apresentado como «non subito».** Cap. 7 (p.47): «*Logo* non è «subito»: è «tra poco» o «poi».»; «Da ricordare» (p.48): «*Logo* è «tra poco».»; Allegato B n.º 32; Cap. 15 (p.101): «*Logo* è «tra un attimo», non l'italiano «subito»»; exercício 15.6 e Chiave 15.6; «Da ricordare» do cap. 15. *Problema:* *logo* é polissêmico: «presto» (*até logo*), «subito dopo» (*logo depois*, *logo que*) e, em pedidos, «in fretta, subito» (*Vem logo!*). No diálogo do bar, *Você tem como trazer logo? Estou com pressa* significa justamente «traga rápido». O gabarito inventa um contraste inexistente. *Substituições:*
   - Cap. 7: «*Já* per «subito» vuol dire anche «già»: *já vou* è «arrivo subito», *já comi* è «ho già mangiato». *Logo* dipende dal contesto: *até logo* è «a presto», *logo depois* è «subito dopo», e in una richiesta come *Vem logo!* vuol dire «sbrigati». Per «subito, adesso», la scelta più sicura è *já*.»
   - Cap. 7, «Da ricordare»: ««Subito, adesso» si dice *já*. *Súbito* è «improvviso». *Logo* cambia con il contesto: «presto», «subito dopo», «in fretta».»
   - Allegato B, n.º 32, coluna 3: «*súbito*: improvviso, aggettivo. *Logo* dipende dal contesto: «presto», «subito dopo», «in fretta».»
   - Cap. 15, nota após o diálogo: «*Pode trazer logo?*, detto da chi ha fretta, è «può portarlo subito?». *Já vai!* è la risposta del cameriere: «arriva subito!».»
   - Ex. 15.6: «Nel mini-dialogo, che cosa chiede il cliente con *logo*, e che cosa promette il cameriere con *já vai*?» / Chiave: «Il cliente chiede di fare in fretta: qui *logo* è «subito, in fretta». Il cameriere promette che arriva subito: *já vai*.»
   - Cap. 15, «Da ricordare»: «*Já vai!* è «arriva subito!». *Logo* cambia con il contesto: al bar, con *estou com pressa*, vuol dire «in fretta».»
3. **Gabaritos que rejeitam respostas legítimas** — ver GAB-01 (Verifica sett. 8 n.º 2 e Cap. 9 n.º 4: *Onde é o banheiro?* e *Onde está o banheiro?* também são corretas).
- **Validação:** T3 (coerência exercício ↔ gabarito) + revisão nativa.

### P0-06 — Tradução que muda o sujeito no exemplo-chave do infinitivo pessoal
- **Cap. 11, p.75.** *Original:* «> Antes de sairmos, você fecha a porta. … «Prima di uscire, chiudi la porta.» Qui i soggetti sono due.» *Problema:* o italiano «Prima di uscire, chiudi» atribui a saída a «tu»; o português diz «antes de **nós** sairmos, **você** fecha». A tradução apaga o ponto que o exemplo deveria ensinar. *Substituição:* «Prima che usciamo, chiudi la porta.» Qui i soggetti sono due: *nós* esce, *você* chiude. L'italiano ha bisogno di «prima che» con il congiuntivo; il portoghese usa l'infinito personale.»
- **Validação:** revisão editorial italiana.

### P0-07 — Erro de italiano no subtítulo da capa
- **Capa (p.1).** *Original:* «Suoni, falsi amici e grammatica che l'italiano non ti prepara». *Problema:* *preparare qualcuno **a** qualcosa* exige «a cui»; «che … non ti prepara» é agramatical. *Substituição recomendada:* «Suoni, falsi amici e grammatica a cui l'italiano non ti prepara». *Alternativa (mais curta, decisão do autor):* «Suoni, falsi amici e grammatica: dove l'italiano ti inganna».
- **Validação:** capa reexportada e conferida em miniatura (T6).

### P0-08 — Metadados visíveis ao comprador estão errados
- **Evidência (`pdfinfo`/`pikepdf`):** `Title: Livro restaurado` (aparece na aba do navegador e na biblioteca dos leitores de PDF); sem `Author`, `Subject` ou `Keywords`; `/Lang pt-BR` num documento cujo texto é italiano (leitores de tela usarão voz portuguesa); PDF sem tags (`Tagged: no`).
- **Correção:** ver TEC-01 a TEC-03.
- **Validação:** T5.

---

# PARTE D — REVISÃO DO ITALIANO

> Formato: **Original → Problema → Substituição**. Aplique nos `.md` e nos arquivos do PDF que não têm fonte (reconstrua-os primeiro; ver S.2).

**IT-01 (P1) — Cap. 1, p.9.** «si può avere un accento chiaro e farsi capire bene [F17]» → «chiaro» significa o oposto do que se quer dizer → «si può avere un accento straniero marcato e farsi capire bene [F17]».

**IT-02 (P1) — Cap. 4, p.25.** «Dì la *a* di «lana»» → imperativo de *dire* é *di'*; *dì* é «giorno». O livro usa *di'* corretamente em todas as tabelas → «Di' la *a* di «lana»».

**IT-03 (P1) — Cap. 1, p.7.** «In questo libro la somiglianza ti fa leggere in fretta. Poi ti avverte dove ti tradisce. Quel passaggio si chiama trasferimento: usi una regola italiana senza accorgertene. Quando ti fa dire una cosa falsa, è trasferimento negativo.» → sujeito incoerente (a semelhança «avverte») e «quel passaggio» sem referente → «In questo libro sfrutti la somiglianza per leggere in fretta, e impari a riconoscere i punti in cui ti tradisce. Quando usi una regola dell'italiano senza accorgertene, si parla di trasferimento; quando ti porta a dire una cosa sbagliata, di trasferimento negativo.»

**IT-04 (P2) — Cap. 1, p.7.** «Vuoi parlare con persone brasiliane. Quasi tutte parlano questa variante.» → «quasi tutte» é ilógico (os brasileiros falam a variante brasileira) → «Vuoi parlare con persone brasiliane: è la variante che usano.»

**IT-05 (P1) — Infográfico p.85 (cap. 13), legenda.** «Il trattamento segue la scena. Non lo decide l'età di chi disegni.» → frase sem sentido («di chi disegni»), que também contradiz a tabela do capítulo (a idade conta: *moço* para um homem jovem, *senhor* para pessoas mais velhas) → nova legenda conforme DG-11: «Il trattamento dipende dalla scena e dal rapporto, non solo dall'età.»

**IT-06 (P2) — Cap. 6, p.35.** «Tre suoni, tre abitudini italiane da non portare dietro.» → «da non portarti dietro».

**IT-07 (P2) — Orientamento, p.4.** «Il pubblico principale sono due gruppi.» → «Il libro si rivolge soprattutto a due gruppi.»

**IT-08 (P2) — Orientamento, p.4.** «Riconoscere un cognato non è il livello A1.» → *cognato* para um italiano é o cunhado, e o termo só é explicado no cap. 2 → «Riconoscere una parola simile all'italiano non significa avere già il livello A1.»

**IT-09 (P2) — Diagnóstico n.º 3 (p.6) e Chiave.** «Tu parli al posto di Ana: vuoi il libro a casa di Ana.» → «Parli tu, e sei Ana: vuoi il libro a casa tua.» Na chave: «Parla Ana, e il libro viene verso di lei.» → «Parli tu, che sei Ana, e il libro viene verso di te.»

**IT-10 (P2) — Terminologia do sistema de estudo.** Padronizar em todo o livro (cap. 1, 16, Allegati E e G, quadros):
- «cartellino/i» (= etiqueta, cartão do árbitro, ponto eletrônico) → «flashcard» (inv.), explicando na primeira ocorrência: «una flashcard (una scheda con la domanda davanti e la risposta dietro)».
- «ripresa/riprese» no sentido de revisão → «ripasso/ripassi». Coluna «Ripresa» das tabelas → «Ripasso».
- Rótulo de caixa «TIENI» → «OBIETTIVO».
- «ti torna», «la verifica qui sotto ti torna» → «ti riesce», «superi la verifica qui sotto».
- «la frase fa il lavoro» (rubrica, cap. 16) → «la frase raggiunge lo scopo».
- «non sta in piedi» (4 ocorrências: cap. 8 ×3, cap. 12) → manter no máximo uma vez; nas outras, «è sbagliata» / «non funziona».

**IT-11 (P3) — Títulos de seção.** «Cosa promette questo libro, e cosa no» → «Che cosa promette questo libro, e che cosa no» (o livro usa «Che cosa» nas demais ocorrências). «Due trappole di spelling» (cap. 3) → «Due trappole di grafia». «Tre usi, non due colonne sole» (cap. 14) → «Tre registri, non due».

**IT-12 (P2) — Cap. 7, p.47.** «Tre precisazioni che le tabelle da sole non tengono.» → seguem **cinco** parágrafos (*já/logo*, *pronto*, *sede*, *figa*, *caro*) e «non tengono» é impróprio → «Alcune precisazioni che le tabelle, da sole, non danno.»

**IT-13 (P3) — Cap. 7, p.40.** «Non impararle tutte in una seduta. Prima di ogni scena, sei trappole che da sole evitano guai veri.» → «Non impararle tutte in una volta. Prima delle scene, eccone sei che da sole ti evitano guai veri.»

**IT-14 (P3) — Cap. 3, p.22.** «Se una parola ti esce «italiana», torna alla riga della tabella, non alla velocità.» → «Se una parola ti esce «all'italiana», torna alla riga della tabella invece di accelerare.»

**IT-15 (P2) — Estilo: frases fragmentadas e negações em série.** O texto tem 123 ocorrências de «non è / Non è» e muitos parágrafos com 4–6 frases de menos de 8 palavras, um padrão repetitivo que cansa a leitura. **Não reescreva tudo.** Critério: revise só (a) aberturas de capítulo e (b) parágrafos com 3 ou mais frases curtas seguidas **e** 2 ou mais «non è». Meta: reduzir as negações em cerca de 40%, sem perder nenhuma informação. Modelos:
- Cap. 3, «Senza file audio»: «Il libro non ha registrazioni. Non ci sono codici da inquadrare. La pronuncia, qui, non viene misurata. Capire questa legenda non è riconoscere il suono in un'altra voce, né produrlo, né farsi capire. Sono quattro capacità.» → «Il libro non ha registrazioni né codici QR, e non misura la tua pronuncia. Capire questa legenda è solo la prima di quattro capacità: le altre sono riconoscere il suono nella voce di altri, produrlo e farti capire.»
- Cap. 13, abertura: «In italiano hai due registri, *tu* e *Lei*. In portoghese brasiliano non è una traduzione uno a uno. Qui ci sono tre fatti diversi. Non mescolarli.» → «In italiano scegli tra *tu* e *Lei*. In portoghese brasiliano la corrispondenza non è uno a uno, e entrano in gioco tre fatti diversi, da tenere separati:»

**IT-16 (P2) — Títulos de capítulo.** «Leggere senza leggere in italiano» (cap. 3) é obscuro → «Leggere il portoghese senza leggerlo all'italiana». «Falsi amici per scene di vita» (cap. 7) é forçado → «Falsi amici, scena per scena». Atualize o índice, os marcadores do PDF, os cabeçalhos correntes e as referências cruzadas. *(Se o autor preferir manter os títulos, registre a decisão.)*

**IT-17 (P2) — Crediti, p.2.** «Le illustrazioni, generate con IA in stile di disegno didattico, sono disegni. Non ritraggono persone, luoghi o eventi reali.» → «Le illustrazioni sono state generate con l'intelligenza artificiale e non ritraggono persone, luoghi o eventi reali.»

**IT-18 (P2) — Cap. 11, ex. 2.** «Vuoi dire «se potrò, aiuto», un fatto che ancora non c'è.» → «Vuoi dire «se potrò, ti aiuto»: un fatto che ancora non c'è.»

**IT-19 (P3) — Cap. 12, ex. 2.** «Traduci, distinte: …» → «Traduci le due frasi, senza confonderle: …»

**IT-20 (P3) — Cap. 5, p.30.** «*Casa* diventa CÀ-za.» e «*Casa* è CÀ-za» (maiúsculas fora da legenda) → «*Casa* si legge càza: forte la prima sillaba, debole la seconda.»

**IT-21 (P3) — Apóstrofos tipográficos.** Se padronizar o italiano para ’, **exclua** as transcrições: nelas o apóstrofo é um símbolo fonético. Antes, envolva toda transcrição num `<span class="tr">` (ver PR-00).

**IT-22 (P3) — Legendas de infográficos com tom de bordão** («La forma inganna…», «Ne e ci non si traducono»): ver PARTE N para os textos novos.

---

# PARTE E — REVISÃO DO PORTUGUÊS BRASILEIRO

> Toda frase nova marcada como **proposta** precisa passar pela revisão nativa (U.6) antes da venda.

**PB-01 (P0)** — *delicioso* para filme: ver P0-05.1.

**PB-02 (P0)** — *logo*: ver P0-05.2.

**PB-03 (P1) — *Foi ótimo* para comida.** Cap. 7, Chiave 7 (p.49): «*Foi ótimo* o *Mandou bem*.» para «un amico ha cucinato bene». *Foi ótimo* refere-se a um evento; para comida é natural *Estava ótimo!* / *Ficou uma delícia!* → Chiave 7: «*Estava ótimo!* o *Mandou bem!* (informale). *Hábil* andrebbe bene se parli di una capacità tecnica, non dell'applauso per la cena.» Mantenha *Foi ótimo* na tabela do *bravo* para «un'azione, un evento riuscito», e marque *Mandou bem* como **informale** (tabelas do cap. 7 e Allegato B n.º 18).

**PB-04 (P1) — Pedidos de bar com atenuação excessiva.** Cap. 15, «Tre scene» e mini-diálogo: «Com licença, moço, será que você tem como me trazer mais água?» e «Com licença, moço... Será que você tem como me trazer um cafezinho? … Você tem como trazer logo?». Empilhar *com licença* + *moço* + *será que* + *tem como* para pedir água ou café a um garçom não é natural; *tem como* sugere uma dificuldade real. Mantenha *Será que você tem como…?* nas cenas em que a atenuação faz sentido (a colega e o relatório; o pedido de ajuda) e use, no bar:
- Cena «Al bar» (proposta): «> Moço, por favor, me traz mais uma água?» / «Scusi, mi porta ancora un'acqua?»
- Mini-diálogo (proposta):
  > – Moço, por favor! Me traz um cafezinho?
  > – Claro! Só isso?
  > – Ah, e um pão de queijo também. Pode trazer logo? Estou com pressa.
  > – Com certeza, já vai!
  > – Obrigado!
  > – De nada.

  Tradução: «Scusi! Mi porta un caffè? — Certo. Nient'altro? — Ah, anche un pão de queijo. Può portarlo subito? Ho fretta. — Certo, arriva subito! — Grazie! — Prego.» Explique em uma linha que *pão de queijo* é um pãozinho de queijo típico. Atualize a transcrição, o texto explicativo (incluindo P0-05.2) e as referências a «Será que você tem como me trazer um cafezinho?».

**PB-05 (P1) — Mini-diálogo do cap. 14 incoerente (p.94).** «– Vi. Ela tá lá, né? – Ah, tá! Eu não sabia, não. – Você gosta de café? – Gosto.» Quem viu Ana pergunta ao outro se ela está lá; depois o assunto muda bruscamente. O diálogo existe só para reunir recursos. Proposta que mantém todos os recursos (*Vi* sem objeto, *tá*, *Ah, tá!*, dupla negação, *né?* com função real, *Gosto*):
  > – Oi, tudo bem? Você viu a Ana hoje?
  > – Vi. Ela tá no café da esquina.
  > – Ah, tá! Eu não sabia, não. Vamos lá?
  > – Vamos. Você gosta de café, né?
  > – Gosto.

  Tradução: «Ciao, tutto bene? Hai visto Ana oggi? — Sì, l'ho vista. È al bar all'angolo. — Ah, ecco. Non lo sapevo. Andiamo? — Andiamo. Ti piace il caffè, vero? — Sì.» Atualize a transcrição e a nota explicativa que vem depois.

**PB-06 (P1) — «A gente moramos/vamos» chamado de «calco».** Cap. 13 (p.85): «*A gente moramos* è un calco»; cap. 14 (p.92): «*A gente vamos* è un calco». Não é decalque do italiano: é uma forma popular brasileira, estigmatizada. → «*A gente vamos* si sente in parlate popolari, ma è stigmatizzato: evitalo. Il verbo resta al singolare: *a gente vai* [F41].» Mantenha «calco» só para *diz-me*, *chama-me*, *devo dizer-te*.

**PB-07 (P1) — Falsa dificuldade «A gente non è il tu» e omissão do falso amigo real.** Cap. 13, título e texto (p.85); Fondamenti (p.52: «*A gente* non traduce il *tu* italiano»). Nenhum italiano confunde *a gente* com «tu»; a armadilha real é *gente* = «la gente / le persone». → Título: «*A gente* non è «la gente»». Acrescentar: «Attenzione: *a gente*, con l'articolo, è «noi». *Gente*, senza articolo, è «persone»: *tem gente aqui*, «c'è gente qui». E *Gente!*, da solo, è un richiamo al gruppo: «Ragazzi!».» Remova as frases sobre «tu» nos dois lugares.

**PB-08 (P1) — *câmera* definida só como «videocamera».** Cap. 7 (tabela e nota, p.45) e Allegato B n.º 33. *Câmera* = máquina fotográfica, câmera de vídeo, câmera do celular. → «*câmera*: macchina fotografica o videocamera (anche quella del telefono)». Nota opcional (P3): *Câmara* (com *a*) é a assembleia: *Câmara dos Deputados* = «Camera dei deputati».

**PB-09 (P1) — *estância* com sentido duvidoso.** Cap. 7 e Allegato B n.º 35: «tenuta, o un periodo in un luogo». No PB atual, *estância* é sobretudo «fazenda de criação, no Sul» e «località turistica o termale» (*estância hidromineral*); «permanência» é raro. → «*estância*: grande fattoria (soprattutto nel Sud) o località turistica/termale (*estância hidromineral*). Non è una stanza.» Avalie (P3) remover a linha por baixa utilidade.

**PB-10 (P2) — Falta *cômodo*.** Cap. 7 (p.45), após «Non è la traduzione di ogni «stanza»»: acrescentar «La parola generica per «stanza di una casa» è *cômodo*: *um apartamento de três cômodos*.»

**PB-11 (P2) — *pasta* → só *macarrão*.** Cap. 7 e Allegato B n.º 14: acrescentar *massa*, que é o termo genérico (*restaurante de massas*); *macarrão* é corrente e mais coloquial. → coluna «Per il senso italiano, di'»: «*massa*, *macarrão* †».

**PB-12 (P2) — Frases-modelo de *pedir* pouco naturais como enunciados.** Cap. 8, tabela (p.56): «*Peço um café.*», «*Peço um favor.*». São corretas como descrição, mas ninguém pede café dizendo isso. Acrescente abaixo da tabela: «Queste frasi descrivono l'azione. Nella scena reale dici *Vou pedir um café* («ordino un caffè») o *Posso te pedir um favor?* («posso chiederti un favore?»).»

**PB-13 (P1) — *Onde fica* apresentado como única forma.** Cap. 9 (p.62–63), Verifica sett. 8 n.º 2, Chiave 9.4: *Onde é o banheiro?* (muito frequente no parlato) e *Onde está o banheiro?* também são corretas. → Cap. 9, depois de «Chiede dove si trova il bagno…»: «Nel parlato senti spesso anche *Onde é o banheiro?*, e *Onde está o banheiro?* è corretto. *Onde fica* è la formula più sicura per un luogo fisso.» Ver GAB-01.

**PB-14 (P2) — Registro «mail di lavoro» com exemplo implausível.** Cap. 14, «Tre battute» (p.94): «In una mail: *Onde você está? Preciso do relatório até sexta.*». Ninguém pergunta «onde você está?» num e-mail. → Mantenha a tabela de três registros com *Cê tá onde?* / *Você está onde?* / *Onde você está?*, mas rotule a terceira coluna «scritto sorvegliato» (não «mail di lavoro»). Em «Tre battute», a linha do e-mail passa a ser (proposta): «In una mail: *Será que você tem como me enviar o relatório até sexta?*» (estrutura ensinada no cap. 15). Atualize o objetivo do capítulo e a prova final n.º 4 (EX-12).

**PB-15 (P2) — *me avise* / *me avisa* alternados sem explicação.** Cap. 11: tabela e chave usam *me avise*; os exemplos usam *me avisa*. → Após o primeiro exemplo: «*Me avisa* è il parlato; *me avise* è più sorvegliato. Tutte e due sono corrette.»

**PB-16 (P3) — «Obrigado, senhor.»** (cap. 13, diálogo) soa rígido. → «Obrigado!» (o *senhor* já está na pergunta). Ajuste a tradução para «Grazie mille.»

**PB-17 (P3) — *presunto*.** No Brasil, *presunto* sem especificação é em geral o cozido; o cru é *presunto cru*. Nota de uma linha no cap. 7.

**PB-18 (P3) — *mas* e *mais*.** Cap. 7, p.48: «*Mas* … si legge màs. *Mais* … si legge màis.» Muitos brasileiros pronunciam *mas* como [majs]. → «*Mas* si legge màs, e molti la dicono come *mais*: il contesto le separa.»

**PB-19 (P3) — *Para eu ir*.** Cap. 11: nota opcional: «Nel parlato senti anche *para mim ir*: è comune, ma non è la forma da usare per scritto.»

---

# PARTE F — REVISÃO DAS TRADUÇÕES

**TR-01 (P0)** — Cap. 11, *Antes de sairmos*: ver P0-06.

**TR-02 (P1) — Cap. 7, mini-diálogo (p.48).** «Vuoi un caffè? — Lo voglio. Però il bicchiere è sporco. — Ne prendo un altro.» → «Lo voglio» soa como voto de casamento; pragmaticamente *Quero* = «sì» → «Vuoi un caffè? — Sì, grazie. Però il bicchiere è sporco. — Te ne prendo un altro.» Mantenha a nota explicativa com: «*Quero*, alla lettera «(lo) voglio», è il modo normale di dire sì a un'offerta.»

**TR-03 (P1) — Cap. 13, diálogo (p.87).** «Mi scusi, sa dov'è la farmacia? — Lo so, è lì all'angolo. — Grazie, signore.» → «Mi scusi, sa dov'è la farmacia? — Sì, è lì all'angolo. — Grazie mille.» Na nota: «*Sei*, alla lettera «(lo) so», qui vale «sì».»

**TR-04 (P1) — Cap. 8 (p.57–58).** Traduções explicativas apresentadas como se fossem a tradução:
- «*Vou levar o livro para a sua casa.* … «Lo porto via da qui, verso casa tua.»» → «Te lo porto a casa.» (alla lettera: lo porto via da qui, verso casa tua)»
- «*Você vem aqui em casa?* … «Vieni qui?»» → ««Vieni da me?»»
- «*Vou, sim.* → vòu, sin'. «Vengo», dal suo posto: lui si allontana dall'ufficio.» → «*Vou, sim.* → vòu, sin'. «Sì, vengo.» In italiano Bruno dice «vengo»; in portoghese dice *vou*, perché dal suo punto di vista si allontana dall'ufficio.» (ver PED-05)

**TR-05 (P2) — Cap. 9, texto de leitura (p.63).** «Ieri tutti sono diventati stanchi.» → «Ieri si sono stancati tutti.» E «Questo fiume è sporco, di natura.» → «Questo fiume è sporco (è sempre così).»

**TR-06 (P2) — Cap. 11 (p.74).** «Se potrò, vado.» → mistura não natural → «Se posso, ci vado.» Acrescentar: «L'italiano si accontenta del presente; il portoghese, per un fatto futuro ed eventuale, vuole *puder*.»

**TR-07 (P2) — Cap. 10, *no interior*.** Ex. 10.8: «Da bambino abitavi in campagna.» → *interior* no Brasil = cidades fora das capitais/litoral → «Da bambino abitavi in provincia, lontano dalla grande città.» Revise a chave 10.8.

**TR-08 (P2) — Cap. 15, cena do bar.** Ver PB-04 (a tradução «Permesso, mi scusi, avrebbe modo di…» acumula fórmulas; *com licença* para chamar o garçom não é «permesso»).

**TR-09 (P2) — *Você* traduzido ora por «tu», ora por «Lei».** Cap. 15: «avresti modo di aiutarmi» (colega) × «avrebbe modo di portarmi» (garçom). Isso é legítimo, mas não é explicado e contradiz «*Você* … il registro, tra pari, è quello del tu» (cap. 13). → Acrescentar no cap. 13: «Nelle traduzioni di questo libro *você* diventa «tu» tra pari e «Lei» quando la scena italiana lo richiede (un cameriere, uno sconosciuto). Il verbo portoghese non cambia.»

**TR-10 (P3) — Diferencie tradução literal e natural.** Sempre que a tradução natural se afastar da estrutura (TR-02, TR-03, TR-04), mostre a natural entre « » e a literal entre parênteses com «alla lettera». Aplique o mesmo padrão em todo o livro.

---

# PARTE G — REVISÃO DA PRONÚNCIA E DA TRANSCRIÇÃO

## G.0 Pré-requisito técnico — PR-00 (P1)
Envolva **toda transcrição** (blocos `>` de leitura, colunas «Si legge», transcrições após «→» no texto, infográficos) num marcador semântico, por exemplo `<span class="tr">…</span>` (ou `<p class="tr">`). Isso permite: (a) estilo visual distinto, que separa a transcrição do italiano (*un'* fonético × *un'altra*); (b) o lint T1; (c) excluir as transcrições de correções tipográficas e ortográficas do italiano.

## G.1 PR-01 (P0) — Convenção unificada de nasalidade
**Decisão recomendada (adote-a, salvo instrução contrária do autor):** *o apóstrofo, sozinho, marca a vogal ou o ditongo nasal. Nunca se escreve n antes do apóstrofo. Um n só aparece se for uma consoante pronunciada.*

Regra de acento gráfico nos monossílabos: monossílabos **tônicos** levam acento grave (*nàu'*, *là'*, *sì'*, *jà*, *sò*); monossílabos **átonos** (artigos, preposições, conjunções, pronomes átonos, *em*, *com*, *um* artigo) não levam.

Tabela de conversão (todas as ocorrências no livro e nos infográficos):

| Atual | Nova | | Atual | Nova |
|---|---|---|---|---|
| sin' (*sim*) | sì' | | jèn'ci | jè'ci |
| un' (artigo *um*) | u' | | òn'gi | ò'gi |
| un' (numeral *um*, tabela cap. 4) | ù' | | òn'da | ò'da |
| ein' (*em*) | ei' | | en'trà | e'trà |
| chèin' | chèi' | | quàn'du | quà'du |
| màin' | mài' | | mùn'du | mù'du |
| bèin' | bèi' | | can'sàdu | ca'sàdu |
| tèin' | tèi' | | dan'sàn'du | da'sà'du |
| vèin' | vèi' | | estudàn'du | estudà'du |
| tambèin' | ta'bèi' (ver PR-10) | | lisèn'sa | lisè'sa |
| òn'tein' | ò'tei' | | prezùn'tu | prezù'tu |
| con' (*com*) | co' | | reden'tòh | hede'tòh (ver PR-08) |
| sèn'pri | sè'pri | | lin'guìsa | li'guìsa |
| tran'quìlu | tra'quìlu | | aguen'tà | ague'tà |
| ultimamèn'ci | uutimamè'ci (ver PR-09) | | àn'tcis | à'cis (ver PR-07) |

**Nova linha da legenda** (cap. 3 e Allegato A): «apostrofo — la vocale (o il dittongo) prima dell'apostrofo è nasale: l'aria esce anche dal naso. Non è una *n* da pronunciare: *sim* → sì', non «sin». Se una *n* o una *m* aprono la sillaba, invece, si pronunciano: *não* → nàu'.»

Atualize também: o quadro do cap. 3 («Tre regole…»), a nota «*Nàu'* e *chèin'* sono una sillaba» (→ «*Nàu'* e *chèi'* sono una sillaba»), a tabela do cap. 4 (*sim* → sì', *um* → ù', *onda* → ò'da, *entrar* → e'trà, *mãe* → mài') e todos os blocos de leitura.

*Alternativa só se o autor exigir:* manter *n'* como símbolo único em **todas** as nasais (inclusive *làn'*, *nàun'*…) e reescrever a legenda dizendo que *n'* não se pronuncia. Não misture as duas.

## G.2 Correções pontuais de transcrição (convenção atual; converter depois com PR-01)

| ID | Prior. | Local | Original | Substituição | Motivo |
|---|---|---|---|---|---|
| PR-02 | P1 | Cap. 3 (legenda, tabela de letras, chaves 1–2), Allegato A, infográfico p.20 | fìglio, sògno | fìgliu, sògnu | O próprio livro reduz *-o* final a *u* (*tègnu*, *trabàgliu*, *fìglius*, *cafezìgnu*) |
| PR-03 | P1 | Cap. 3, 2.º texto | mìgnia | mìgna | Coerência com *tègnu*; *-gnia* é ambíguo em italiano |
| PR-04 | P1 | Cap. 3 (legenda), 7, 8, 11, 12, 14, 15, Allegato A | vossê; professòra; èssi; ìssu | vosê; profesòra; èsi; ìsu | Contradiz «Non allungare le consonanti» e *pàsu* (cap. 6); o italiano lê *ss* como consoante longa |
| PR-05 | P1 | Cap. 3 (quadro, parágrafo «*T* prima di *i*…», tabela, nota «*Jènti* vale solo qui»), cap. 5 | Sistema em etapas: *gente* → jènti no cap. 3, jèn'ci a partir do cap. 5 | Usar a forma final desde o cap. 3: *gente* → jè'ci; *de* → gi; *perto de casa* → pèrtu gi càza. Apagar as frases sobre etapas e acrescentar: «*t* e *d* davanti a *i* (anche alla *i* che viene da una *e* finale) suonano *ci* e *gi*: la regola completa è nel capitolo 5» | O livro afirma «i segni non cambiano capitolo per capitolo» e ensina primeiro uma pronúncia que depois corrige |
| PR-06 | P1 | Cap. 8, 11, 12, 14, 15 | pòdi (*pode*); ti lìgu (*te ligo*); un' pòucu di chèiju; vossê gòsta di cafè; di nàda | pògi; ci lìgu; un' pòucu gi chèiju; vosê gòsta gi cafè; gi nàda | O modelo do livro palataliza *d/t* + *i* átono final (cf. *tàrgi*, *ultimamèn'ci*) |
| PR-07 | P1 | Cap. 11 | àn'tcis di saìrmus | àn'cis gi saìrmus | *tci* não existe na convenção (cf. *jèn'ci*) |
| PR-08 | P1 | Cap. 9; cap. 15 (×2) | reden'tòh; resultàdu; relatòriu | heden'tòh; hezuutàdu; helatòriu | *R* inicial é forte (= *h* na legenda); *s* intervocálico = *z*; *l* em coda = *u* |
| PR-09 | P2 | Cap. 10 | ultimamèn'ci | uutimamèn'ci | *l* em coda = *u* (regra do cap. 6) |
| PR-10 | P1 | Cap. 8; cap. 12; cap. 15 | pergùntu; comprèi; tambèin' | pergùn'tu; con'prèi; tan'bèin' | Nasais sem marca (*gun*, *com*, *tam*) |
| PR-11 | P1 | Cap. 6, 13, 15, 11 | segnòh / u signòr / favòh / por favòr / megliò | Unificar: signòh, favòh, por favòh, megliòh | A mesma palavra tem três transcrições; a regra do livro: *r* final que não é de infinitivo = soffio *h* |
| PR-12 | P1 | Cap. 3 (trattino) e cap. 6 (tabela da *s*) | *mesmo* → mèsci-mu (Rio), mèsmu (SP) | Ver G.3 | *s* antes de consoante sonora fica sonora: [ˈmezmu] / [ˈmeʒmu]; além disso, *sci-* em italiano se lê /ʃi/, com vogal |
| PR-13 | P2 | Cap. 7, diálogo | chè un cafè | chè un' cafè (→ chè u' cafè após PR-01) | *um* sem marca de nasalidade |
| PR-14 | P2 | Infográfico p.36 | braziu | brazìu | Falta o acento da sílaba tônica |
| PR-15 | P2 | Cap. 3, tabela de letras | linhas «ç — *s* sorda, breve» e «ss, ç — *s* sorda e breve» | Uma só linha: «ss, ç, e *c* davanti a *e*/*i* — *s* sorda e breve — *passo*, *coração*, *cedo* — pàsu, corasàu', sèdu» | Duplicação |

## G.3 PR-12 — Nova redação para o *s* em coda
- **Cap. 3** (substitui o parágrafo «Se il suono di *scena* sta prima di una consonante…»): «Prima di una consonante, o in fondo alla parola, il suono di *scena* lo scrivo *sh*, come nell'inglese *show*, perché *sc* più consonante in italiano si legge «sk»: a Rio, *festa* → fèshta. Lo rivedi nel capitolo 6.»
- **Cap. 6**, nova tabela:

| Parola | San Paolo | Rio de Janeiro |
|---|---|---|
| *festa* («festa») | fèsta | fèshta |
| *mesmo* («stesso») | mèzmu | mèjmu |

  Texto: «Davanti a una consonante sonora (*m*, *n*, *b*, *d*, *g*, *v*, *l*, *r*) anche la *s* diventa sonora: a San Paolo è la *z* di *càza*, a Rio la *j* di *jour*.»
- **Legenda (cap. 3 e Allegato A):** acrescentar as linhas «*sh* — il suono di *scena* prima di consonante o in fondo alla parola: *festa* (Rio) → fèshta» e as de G.4.

## G.4 PR-16 (P1) — A legenda omite os símbolos *s* e *z*
Em italiano, *z* é africada (*zio*, *pizza*) e a pronúncia de *s* intervocálico varia por região. A transcrição usa *z* para [z] (*càza*) e *s* para [s] (*corasàu'*), mas a legenda não o diz. Acrescente ao cap. 3 e ao Allegato A:
- «*s* — sempre sorda, come in *sole*, anche tra due vocali: *corasàu'*.»
- «*z* — la *s* sonora di *rosa* come la dice il Nord Italia. Mai la *z* di *zio* o di *pizza*: *casa* → càza.»
- «davanti a *nh* la vocale si nasalizza da sola: non la segno (*tenho* → tègnu).»

## G.5 Outras correções de conteúdo fonético
- **PR-17 (P2) — *ã* não é só «a + naso».** Cap. 4: «*lã* e *lá* … solo il naso» / «l'unico suono che cambia è la nasalità». A *a* nasal é também mais fechada [ɐ̃]. → Acrescentar: «La *a* nasale è anche un po' più chiusa della *a* di *là*: la bocca si apre meno.» Mude «solo il naso» para «soprattutto il naso».
- **PR-18 (P2) — Falta *-am* final átono.** *falam*, *falavam* (Fondamenti, cap. 10) leem-se [ˈfalɐ̃w̃]. Acrescente à tabela do cap. 4: «*-am* in fondo, senza accento — dittongo nasale — *falam* — fàlau'».
- **PR-19 (P2) — Nota «veneta».** Cap. 4: «In alcune zone di immigrazione veneta in Brasile» generaliza a partir de um estudo de uma única localidade [F12]. → «In una comunità di origine veneta dello stato di Espírito Santo, studiata in [F12], *ão* può suonare come una *o* nasale sola.»
- **PR-20 (P2) — *Avô/avó* e o circunflexo.** Defina na legenda quando o circunflexo é usado (vogal tônica **fechada** que contrasta ou que o leitor tenderia a abrir: *vosê*, *comê*, *trazê*) e aplique-o de forma coerente; *vier* e *quer* têm *e* aberto (sem circunflexo).
- **PR-21 (P3) — *x*.** Tabela do cap. 3: acrescentar exemplos com /s/ (*próximo* → pròsimu) e com /z/ (*exame* → ezàmi), ou trocar «cambia: *sci*, *s* o *ks*» por «cambia; impara la parola intera».
- **PR-22 (P3) — *gli/gn* longos em italiano.** Acrescentar à legenda: «In italiano *gli* e *gn* tra vocali sono lunghi; in portoghese no: tienili brevi.»
- **PR-23 (P3) — *l* em coda no Sul.** Cap. 6: acrescentar «In alcune zone del Sud la *l* finale resta una *l*.» (validar com a revisão nativa).

## G.6 Sincronização
O Allegato A deve repetir **exatamente** a legenda do cap. 3 após as mudanças. Os infográficos das p.20, 26, 31 e 36 devem usar a nova convenção.

---

# PARTE G2 — ÁUDIO COMPLEMENTAR (corgly.app)

> Informação do autor: haverá áudio complementar na plataforma **corgly.app**. O livro auditado foi escrito como se não houvesse áudio. Esta parte define como integrar o áudio **sem prometer o que não está confirmado**.

## G2.1 Campos a preencher pelo autor (não invente)
Crie no texto marcadores visíveis e liste-os em `PENDENZE.md`:
- `[URL_AUDIO]`: endereço exato da página do livro (o domínio informado é `corgly.app`; o caminho não é conhecido).
- `[ACCESSO_AUDIO]`: livre, com cadastro ou com código incluído na compra (onde o código aparece?).
- `[VOCI_AUDIO]`: quantas vozes, se são falantes nativos e de qual região (importa para PR-12, PR-23 e o modelo SP/Rio).
- `[DISPONIBILITÀ_AUDIO]`: disponível no lançamento ou depois.
Enquanto os campos não forem preenchidos, o PDF de venda **não** pode ser gerado com os marcadores visíveis (V.12).

## G2.2 AUD-01 (P1) — Passagens que dizem «não há áudio»
| Local | Original | Nova redação (italiano) |
|---|---|---|
| Orientamento, p.4 | «Senza audio, il libro fa solo la prima e ti allena a leggere. L'orecchio e il riscontro stanno fuori: la procedura è nel capitolo 3.» | «Il libro, con l'audio complementare su corgly.app, ti allena alla prima e ti aiuta con la seconda: senti le parole e i testi del libro. Produrre il suono e farti capire chiedono pratica e un riscontro esterno: la procedura è nel capitolo 3.» |
| Cap. 1, p.9 | «Non c'è audio. Ogni testo da leggere ha una trascrizione in lettere italiane.» | «I testi da leggere hanno un audio complementare su corgly.app ([ACCESSO_AUDIO]) e una trascrizione in lettere italiane.» (ajustar também PED-06) |
| Cap. 3, título de seção «Senza file audio» | — | «L'audio e le altre voci» |
| Cap. 3, p.22 | «Il libro non ha registrazioni. Non ci sono codici da inquadrare. La pronuncia, qui, non viene misurata. … Nessuna di queste letture è stata validata da una voce umana.» | «I testi e le parole segnati con ▶ hanno un audio complementare su corgly.app. L'audio ti fa sentire il suono; non misura la tua pronuncia. Capire la legenda, riconoscere il suono, produrlo e farti capire restano quattro capacità diverse.» A última frase («Nessuna… voce umana») só pode sair quando as gravações e as transcrições tiverem sido conferidas uma com a outra (AUD-04) |
| Cap. 3, passo 1 da procedura | «Cerca la parola detta da persone del Brasile: un dizionario con audio, o un video…» | «Ascolta la traccia su corgly.app. Poi cerca la stessa parola detta da altre persone del Brasile (un dizionario con audio, un video): più voci allenano l'orecchio meglio di una sola [F16].» Manter os passos 2–4 |
| Cap. 4, «Allenamento» | «ascolta le stesse parole dette da persone diverse» | acrescentar no início: «Ascolta prima la traccia ▶ della coppia, poi altre voci.» |
| Cap. 16, objetivo, «Prova finale» e Chiave 6 | «né la pronuncia, né la comprensione orale…»; «non c'è audio e non c'è un esaminatore»; «No. Non c'è audio e non c'è un esaminatore.» | A prova continua a **não** medir a pronúncia (não há examinador). Para a compreensão oral, decisão do autor: (a) manter fora da prova: «Non misura la pronuncia né la comprensione orale: è una prova scritta»; ou (b) acrescentar 1 item de escuta com uma faixa nova e chave. Sem decisão, aplique (a) |
| Cap. 16, «I venticinque minuti» | «dieci minuti per confrontare due voci e registrarti» | «dieci minuti: ascolta la traccia del capitolo, confrontala con un'altra voce e registrati» |
| Crediti | — | Acrescentar: «Audio complementare: corgly.app ([URL_AUDIO]). [VOCI_AUDIO].» Não afirme que as vozes são nativas sem confirmação |

Procure também, com busca textual, todas as ocorrências de «audio», «registrazion», «senza file», «non c'è audio» no livro inteiro e nos Allegati, e trate-as segundo esta tabela.

## G2.3 AUD-02 (P1) — Marcação das faixas no livro
- Defina um símbolo único (▶ ou um ícone de alto-falante vetorial, com `alt="audio"`) seguido de um ID estável: `▶ 03-01` = capítulo 3, faixa 1.
- Marque com ID: cada bloco de leitura (`>` com transcrição), cada par mínimo, cada linha «Si legge» das tabelas de pronúncia (agrupadas por tabela numa faixa só), cada diálogo, as frases prontas do Allegato D e os exercícios de leitura em voz alta.
- **Não** use QR codes, salvo pedido do autor. Se usar, cada QR deve apontar para `[URL_AUDIO]` e ser testado.
- O link `corgly.app` no PDF deve ser clicável e testado em T4 (sem garantir que o conteúdo exista: registre o status).

## G2.4 AUD-03 (P1) — Roteiro de gravação
Gere `COPIONE_AUDIO.md` com uma linha por faixa: ID | capítulo/página | texto português exato (após todas as correções) | transcrição do livro | indicações (velocidade lenta + natural; pausas entre os pares mínimos; para o *s* em coda e o *t/d*, qual variante gravar). O roteiro deve usar o **mesmo modelo de pronúncia** do livro (G.3, PR-11, PR-12) ou registrar onde a voz vai diferir.

## G2.5 AUD-04 (P1) — Áudio e transcrição devem coincidir
Depois da gravação: conferir cada faixa com a transcrição correspondente. Onde não coincidirem, ou se ajusta a transcrição, ou se acrescenta uma nota regional («nella traccia senti la variante di Rio»). O áudio de falantes nativos **ajuda** a resolver P0-01, mas não substitui a revisão de texto e de naturalidade (U.6). Não declare essa conferência feita se as faixas ainda não existirem.

## G2.6 AUD-05 (P2) — Allegato «Audio»
Acrescentar aos Allegati uma seção curta «Audio complementare»: onde está (`[URL_AUDIO]`), como acessar (`[ACCESSO_AUDIO]`), como ler os IDs e a lista de faixas por capítulo (gerada a partir do `COPIONE_AUDIO.md`). Atualizar o Allegato E («Dove sono le chiavi») se fizer sentido, o índice e os marcadores.

## G2.7 Efeitos no plano (cap. 16)
Na proposta PL-01, as semanas de pronúncia (2, 4, 5) e de diálogo (11, 12) passam a incluir a escuta das faixas do capítulo. O critério «Continui se» pode incluir «distingui *mão* e *mau* nella traccia ▶ 04-xx». Não acrescente semanas.

---

# PARTE H — REVISÃO DOS FALSOS AMIGOS

**FA-01 (P1)** — *câmera*: PB-08. **FA-02 (P1)** — *estância*: PB-09. **FA-03 (P0)** — *logo*: P0-05.2. **FA-04 (P2)** — *pasta*/*massa*: PB-11. **FA-05 (P2)** — *cômodo*: PB-10.

**FA-06 (P2) — *cognato*: baixa utilidade e confusão.** Cap. 2 (p.11, «Un avviso sul nome…»), cap. 7 (tabela «Al lavoro e a scuola») e Allegato B n.º 29. Nenhum aprendiz encontrará *cognato* em PB fora da linguística, e o próprio cap. 2 usa «cognati» como termo técnico italiano. → Remova a linha do cap. 7 e do Allegato B (renumere 1–41) e reduza o aviso do cap. 2 a: «(In linguistica si chiamano *cognati*; il parente, in portoghese, è *cunhado*.)» Atualize a contagem «42» onde aparecer.

**FA-07 (P2) — Categoria errada para *máquina*.** Cap. 2, «Quattro tipi»: *Máquina* está como «Registro o contesto», mas é um falso amigo **parcial** (o italiano *macchina* tem dois sentidos; o português, um). → Mova *máquina* para «Parziale» e reescreva o 4.º tipo com exemplo real de registro, retomado no cap. 7: «**Registro.** La parola esiste anche nel senso italiano, ma solo in un registro alto: *acordar* per «mettersi d'accordo», *assistir* per «assistere qualcuno». Nel parlato, il senso normale è un altro.»

**FA-08 (P1) — Sistema «†».** Há 134 adagas. Elas aparecem até em equivalentes básicos (*manteiga*, *carro*, *jantar*, *quente*) e até no sentido **italiano** de *figa* («parola volgare †», cap. 7 e Allegato B n.º 24). Para o leitor pagante, «senza una fonte» comunica insegurança, não rigor. → (1) Confira cada equivalente marcado num dicionário de PB (Aulete, já usado; ou Houaiss/Michaelis) e, se confirmado, troque † pela fonte (nova entrada na Scheda) ou deixe sem marca, registrando o dicionário consultado em `research.md`. (2) Remova † dos sentidos italianos óbvios. (3) Mantenha † só onde a escolha for de fato editorial, e explique o símbolo **uma vez** (cap. 2), não em cada nota. (4) Não marque como verificado o que não foi verificado: o que ficar pendente vai para U.6.

**FA-09 (P2) — Allegato B difícil de consultar.** A ordem atual não é alfabética nem por capítulo. → Ordene alfabeticamente pela «Parola italiana» e acrescente uma coluna «Si legge» com a transcrição da forma portuguesa (convenção PR-01). Sincronize **cada célula** com os capítulos 2 e 7 após as correções (T2).

**FA-10 (P2) — *Mandou bem* sem rótulo de registro.** Cap. 7 e Allegato B n.º 18: marcar «(informale)».

**FA-11 (P3) — *gaveta*.** O sentido italiano mais frequente de «gavetta» é a expressão «fare la gavetta» (começar de baixo). Opcional: mencioná-lo na coluna «Senso che le dai».

**FA-12 (P3) — *presunto* e *Câmara*:** PB-17 e PB-08.

**Seleção lexical:** a lista é adequada ao cotidiano e não precisa crescer. A única lacuna relevante é *cômodo* (FA-05).

---

# PARTE I — REVISÃO PEDAGÓGICA

**PED-01 (P1) — O presente chega tarde demais para o público declarado.** O livro se dirige também a quem «non ha studiato portoghese», mas o presente, as perguntas, os artigos e as contrações só aparecem na p.51 (Fondamenti, após o cap. 7), e o plano os coloca na **semana 7**, junto com o cap. 8. Os capítulos 3 e 7 já usam verbos no presente e contrações. **Intervenção mínima recomendada:** mover o módulo Fondamenti para **depois do capítulo 3** (antes do cap. 4) e redistribuir o plano (PL-01). Atualize as referências cruzadas:
- Orientamento: «il modulo Fondamenti, dopo il capitolo 7» → «dopo il capitolo 3»;
- cap. 3: «il presente minimo sta nei Fondamenti, dopo il capitolo 7» → «subito dopo questo capitolo»;
- cap. 7: «La tabella intera sta nei Fondamenti, subito dopo questo capitolo» → «nei Fondamenti, dopo il capitolo 3»;
- cap. 8: «Il presente di *pedir*, *ir* e *querer* sta nei Fondamenti, subito prima di questo capitolo» → «sta nei Fondamenti, dopo il capitolo 3»;
- Allegato C e E; índice; marcadores; plano.

*Se o autor recusar a mudança física:* mantenha a posição, mas programe o Fondamenti nas semanas 3–4 do plano e explique isso no Orientamento.

**PED-02 (P1) — Formas usadas e nunca ensinadas.**
- O cap. 8 afirma que o presente de *pedir* está nos Fondamenti — **não está**. Também faltam *vir*, *trazer* (irregulares) e *ver*/*dizer*, usados nos cap. 8, 12 e 14. → Acrescentar à tabela «Verbi frequenti» dos Fondamenti: *pedir* (peço / pede), *vir* (venho / vem), *trazer* (trago / traz), *ver* (vejo / vê), *dizer* (digo / diz), com frase e transcrição.
- O cap. 10 promete «racconti che cosa hai fatto ieri», mas só ensina *falei/comi/parti/fui*; *fiz* (fazer) não aparece, e *vi* (ver) é usado nos cap. 12 e 14 sem ser ensinado. → Acrescentar ao cap. 10 uma tabela compacta «Passati irregolari da riconoscere»: *fazer* fiz/fez · *ter* tive/teve · *estar* estive/esteve · *ver* vi/viu · *vir* vim/veio · *dizer* disse/disse · *poder* pude/pôde · *querer* quis/quis · *trazer* trouxe/trouxe; e a 3.ª pessoa regular: *falou*, *comeu*, *partiu* (necessária para *chegou* e *ficou*, já usados).
- **Imperativo** usado sem explicação (*me diz*, *me liga*, *traz*, *fecha*, *me avisa*). → Nota de três linhas nos Fondamenti: «Nel parlato l'imperativo con *você* usa spesso la forma di *ele* al presente: *Fala!*, *Me liga!*, *Traz o livro!*. Nello scritto sorvegliato: *Fale*, *Me ligue*, *Traga*.»
- **Possessivos com interferência real** (*sua casa* = «casa tua», cap. 8; italiano *suo* = dele/dela). → Nota nos Fondamenti: «*Seu*/*sua*, nel parlato brasiliano, è di solito «tuo/tua» (di *você*). Per «suo/sua» di lui o di lei si usa *dele*/*dela* dopo il nome: *a casa dela*, «casa sua (di lei)».»
- *(Todas essas formas novas entram no pacote U.6.)*

**PED-03 (P1) — Posicionamento para principiantes absolutos.** O livro não ensina números, horas, dias, família ou vocabulário básico, e só conjuga *eu/você*. Isso é coerente com o «percorso selettivo», mas deve ser dito antes da compra/uso. → Orientamento, após a lista de objetivos: «Se parti da zero, usa questo libro accanto a un corso generale o a un'app: qui trovi i punti in cui l'italiano ti inganna, non tutto il vocabolario di base (numeri, ore, famiglia…).»

**PED-04 (P1) — Promessa «presentarti e dire dati semplici su di te» sem produção correspondente.** → Acrescentar aos Fondamenti um exercício de produção: «Presentati in tre frasi: nome, città, lavoro. Modello: *Meu nome é Ana. Eu moro em São Paulo. Sou professora.*»

**PED-05 (P1) — A regra contrastiva de *ir/vir* e *levar/trazer* em direção ao interlocutor não é explicitada.** O ponto em que o italiano realmente engana (*vengo da te*, *ti porto*) aparece só como glosa. → Cap. 8, após o bloco B: «Una differenza con l'italiano: in italiano «vengo» e «ti porto» vanno anche verso la persona con cui parli. In portoghese no: verso di lei usi *ir* e *levar*. *Já vou!* è «Arrivo!». *Vou levar o livro para você* è «Ti porto il libro».» Inclua um item nos exercícios.

**PED-06 (P2) — «Ogni testo da leggere ha una trascrizione» (cap. 1) é falso para os Fondamenti.** → Acrescente transcrições às frases da tabela «Verbi frequenti» e às perguntas, ou mude a frase do cap. 1 para «Ogni testo di lettura ha una trascrizione».

**PED-07 (P2) — Objetivos × exercícios.** Cap. 8: o objetivo promete «cinque situazioni nuove» para *pedir/perguntar*; há 3 itens, nenhum novo → ver EX-05. Cap. 10: «racconti che cosa hai fatto ieri» → ver PED-02 e EX-07. Cap. 14: o objetivo depende de PB-14.

**PED-08 (P2) — Redundância de *burro*.** O mesmo item (*burro* × *manteiga*) é cobrado no Diagnóstico 1, Cap. 2 ex. 3 e ex. 7, Verifica sett. 4 n.º 1 e Prova finale n.º 1. → Mantenha no Diagnóstico e no cap. 2 (só um dos dois exercícios) e troque os demais por outras armadilhas (*cena/jantar*, *negócio/loja*, *sair/subir*).

**PED-09 (P2) — Produção e revisão cumulativa.** Os exercícios são majoritariamente de reconhecimento e recordação. Sem aumentar o volume, **substitua** itens metacognitivos ou redundantes por produção orientada:
- cap. 13, ex. 1 (decorar o percentual 83,5% do estudo — memorizar dados do estudo não é saber português) → «Parli con la nonna di un'amica brasiliana, poi con un collega. Quale trattamento scegli con ciascuno, e perché?»;
- cap. 9: um item novo de escolha em contexto («Sei in albergo da tre giorni. *Estou*, *sou* o *fico*?»);
- cap. 15, ex. 5: já é produção (manter).
- Ver também EX-05 e EX-07.

**PED-10 (P1) — Atribuição excessiva à fonte [F46].** Cap. 11, p.72: «uno studio sull'insegnamento del portoghese in Italia **le** cita tra le difficoltà» (= as duas formas). Segundo `research.md`, [F46] cita só o **futuro do subjuntivo**. → «uno studio sull'insegnamento del portoghese in Italia cita il futuro del congiuntivo tra le difficoltà di chi parte da questa lingua [F46]. Nessuna delle due forme esiste in italiano [F33][F35].»

**PED-11 (P2) — Diagramas e legendas que contradizem o texto:** ver PARTE N (DG-06, DG-09, DG-11).

**Progressão (o que manter):** a sequência pronúncia → léxico → verbos-armadilha → ser/estar/ficar → passado → subjuntivo futuro (aprofundamento opcional) → ne/ci → tratamento → registro → cortesia é adequada. O cap. 11 está corretamente marcado como aprofundamento. Não reorganize além de PED-01.

---

# PARTE J — REVISÃO DOS EXERCÍCIOS

| ID | Prior. | Local | Problema | Correção |
|---|---|---|---|---|
| EX-01 | P0 | Cap. 2, ex. 8 | *delicioso* para filme | P0-05.1 |
| EX-02 | P0 | Cap. 15, ex. 6 | Contraste falso *logo*/*já* | P0-05.2 |
| EX-03 | P1 | Verifica sett. 4, n.º 3 («Come si legge *leite*, per intero?») | Cobra conteúdo do cap. 5, que no plano é da semana 5 | Trocar por «Come si legge *filho*?» (resposta: fìgliu) ou realinhar ao novo plano (PL-01) |
| EX-04 | P1 | Verifica sett. 4, n.º 5 («Quale variante insegna il libro?») | Pergunta sobre o método, não sobre português | Trocar por «*Cena* o *jantar*, per il pasto della sera?» |
| EX-05 | P1 | Cap. 8 | Objetivo: «cinque situazioni nuove»; exercícios: 3 itens repetidos | Substituir os exercícios 1–3 por cinco situações novas, curtas (ex.: «Vuoi sapere a che ora apre il museo», «Vuoi il conto al ristorante», «Vuoi un favore da un collega», «Chiedi a un passante se c'è una farmacia», «Chiedi il menù»), com chave; mais 1 item de PED-05 |
| EX-06 | P1 | Cap. 13, ex. 1 | Memorização de percentual do estudo | PED-09 |
| EX-07 | P1 | Cap. 10 | Não há produção com irregulares | Acrescentar 1 item: «Scrivi tre frasi su ieri con *fiz*, *fui* e un verbo regolare», com chave-modelo |
| EX-08 | P2 | Cap. 2, ex. 3 e 7 | Duplicados (*burro*) | PED-08 |
| EX-09 | P2 | Cap. 12, ex. 2 | Enunciado | IT-19 |
| EX-10 | P2 | Cap. 11, ex. 2 | Enunciado | IT-18 |
| EX-11 | P2 | Cap. 1 (5 itens) | Todos metacognitivos | Manter (capítulo de orientação), sem acrescentar |
| EX-12 | P1 | Prova finale, n.º 4 («Un amico ti scrive. Poi scrivi tu una riga a un collega di lavoro, per sapere dove si trova. Due registri.») | Enunciado ambíguo (o que o amigo escreve?) | «Chiedi un file: prima a un amico, in un messaggio; poi a un collega, in una mail di lavoro. Due registri.» Chave: «All'amico: *Me manda o arquivo?* Al collega: *Será que você tem como me enviar o arquivo?* o *Você pode me enviar o arquivo, por favor?*» |
| EX-13 | P2 | Prova finale, n.º 5 | A chave-modelo é uma lista de frases soltas, sem convite a recusar | Chave-modelo coerente (proposta): «*Com licença, onde fica a farmácia?* … *Oi, Ana, tudo bem? Ontem eu trabalhei muito. Amanhã vou ao mercado.* — *Vamos jantar hoje?* — *Hoje não vou poder.*» |
| EX-14 | P2 | Diagnóstico | Ok; ajustar só IT-09 | — |

---

# PARTE K — REVISÃO DOS GABARITOS

**GAB-01 (P1) — Respostas legítimas rejeitadas.**
- Verifica sett. 8, n.º 2 («Il bagno «si trova». *Onde fica* o *onde está*?»; chave: *Onde fica o banheiro?*) → reformular: «Chiedi dov'è il bagno. Quale verbo è la scelta più sicura per un luogo fisso?» Chave: «*Onde fica o banheiro?* Nel parlato senti anche *Onde é o banheiro?*, e *Onde está o banheiro?* è corretto.»
- Cap. 9, Chiave 4 → mesma nota.
- Cap. 15, Chiave 2 (só *Queria um cafezinho…*) → «*Queria um café, por favor.* oppure *Queria um cafezinho, por favor.*»
- Cap. 14, Chiave 4 (só *Cê tá aí*) → «*Cê tá aí.* Anche *Você tá aí.*»
- Cap. 12, Chiave 5 → acrescentar: «Anche *Quero água* è corretto, ma è meno cortese.»

**GAB-02 (P1) — Chaves dependentes de outras correções:** Chiave 2.8 (P0-05.1); 15.6 (P0-05.2); 5.4 (P0-04c); 3.1 e 3.2 (PR-02); 7.7 (PB-03); 10.8 (TR-07); chave da diagnose n.º 3 (IT-09); chave da prova n.º 4 e n.º 5 (EX-12, EX-13); Verifica sett. 4 n.º 3 e 5 (EX-03, EX-04).

**GAB-03 (P1) — Allegato C contradiz o cap. 8.** «*pedir* chiede una cosa. *Perguntar* chiede un'informazione.» O cap. 8 ensina que *pedir uma informação* é legítimo e que *perguntar* é «fare una domanda». → «*pedir* chiede una cosa, un favore o un'informazione. *Perguntar* fa una domanda. Capitolo 8.»

**GAB-04 (P2) — Padrão de «risposta-modello».** Onde houver mais de uma resposta legítima, a chave deve dizer «Risposta-modello» e citar ao menos uma alternativa aceitável (padrão já usado no cap. 10, Chiave 7 — estenda-o).

---

# PARTE L — REVISÃO DO PLANO DE ESTUDOS (CAP. 16)

**PL-01 (P1) — Redistribuição.** Problemas: semana 7 sobrecarregada (Fondamenti + cap. 8; o próprio texto reconhece); semana 12 com cap. 14 + 15 + revisão em bloco + prova; verificação da semana 4 cobrando o cap. 5; capítulos 4 e 5 (nasais, t/d) **nunca revisados** na coluna «Ripresa»; revisão do cap. 1 (metacognitivo) na semana 3. Proposta compatível com PED-01 (no máximo duas unidades novas por semana; cada verificação cobra só o que já foi visto):

| Sett. | Nuovo | Ripasso |
|---|---|---|
| 1 | Orientamento, diagnosi, cap. 1, cap. 2 | — |
| 2 | Cap. 3 | cap. 2 |
| 3 | Fondamenti | cap. 3 |
| 4 | Cap. 4 + verifica 1 (cap. 2, 3, Fondamenti, 4) | Fondamenti |
| 5 | Cap. 5 e 6 | cap. 4 |
| 6 | Cap. 7 a gruppi | cap. 5 |
| 7 | Cap. 8 | cap. 6 + cap. 2 |
| 8 | Cap. 9 + verifica 2 (cap. 5–9) | cap. 7 |
| 9 | Cap. 10 | cap. 8 |
| 10 | Cap. 11 (contrasto obbligatorio) e cap. 12 | cap. 9 |
| 11 | Cap. 13 e 14 | cap. 10 |
| 12 | Cap. 15, ripasso in blocco dei falsi amici, prova finale | cap. 2 e 7 in blocco |

Atualize: tabela do plano, colunas «Produzione» e «Continui se», as duas verificações (renomeie «Verifica 1/2» ou ajuste os números das semanas), o texto «Settimane di pronuncia, 3, 4 e 5…», os parágrafos sobre as semanas 7, 10 e 12, a chave da prova e o infográfico DG-13.

**PL-02 (P2) — Tabela das flashcards.** A coluna «Ripresa» mostra o **intervalo** (1, 3, 8, 21), não o número da revisão → renomear «Dopo (giorni)».

**PL-03 (P2) — Resultados prometidos.** Manter o texto atual, que não promete nível. Não acrescentar estimativas de horas nem de nível.

**PL-04 (P3) — Plano de manutenção.** O texto do cap. 16 e o Allegato G repetem o mesmo conteúdo; o Allegato G pode virar só uma remissão de duas linhas.

---

# PARTE M — REDESIGN DAS ILUSTRAÇÕES

Inventário (17 ilustrações «soft 3D» de vocabulário + capa):
- **p.13 (cap. 2):** burro, manteiga, caldo, cena, jantar, loja, carro. **p.42 (cap. 7):** copo, taça, prato, gramado, presunto, macarrão, pasta. **p.44:** calça, meia, prego.

**IL-01 (P1) — *gramado* irreconhecível.** O retângulo verde liso (p.42) parece esponja ou azulejo. → Refazer: pedaço de gramado com folhas de grama visíveis, de preferência com um elemento de escala (uma flor, uma pedrinha); mesmo estilo soft 3D, mesmo fundo e enquadramento das demais.

**IL-02 (P2) — Linhas órfãs nas grades.** As grades de 7 imagens em 3 colunas deixam uma imagem sozinha (p.13 *carro*, p.42 *pasta*). → Use 4 + 3 (4 colunas) ou ajuste o grid para a última linha ficar centralizada.

**IL-03 (P3) — Ajustes semânticos menores.** *copo*: líquido turquesa ambíguo → água transparente ou suco. *taça*: vidro rosa fosco com aspecto de plástico → cálice transparente. *jantar*: sem pista de «sera» → acrescentar uma vela ou janela escura. *caldo*: parece minestrone → caldo mais límpido. Manter estilo, luz e paleta do conjunto.

**IL-04 (P2) — Capa.** Ilustração agradável, mas: (a) o cenário (roupa estendida na sacada, toldo listrado) remete à Itália, sem nenhum sinal do Brasil; (b) a faixa escura inferior (≈15% da altura) fica vazia, só com o nome do autor; (c) o subtítulo fica ilegível em miniatura; (d) o sobretítulo «PER CHI PARLA ITALIANO» repete «per italofoni». → Brief para nova versão ou ajuste: manter a cena de conversa e o estilo pictórico; acrescentar um ou dois sinais brasileiros não estereotipados (calçada de pedra portuguesa em ondas, vegetação tropical, um *copo americano* de café); subir a ilustração ou ampliar o título para ocupar a faixa vazia; subtítulo com corpo mínimo legível em 160 px de largura; remover ou trocar o sobretítulo (ex.: «Corso contrastivo per italofoni»). Corrigir o subtítulo (P0-07). Resolução: ver TEC-05.

**IL-05 (P3) — Coerência de estilos.** Capa pictórica + ícones soft 3D + infográficos «cartões». A coexistência é aceitável se os infográficos forem redesenhados (PARTE N) com a mesma paleta e tipografia do miolo.

**IL-06 (P1) — Texto alternativo.** Os `alt` existentes nos `.md` («Un asino», «Una formina di burro»…) se perdem num PDF sem tags. Mantenha-os e acrescente `alt` a todas as ilustrações e infográficos (TEC-03). Para os infográficos, o `alt` deve conter a informação, não a aparência.

---

# PARTE N — REDESIGN DOS DIAGRAMAS (15 infográficos raster)

Problema transversal (**DG-00, P1**): os 15 infográficos são PNG 1600×900 com o texto embutido na imagem. Os rótulos ficam com cerca de 5–6 pt efetivos (ilegíveis em tela pequena), não podem ser buscados nem lidos por leitor de tela, e seis deles só repetem a tabela vizinha. O traço laranja decorativo no canto não significa nada. → Refazer **em vetor** (SVG ou HTML/CSS no próprio template), com texto vivo de no mínimo 8 pt, a paleta do miolo e o mesmo grid. Remover os que não acrescentam informação.

| ID | Pág. | Conteúdo atual | Diagnóstico | Ação |
|---|---|---|---|---|
| DG-01 | 8 | Cartões «0,80 — somiglianza non è facilità» / «brasiliano — la variante di questo libro» | Decorativo | **Remover** |
| DG-02 | 12 | 6 cartões (esquisito/strano…) | 3.ª representação das mesmas palavras (cartões, ilustrações p.13, tabela p.14) | **Remover**, ou fundir com a grade da p.13 |
| DG-03 | 20 | não/filho/chave → nàu'/fìglio/sciàvi; legenda «La lettura è di questo libro…» | Repete a tabela; *fìglio* errado | Remover, ou manter com a nova convenção e a legenda «Scritto → letto: tre trappole del capitolo» |
| DG-04 | 26 | Cartões mão/mau/lã/lá | Não mostra o que é nasalidade | **Substituir** por esquema de perfil da cabeça, simplificado: dois painéis, «*lá* — aria solo dalla bocca» (véu palatino levantado, uma seta pela boca) × «*lã* — aria da bocca e naso» (véu abaixado, duas setas). Rótulos «orale» e «nasale», transcrições na convenção PR-01 |
| DG-05 | 31 | Barras *lei-te* / *Bra-sil* | **Erro (P0-03):** *Bra* como tônica | Corrigir as alturas (*sil* alta); acrescentar *ca-sa* (cà-za); legenda: «Il blocco alto è la sillaba forte: *lèici*, *càza*, *brazìu*.» |
| DG-06 | 36 | Cartões rua/Brasil/casa + «carro càhu ≠ caro càru» | Resumo aceitável; *braziu* sem acento | Manter como resumo vetorial; corrigir *brazìu*; legenda: «Tre abitudini da cambiare: *r* in gola, *l* finale che diventa *u*, *s* sonora tra vocali.» |
| DG-07 | 44 | Ícones copo/taça | Duplica a p.42 | **Remover** |
| DG-08 | 57 | Cartões Ana/Bruno | Não mostra o espaço | **Substituir** por mapa: dois lugares (casa de Ana à esquerda, escritório de Bruno à direita), o livro no escritório, uma seta escritório → casa. Balões: Ana «*Traz o livro!*» (seta chegando a ela, rótulo «verso chi parla») e Bruno «*Vou levar o livro.*» (seta saindo dele, rótulo «via da chi parla»). Segundo painel menor: Ana «*Você vem?*» — Bruno «*Vou!*» (it.: «Vengo!») |
| DG-09 | 61 | 3 cartões ser/estar/ficar; legenda «Non è permanente contro temporaneo» | A legenda contradiz o texto («un primo appoggio, non una legge»); *ficar* aparece só como «luogo» | **Substituir** por árvore de decisão com as três perguntas do capítulo: «Che cos'è / com'è fatto?» → *ser* · «Com'è / dov'è adesso?» → *estar* · «Dove si trova un luogo fisso? / È cambiato? / Resta?» → *ficar* (três ramos). Legenda: «Scegli il verbo dalla domanda, non da «permanente/temporaneo».» |
| DG-10 | 67 | Linha do tempo com três pontos iguais | **Enganoso:** o hábito antigo (*morava*) fica depois de «ontem»; hábito e ação em curso aparecem como pontos | **Substituir:** linha do tempo com marca «adesso». *Ontem trabalhei* = ponto ontem; *Quando era criança, morava…* = barra longa no passado distante; *Estava estudando quando ele chegou* = barra com um ponto que a interrompe; *Tenho falado* = série de pequenos traços até «adesso»; *Estou estudando* = barra que atravessa «adesso». Legenda: «Punto = fatto chiuso. Barra = sfondo, abitudine o azione in corso.» |
| DG-11 | 73 | Cartões «Quando você vem?» / «Se eu puder, vou.» | Fraco | **Substituir** por quadro 2×2: linhas *se* / *quando*; colunas «abituale o già vero → presente» / «futuro ed eventuale → congiuntivo futuro», com os exemplos do capítulo; nota à parte: «Domanda diretta: *Quando você vem?*» |
| DG-12 | 79 | Cartões IT/PT; legenda «Ne e ci non si traducono. Resta il numero, o lá.» | Útil; legenda simplifica demais | Manter (vetorial); legenda: «*Ne* e *ci* non hanno un pronome corrispondente: resta il numero, o *lá*, o niente.» |
| DG-13 | 85 | «Você quer? / O senhor quer? / A gente vai.» + «sceglie la scena, non l'età» | **Erro conceitual:** mistura tratamento com *a gente* (1.ª pessoa plural), que o capítulo manda não misturar; legenda sem sentido (IT-05) | **Substituir** por eixo horizontal «vicinanza ↔ distanza»: *você* (colega, amigo) … *o senhor / a senhora* (pessoa mais velha, distância), com ícones de cena. *A gente* sai do diagrama. Legenda IT-05 |
| DG-14 | 91 | Três registros | Duplica a tabela da p.92 | Remover, ou manter com rótulos de PB-14 |
| DG-15 | 98 | Cartões de funções | Duplica a tabela da p.99 | **Remover** |
| DG-16 | 105 | 12 círculos com ponto verde em quase todas as semanas | Não transmite informação | **Substituir** por matriz semanas (colunas 1–12) × unidades (linhas): célula cheia = «nuovo», contorno = «ripasso», estrela = verifica/prova, conforme PL-01 |

Critério de aceite: «Se a legenda fosse removida, o estudante entenderia o que está sendo comparado?» Sim para todos os diagramas mantidos.

---

# PARTE O — REFINAMENTO VISUAL

**VIS-01 (P2) — Hierarquia das caixas.** Renomear «TIENI» (IT-10). Manter as cores das caixas (bege para objetivo, verde-claro para «Da ricordare», amarelo-claro para «Attività», azul-claro para «Risposte»), que funcionam.

**VIS-02 (P3) — Código de cor das tabelas.** O cabeçalho rosa (léxico), azul (pronúncia) e verde (gramática) não é aplicado com coerência: a tabela de vogais finais do cap. 5 (pronúncia, p.31) e a do cap. 5 p.33 são verdes. → Uma cor por seção: pronúncia = azul, léxico = rosa, gramática/falado = verde.

**VIS-03 (P1) — Transcrições visualmente distintas.** Com PR-00, aplique às transcrições um estilo próprio e constante (ex.: Source Sans 3 itálico na cor azul-petróleo), diferente do itálico em EB Garamond usado para as palavras portuguesas. O leitor deve distinguir à primeira vista «palavra portuguesa» × «leitura».

**VIS-04 (P2) — Corpo do texto em tela.** EB Garamond 10,5 pt numa página de 140 mm é aceitável no impresso, mas pequeno em tablet ou celular. Não reduza nenhum corpo. Se o PDF for vendido sobretudo para tela, considere 11 pt no texto e 9,5 pt nas tabelas; reavalie a paginação depois.

**VIS-05 (P3) — Justificação.** Há linhas com espaçamento excessivo («Non  ti  promette…», p.9; p.35). Ative a hifenização italiana (já parcialmente ativa) e `text-wrap: pretty`, se o motor suportar, ou ajuste `word-spacing`.

**VIS-06 (P2) — Índice.** Acrescentar as subseções dos Allegati (A–G) e os títulos atualizados (IT-16).

**VIS-07 (P3) — Marcadores do PDF.** Os títulos ficam concatenados («Capitolo 01 · La scelta Perché il portoghese…»). → Gerar marcadores como «1. Perché il portoghese brasiliano e non quello europeo» (usar `bookmark-label` no CSS).

---

# PARTE P — DIAGRAMAÇÃO PÁGINA POR PÁGINA

| ID | Pág. | Problema | Correção |
|---|---|---|---|
| LAY-01 | 1 | Faixa inferior vazia; subtítulo pequeno | IL-04 |
| LAY-02 | 5–6 | Caixa «Diagnosi» quebrada depois do item 1 | `break-inside: avoid` na lista ou forçar o início da caixa na p.6 |
| LAY-03 | 12–14 | Tripla redundância (cartões, ilustrações, tabela) | DG-02 |
| LAY-04 | 13, 42 | Imagem órfã na última linha | IL-02 |
| LAY-05 | 17–18 | Tabela da legenda (4 linhas) partida 2 + 2 | Manter junta (`break-inside: avoid` em tabelas com ≤ 8 linhas) |
| LAY-06 | 20–21 | Tabela de letras partida 8 + 2 | Idem, ou permitir a quebra com cabeçalho repetido só se tiver mais de 8 linhas |
| LAY-07 | 25–26 | Tabela das nasais partida 4 + 3 | Manter junta |
| LAY-08 | 29, 39, 65, 89 | Páginas quase vazias (1–2 linhas de chave + notas) | Ver LAY-13 |
| LAY-09 | 33–34, 58–59 | Caixa de exercícios quebrada com 1–2 itens na página anterior | Evitar quebra nos 3 primeiros itens (`orphans`/`widows` ≥ 3; caixa com `break-inside: avoid` quando tiver ≤ 8 itens) |
| LAY-10 | 44 | Infográfico duplicado | DG-07 |
| LAY-11 | 53–54 | Tabela de contrações (6 linhas) partida 3 + 3 | Manter junta |
| LAY-12 | 72–73, **73–74**, 75–76 | Tabelas curtas partidas; a de conjugação de *falar/ir* (4 linhas) fica 2 + 2 (**P1**: separa *eu/você* de *nós/vocês*) | Manter juntas |
| LAY-13 | 50, 83, 96, 103, 114 (+ 29, 39, 65, 89) | Páginas só com «Note e fonti» ou quase vazias: 9 no total | Remover regras de quebra forçada antes de «Note e fonti»/«Chiave»; bloco de notas compacto (9 pt, sem margem superior grande). Meta: nenhuma página com menos de 25% de ocupação, salvo aberturas e fins deliberados de seção |
| LAY-14 | 107–108 | Tabela do plano partida (aceitável, cabeçalho repetido) | Manter; refazer após PL-01 |
| LAY-15 | 115–116 | Tabela da legenda com 1 linha órfã na p.116 | Manter junta |
| LAY-16 | 121–122 | Ordem dos Allegati: A, B, C, D, E, **G**, F | Reordenar para A–G em sequência, ou renomear G → F e F → G (a Scheda delle fonti por último) |
| LAY-17 | Infográficos | Rótulos de 5–6 pt | DG-00 |

Após todas as mudanças, a contagem de páginas deve **cair** (meta: −6 a −10 páginas) sem reduzir o corpo de texto.

---

# PARTE Q — REVISÃO BIBLIOGRÁFICA

**BIB-01 (P1) — 25 fontes listadas e nunca citadas.** A Scheda diz «Ogni marchio [Fnn] del libro punta a una riga di questa scheda», mas lista F13, F14, F15, F18, F21, F30, F44, F47, F49, F52, F53, F54, F55, F56, F57, F69, F70, F73, F74, F75, F76, F78, F79, F81, F82, que nenhum capítulo cita. Algumas são pesquisa de mercado ou dados pessoais inadequados a um livro para o leitor (F52: preço do Assimil; F53: preços do Instituto Guimarães Rosa de Roma; F55: currículo pessoal). → **Remova-as da Scheda impressa** (mantenha em `research.md`, marcadas «non citata nel libro»). Não renumere as fontes citadas (evita regressões); explique numa linha que a numeração tem lacunas.

**BIB-02 (P1) — Links quebrados.** Três URLs da Treccani estão truncadas no apóstrofo e não funcionam: F33, F35, F38 (o destino gravado é `https://www.treccani.it/enciclopedia/congiuntivo_(Enciclopedia-dell`). → No HTML, codifique o apóstrofo como `%27` (`…_(Enciclopedia-dell%27Italiano)/`) e teste (T4).

**BIB-03 (P1) — F61 aponta para um domínio de teste.** `test-ojs-unimi-it.archicoop.it`. → Localize o artigo «Transfer pragmatico e allocutivi in italiano: apprendenti brasiliani e parlanti nativi a confronto» no site oficial da revista *Italiano LinguaDue* (Università degli Studi di Milano) e substitua o link **somente se o encontrar e confirmar**. Se não encontrar, registre em `PENDENZE.md`.

**BIB-04 (P1) — Verificar a interpretação de F61 (cap. 13).** O título indica um estudo com **aprendizes brasileiros de italiano**. É preciso confirmar se os percentuais (83,5% *a senhora* com a avó; 98,1% e 3,8% para professores; 0% *Lei* com a avó) descrevem o uso em **português** ou a produção dos aprendizes em **italiano**. Se for o segundo caso, reescreva: «Uno studio su apprendenti brasiliani di italiano e parlanti italiani mostra…» e não apresente os números como descrição do PB.

**BIB-05 (P1) — F59 (cap. 15).** «Una giustificazione non vera compare nel 49,81%…»: confira se o estudo classifica a justificativa como «falsa/não verdadeira» ou só como «justificativa/desculpa». Na dúvida: «una giustificazione (una scusa)». Confira também 58,95/52,22; 23,64/27,96; 74,58/61,25; 3,33/0 (F59, F60).

**BIB-06 (P2) — Verificações pendentes.** Confira no original: F19 (valor 0,80 IT-PT e a ressalva sobre o que mede); F41 (distribuição regional de *tu*; «tranne gran parte della Bahia»); F63 (intervalos ~3, 8, 12, 27 para 7, 35, 70, 350 dias); F65 (*g* = 0,50 e 0,73); F67 (*g* = 0,42; listas de palavras melhores em bloco); F46 (PED-10). Registre o resultado de cada uma em `research.md` («verificata il …» ou «non verificabile»).

**BIB-07 (P2) — Dependência de Wikipedia.** 24 das 55 fontes citadas são Wikipedia/Wiktionary, inclusive para afirmações centrais de fonética e gramática (F1, F2, F4, F8, F34, F41, F42, F43). A própria Scheda admite que «Wikipedia, qui, orienta». → Para as afirmações centrais (vogais átonas finais, palatalização, *l* em coda, *r*, *s* em coda, *ser/estar/ficar*, próclise, *você/tu/a gente*, objeto nulo), acrescente ao menos uma referência de autoridade **depois de confirmar os dados bibliográficos**. Candidatas a verificar (não cite sem conferir autor, título, editora e ano): Barbosa & Albano, «Brazilian Portuguese», *Journal of the International Phonetic Association* (2004); Cristófaro Silva, *Fonética e fonologia do português* (Contexto); Castilho, *Nova gramática do português brasileiro* (Contexto); Bagno, *Gramática pedagógica do português brasileiro* (Parábola); Perini, *Gramática do português brasileiro* (Parábola); para o italiano, Canepari, *DiPI*, e o *Vocabolario Treccani* (já usado).

**BIB-08 (P2) — F80 (TIM Brasil).** Exemplo fraco e datado (dados de 2017 na fonte). → Remover a frase «Un caso concreto: TIM Brasil fa parte del gruppo TIM [F80].» ou trocar por um exemplo atual, só se verificado.

**BIB-09 (P2) — «Note e fonti» autorreferentes.** Quase todo capítulo repete «Le frasi e le trascrizioni sono di questo libro. Le trascrizioni seguono la legenda del capitolo 3.» → Diga isso **uma vez** (Crediti ou nota da Scheda) e deixe nas notas de capítulo só o que for específico.

**BIB-10 (P3) — Marcadores [Fnn] sem link.** São 281 marcadores no texto e nenhum é clicável. → Torne cada um link interno para a linha da Scheda.

---

# PARTE R — QUALIDADE TÉCNICA DO PDF

**TEC-01 (P0) — Metadados.** No HTML-fonte: `<html lang="it">`; `<title>Portoghese brasiliano per italofoni</title>`; `<meta name="author" content="Pedro Corgnati">`; `<meta name="description" content="…">` (uma frase do autor ou: «Corso contrastivo di portoghese brasiliano per chi parla italiano: suoni, falsi amici e grammatica»); `<meta name="keywords" content="portoghese brasiliano, italofoni, falsi amici, pronuncia">`; `<meta name="dcterms.created">` com a data do build. Verifique com `pdfinfo` (T5).

**TEC-02 (P1) — Idioma por trecho.** Marque `lang="pt-BR"` em todas as palavras e frases portuguesas e um `lang` próprio (ex.: `it-x-trascr`) nas transcrições (PR-00), para que leitores de tela e hifenização não as tratem como italiano.

**TEC-03 (P1) — PDF com tags e texto alternativo.** Gere PDF com tags (WeasyPrint: `--pdf-tags` ou `--pdf-variant pdf/ua-1`, se a versão instalada suportar; confira com `weasyprint --help`). Todas as imagens com `alt` (IL-06); infográficos vetoriais com texto vivo (DG-00); tabelas com `<th scope>`. Valide com veraPDF ou PAC, se disponíveis; se não, registre em `PENDENZE.md` que a acessibilidade não foi validada por ferramenta. **Não declare o PDF «accessibile»** sem validação.

**TEC-04 (P1) — Links.** Corrija BIB-02 e BIB-03; teste todos os 158 links externos e os 57 internos (T4).

**TEC-05 (P1) — Resolução da capa.** A imagem da capa tem 832 × 1248 px (≈151 ppi na página de 140 × 210 mm). → Para PDF de tela: no mínimo 1600 × 2400 px. Para lojas de ebook: gerar também um JPEG de capa avulso (≥ 1600 × 2560 px, conforme a loja). Para impressão: 300 ppi com sangria, **somente se** o autor decidir imprimir (decisão comercial; não presuma).

**TEC-06 (P2) — Tamanho e fontes.** 6,5 MB e fontes incorporadas em subconjunto: ok. Mantenha. Após vetorizar os infográficos, o tamanho deve cair.

**TEC-07 (P3) — Extração de texto.** O `pdftotext` e o `pdfplumber` extraem corretamente; o `pypdf` separa «V ocê», «T ra», «V ou» (kerning de V/T). Após o rebuild, teste a busca por «Você» num visualizador comum; se falhar, desative `font-kerning` só nos títulos.

**TEC-08 (P2) — Rótulos de página.** A capa conta como página 1 e o número impresso coincide com o número físico: ok. Opcional: `PageLabels` com a capa sem número.

**TEC-09 (P2) — Crediti para venda.** Faltam aviso de direitos autorais, edição/versão, data e contato. → Acrescente um bloco com **campos a preencher pelo autor** (`[ANNO]`, `[CONTATTO]`, `[EDIZIONE]`). Não invente ISBN, editora nem licença.

---

# PARTE S — CONSISTÊNCIA DOS ARQUIVOS

**S.1 (resultado da auditoria):** o texto de `orientamento.md` e dos 16 capítulos coincide com o PDF (verificação automática frase a frase). O PDF contém, além disso, 15 infográficos e 15 legendas que não estão em nenhum `.md`: p.8, 12, 20, 26, 31, 36, 44, 57, 61, 67, 73, 79, 85, 91, 98, 105 (a p.105 é a do calendário).

**ARQ-01 (P1) — Fontes ausentes.** Antes de editar, reconstrua (em `.md`, com a mesma estrutura dos capítulos) a partir do PDF (`pdftotext -layout -f N -l N`):
- `00-crediti.md` (p.2), `fondamenti.md` (p.51–55), `allegati.md` (p.115–121), `scheda-fonti.md` ou geração automática a partir de `research.md` (p.122–128);
- `infografiche/` com um SVG por diagrama (PARTE N) e um `INVENTARIO_IMMAGINI.md` (U.8).
Se o autor fornecer os arquivos originais (CSS, templates, script de build, ilustrações), use-os e compare com a reconstrução.

**ARQ-02 (P2) — `research.md` desatualizado em relação aos capítulos.** A lista «Pendente de revisão nativa» cita itens que não existem mais ou mudaram: «trascrizioni *lan* (nasale) e *maun*» (convenção antiga), «*Stasera andiamo a cena fuori*», «*Estou contente*», «*Estou nervoso*», «*tá bom*», «agenda de enderecos» (o texto diz «agenda de contatos»), «*Vou ver se consigo e te aviso, ta bom?*». As fontes F40 e F68 não existem (lacunas). → Regenere a lista a partir do texto corrigido (todas as frases PT + transcrições, por capítulo) e marque cada fonte como «citata»/«non citata»/«verificata»/«da verificare».

**ARQ-03 (P3) — Nome de arquivo.** `08-una-parola-due-verbi.md` contém «Scegliere il verbo giusto». Renomeie para `08-scegliere-il-verbo-giusto.md`, atualizando o script de build.

**ARQ-04 (P1) — Reprodutibilidade.** Entregue um `BUILD.md` com o comando exato de build (versão do WeasyPrint, ordem dos arquivos, CSS) que gera o PDF a partir das fontes entregues. Teste: apague o PDF, rode o build, compare a contagem de páginas e um checksum do texto extraído.

---

# PARTE T — VALIDAÇÃO FINAL (testes de aceitação)

**T1 — Lint de transcrição** (sobre os spans `.tr`; todos devem retornar **zero** ocorrências, salvo os itens marcados «revisão»):
- a) `[aeiouàèìòù]n'` (n antes do apóstrofo — PR-01);
- b) `vossê|professòra|èssi\b|ìssu\b` (PR-04);
- c) `fìglio\b|sògno\b|mìgnia` (PR-02, PR-03);
- d) `gèha|\bgià\b|nè'|viê|tci|jènti|mèsci-mu|mèsmu|signòr|favòr|segnòh|megliò\b` (P0-04, PR-05, PR-07, PR-11, PR-12);
- e) `\bdi\b|\bti\b` dentro de transcrições (PR-06): zero, salvo exceção justificada;
- f) revisão: toda palavra PT com inicial *r* → transcrição inicial *h*; toda palavra PT com *l* em coda → *u*; toda palavra PT com *ã/õ*, vogal + *m/n* + consoante ou *-m* final → marca de nasalidade; todo *-o* final átono → *u*; todo *-e* final átono → *i* (com palatalização após *t/d*). Gere a lista e revise-a manualmente.

**T2 — Sincronização** capítulos ↔ Allegati: as 41/42 linhas do Allegato B coincidem célula a célula com os cap. 2 e 7; o Allegato A coincide com a legenda do cap. 3; o Allegato C não contradiz o cap. 8 (GAB-03).

**T3 — Exercícios ↔ chaves:** mesmo número de itens, mesma numeração, cada chave responde ao enunciado atual; nenhum item cobra conteúdo de semana posterior (PL-01).

**T4 — Links:** script que lista todas as anotações `/URI` e destinos internos; cada URL externa responde 200/3xx (registre falhas temporárias); cada link interno aponta para a página correta.

**T5 — Metadados:** `pdfinfo` → `Title: Portoghese brasiliano per italofoni`, `Author: Pedro Corgnati`; `pikepdf` → `/Lang it` (ou `it-IT`); `Tagged: yes` (se TEC-03 for possível).

**T6 — Inspeção visual obrigatória:**
1. renderize **todas** as páginas (`pdftoppm -r 60`) e monte pranchas de contato;
2. renderize em 110 dpi a capa, todas as páginas com infográfico, todas as páginas com tabela e as páginas com início de capítulo;
3. confira: nenhuma tabela com ≤ 8 linhas partida; nenhuma página com menos de 25% de ocupação, salvo fim deliberado de seção; nenhuma caixa de exercícios com só 1–2 itens antes da quebra; legendas junto das figuras; rótulos dos infográficos ≥ 8 pt; capa legível com 160 px de largura;
4. corrija, exporte de novo e repita até passar. Anexe as pranchas finais ao relatório.

**T7 — Antes × depois:** diff frase a frase entre os `.md` originais e os corrigidos; **toda** alteração deve ter um ID no `CHANGELOG.md`; nenhuma alteração sem ID; nenhum parágrafo, exemplo, exercício ou figura removido sem ID.

**T8 — Ortografia:** corretor `it_IT` sobre o texto italiano (excluindo spans PT e `.tr`) e `pt_BR` sobre os spans PT; revise os alertas.

**T9 — Referências cruzadas:** todas as remissões «capitolo N», «Fondamenti», «Allegato X», «settimana N» apontam para o lugar certo depois de PED-01, IT-16 e PL-01.

**T11 — Áudio (G2):** busca textual sem nenhuma frase restante afirmando «non c'è audio» / «non ha registrazioni»; cada ID ▶ no PDF existe no `COPIONE_AUDIO.md` e vice-versa; nenhum ID duplicado; link `corgly.app` clicável; campos `[URL_AUDIO]` etc. listados em `PENDENZE.md` enquanto não forem preenchidos.

**T10 — Regressões específicas a checar:** convenção fonética não alterada silenciosamente em algum capítulo; nenhum apóstrofo italiano convertido por engano em marca de nasalidade (e vice-versa); numeração do Allegato B após FA-06; índice e marcadores atualizados; nenhum link perdido; nenhuma figura desaparecida; gabaritos coerentes após as mudanças de exercícios.

---

# PARTE U — ENTREGÁVEIS

1. **Fontes corrigidas:** todos os `.md` (Orientamento, 16 capítulos, Fondamenti, Allegati, Crediti, Scheda) + CSS/templates, se disponíveis.
2. **`infografiche/`:** SVG de cada diagrama mantido/substituído (PARTE N) + PNG de prévia.
3. **PDF final** reconstruído e as pranchas de contato (T6).
4. **`CHANGELOG.md`:** tabela ID | arquivo | antes | depois | motivo | status (feito / parcial / pendente).
5. **`CONVENZIONE_TRASCRIZIONE.md`:** a legenda final em italiano + tabela de conversão PR-01 + regras de monossílabos e de *s/z/sh*.
6. **`REVISIONE_MADRELINGUA_PB.md`:** **todas** as frases portuguesas e transcrições do livro, por capítulo, com caixas de seleção («corretta / naturale / da cambiare + proposta»), destacando as frases novas desta correção (PB-04, PB-05, PB-14, PED-02, PED-04, EX-05, EX-12, EX-13) e as dúvidas regionais (PR-23, PB-13, *tu vai*). Deve ser utilizável por um revisor humano sem outro material.
7. **`REVISIONE_EDITORIALE_IT.md`:** todos os parágrafos italianos alterados + lista de pontos de estilo para um revisor italiano nativo.
8. **`INVENTARIO_IMMAGINI.md`:** cada imagem (página, arquivo, função, alt, status: mantida/refeita/removida).
9. **`research.md` atualizado** (ARQ-02, BIB-01 a BIB-07).
10. **`PENDENZE.md`:** revisão nativa (P0-01); revisão editorial italiana; verificações de fonte não concluídas; F61; decisões comerciais (impressão, ISBN, preço, editora); validação de acessibilidade por ferramenta; capa nova, se não for gerada.
11. **`RELAZIONE_FINALE.md`:** o que foi feito por prioridade; resultado de T1–T10; limitações; o que **não** foi feito e por quê. Sem afirmar revisões, testes ou verificações que não ocorreram.
12. **`BUILD.md`** (ARQ-04).
13. **`COPIONE_AUDIO.md`** (AUD-03): roteiro de gravação para corgly.app, com IDs coincidentes com os marcadores ▶ do PDF.

---

# PARTE V — CRITÉRIOS DE APROVAÇÃO

A obra só está **pronta para validação editorial final** quando:
1. Todos os P0 estão resolvidos no PDF, **exceto P0-01**, que deve estar formalmente pendente com o pacote U.6 pronto.
2. Todos os P1 estão resolvidos ou têm justificativa registrada em `PENDENZE.md` (só por falta de informação externa).
3. T1–T10 passam; os resultados estão no relatório.
4. Nenhuma regressão na lista T10.
5. Metadados, idioma, links e marcadores corretos; zero links quebrados conhecidos.
6. Convenção de transcrição única em todo o livro, Allegato A e infográficos.
7. O número de páginas não aumentou (meta: diminuiu), sem redução do corpo de texto.

A obra só está **pronta para venda** quando, além disso:
8. Um falante nativo de PB revisou e aprovou o `REVISIONE_MADRELINGUA_PB.md` e as correções foram aplicadas (registro com nome e data fornecidos pelo autor).
9. Um revisor italiano nativo revisou o `REVISIONE_EDITORIALE_IT.md`.
10. Os Crediti descrevem com verdade as revisões realizadas.
11. O autor decidiu os itens comerciais pendentes (capa final, direitos, edição).
12. Os campos do áudio (`[URL_AUDIO]`, `[ACCESSO_AUDIO]`, `[VOCI_AUDIO]`, `[DISPONIBILITÀ_AUDIO]`) foram preenchidos pelo autor, as faixas existem em corgly.app e foram conferidas com as transcrições (AUD-04). Se o áudio ainda não estiver no ar, o livro não pode prometê-lo como disponível.

---

# PARTE W — MATRIZ DE CORREÇÕES POR CAPÍTULO

### Capa, Crediti, Indice (p.1–3)
- **Preservar:** cena de conversa, paleta, tipografia do título.
- **Corrigir:** subtítulo (P0-07); metadados (P0-08/TEC-01); resolução (TEC-05).
- **Reescrever:** frase das ilustrações (IT-17); bloco de direitos com campos do autor (TEC-09); nota única sobre frases e transcrições do livro (BIB-09).
- **Verificar:** declaração de revisão (P0-01) — manter verdadeira.
- **Visual:** IL-04, LAY-01; índice com Allegati e títulos novos (VIS-06, IT-16).

**Áudio (todas as partes):** aplicar a PARTE G2. Pontos com texto a mudar: Orientamento, cap. 1, cap. 3 («Senza file audio»), cap. 4 («Allenamento»), cap. 16 (routine, prova, chave 6), Crediti, novo Allegato «Audio»; marcadores ▶ em todos os capítulos com leitura.

### Prima di cominciare (p.4–6)
- **Preservar:** os três grupos de público, as «quattro capacità», a lista de objetivos honesta, a diagnose por situações.
- **Corrigir:** IT-07, IT-08, IT-09; remissão ao Fondamenti (PED-01); frase «Senza audio…» (AUD-01).
- **Acrescentar:** recomendação para principiantes absolutos (PED-03).
- **Visual:** LAY-02.

### Cap. 1 (p.7–10)
- **Preservar:** recusa de promessas (sem nível, sem Celpe-Bras, sem eliminar o sotaque).
- **Corrigir:** IT-01 (*accento chiaro*), IT-03, IT-04, IT-11 («Cosa promette»); frase sobre transcrição (PED-06).
- **Verificar:** F19 (BIB-06); TIM/F80 (BIB-08).
- **Visual:** remover DG-01.

### Cap. 2 (p.11–16)
- **Preservar:** tabela de quatro colunas e o «Come si legge una riga».
- **Corrigir:** P0-05.1 (ex. 8 e chave); FA-07 (categoria de *máquina*); FA-06 (aviso *cognato*); FA-08 († em equivalentes básicos); PED-08 (ex. 3/7 duplicados).
- **Verificar:** sentidos de *guardar* e *máquina* em dicionário (FA-08).
- **Visual:** DG-02, IL-02, LAY-03/04.

### Cap. 3 (p.17–24)
- **Preservar:** a lógica da seção «Senza file audio» (ouvir mais vozes, gravar-se, reouvir no dia seguinte, «vince la persona che senti»), que vira «L'audio e le altre voci» (AUD-01); a distinção entre a *h* da transcrição e a *h* muda; as duas leituras de cada texto.
- **Corrigir:** P0-02/PR-01 (legenda e todas as transcrições); P0-04a (*ghèha*); P0-04c («ci di *cinema*»); PR-02 (*fìgliu*, *sògnu*), PR-03 (*mìgna*), PR-04 (*vosê*, *profesòra*), PR-05 (fim do sistema em etapas: *jè'ci*, *gi*), PR-12 (*sh*), PR-15, PR-16 (*s/z*), PR-21/22; IT-14, IT-15 («Senza file audio»), IT-16 (título), IT-11 («spelling»).
- **Exercícios/chaves:** chaves 1–2 (*fìgliu*, *sògnu*).
- **Visual:** DG-03; LAY-05, LAY-06; VIS-03.

### Cap. 4 (p.25–29)
- **Preservar:** coppie minime *lã/lá*, *mão/mau*; aviso sobre *pau*; separação entre consoante inicial e nasalidade.
- **Corrigir:** IT-02 (*Di'*); PR-01 na tabela (*sì'*, *ù'*, *ò'da*, *e'trà*, *mài'*); PR-17 (*ã* mais fechada); PR-18 (*-am*); PR-19 (nota veneta).
- **Visual:** DG-04 (esquema boca/nariz); LAY-07, LAY-08 (p.29).

### Cap. 5 (p.30–34)
- **Preservar:** *avô/avó*; nota regional sobre *t/d*.
- **Corrigir:** P0-03 (*fácil*; regra de acentuação; gráfico *Brasil*); P0-04b (*gìa*); P0-04c (chave 4 e tabela); IT-20 (maiúsculas); VIS-02 (cor das tabelas).
- **Simplificar (P3):** nota sobre o Ticino.
- **Visual:** DG-05; LAY-09 (p.33–34).

### Cap. 6 (p.35–39)
- **Preservar:** *caro/carro*; raddoppiamento fonosintattico; tabela do *l* em coda.
- **Corrigir:** IT-06; PR-11 (*signòh*, *favòh*); PR-12 (tabela *festa/mesmo*, vozeamento); PR-23 (nota do Sul, validar).
- **Visual:** DG-06 (*brazìu*); LAY-08 (p.39).

### Cap. 7 (p.40–50)
- **Preservar:** as três cenas, o quadro das seis armadilhas, as tabelas por ambiente, a nota sobre *figa*.
- **Corrigir:** P0-05.2 (*logo*, também em «Da ricordare»); PB-03 (*Estava ótimo*; *Mandou bem* informal); PB-08 (*câmera*); PB-09 (*estância*); PB-10 (*cômodo*); PB-11 (*massa*); FA-06 (remover *cognato*); FA-08 († em *figa* e em equivalentes básicos); IT-12 («Tre precisazioni»), IT-13; TR-02 (diálogo); PR-13 (*un'*); PB-17, PB-18 (P3).
- **Visual:** DG-07 (remover); IL-01 (*gramado*), IL-02, IL-03; LAY-13 (p.50).

### Fondamenti (p.51–55)
- **Preservar:** «minimo, non grammatica»; tabela de pessoas com *a gente*; *por que/porque*; contrações.
- **Reorganizar:** mover para depois do cap. 3 (PED-01).
- **Acrescentar:** *pedir*, *vir*, *trazer*, *ver*, *dizer* (PED-02); imperativo e possessivos (PED-02); exercício de apresentação (PED-04); transcrições (PED-06).
- **Corrigir:** PB-07 (remover «*A gente* non traduce il *tu*»).
- **Visual:** LAY-11.

### Cap. 8 (p.56–59)
- **Preservar:** cena de Ana e Bruno; *pedir uma informação* como caso legítimo.
- **Corrigir:** remissão aos Fondamenti (PED-01, PED-02); PB-12; TR-04; PED-05 (regra em direção ao interlocutor); **remover a frase órfã** «*Amanhã* finisce con una *a* nasale, amagnà', non con il dittongo di *não*.» (p.58: não há *amanhã* no capítulo); PR-06 (*pògi*); PR-10 (*pergùn'tu*); PR-04.
- **Exercícios:** EX-05.
- **Visual:** DG-08; LAY-09 (p.58–59).

### Cap. 9 (p.60–65)
- **Preservar:** função (classificar/estado/lugar-mudança-permanência); *Ele está morto*; *é chato/está chato*.
- **Corrigir:** PB-13 (*Onde é/está o banheiro?*); PR-08 (*heden'tòh*, *hezuutàdu*); TR-05; PR-04 (*èsi*).
- **Exercícios/chaves:** GAB-01; item novo PED-09.
- **Visual:** DG-09; LAY-08 (p.65).

### Cap. 10 (p.66–71)
- **Preservar:** «*fui*, non *tenho ido*»; *tenho falado* ≠ «ho parlato»; *tinha/havia*.
- **Acrescentar:** irregulares do passado + 3.ª pessoa regular (PED-02).
- **Corrigir:** TR-07 (*interior*); PR-09 (*uutimamè'ci*).
- **Exercícios:** EX-07; chave 10.8.
- **Visual:** DG-10.

### Cap. 11 (p.72–77)
- **Preservar:** caráter de aprofundamento; contraste entre condição habitual e possibilidade futura; *for* × *ir*.
- **Corrigir:** P0-06/TR-01 (*Prima che usciamo*); P0-04e (*vièh*); PED-10 (F46); TR-06; PB-15 (*avisa/avise*); PR-06/07 (*ci lìgu*, *à'cis gi*); PR-11 (*megliòh*); IT-18; PB-19 (P3).
- **Visual:** DG-11; LAY-12 (**tabela 73–74 é P1**).

### Cap. 12 (p.78–83)
- **Preservar:** quase tudo (capítulo sólido): *Tenho dois*, *Não vou lá*, *Tenho*, *Vi*, *pão* × *do pão*, contagem de *ne/ci*.
- **Corrigir:** PR-06 (*gi chèiju*); PR-10 (*co'prèi*); IT-19; GAB-01 (chave 5).
- **Visual:** DG-12 (legenda); LAY-13 (p.83).

### Cap. 13 (p.84–89)
- **Preservar:** três fatos distintos; *o senhor* ≠ *Lei* recíproco; nota regional sobre *tu*; *Sei* como resposta; *obrigado/obrigada*.
- **Corrigir:** PB-06 («calco»); PB-07 (*a gente* × *gente*); TR-03; TR-09 (nota sobre *você* = tu/Lei nas traduções); PB-16; PR-11 (*signòh*); BIB-04 (F61).
- **Exercícios:** EX-06/PED-09 (trocar o ex. 1).
- **Visual:** DG-13; IT-05; LAY-08/13 (p.89).

### Cap. 14 (p.90–96)
- **Preservar:** três registros; próclise; *né*; resposta com o verbo; dupla negação; frases fixas.
- **Corrigir:** P0-04d (*né* oral); PB-05 (diálogo); PB-06 («calco»); PB-14 («mail di lavoro»); PR-06 (*gi cafè*); PR-04; IT-11 (título de seção); frase contraditória «I falsi amici non si ripetono qui… *Guardar* non vuol dire…» → mantenha só a remissão.
- **Chaves:** GAB-01 (ch. 4).
- **Visual:** DG-14; LAY-13 (p.96).

### Cap. 15 (p.97–103)
- **Preservar:** formulário de atenuação; tabela de funções; distinção recusar × verificar; notas sobre os estudos com a ressalva «la differenza è piccola».
- **Corrigir:** P0-05.2 (*logo*); PB-04 (bar); TR-08/09; PR-04 (*ìsu*, *èsi*), PR-06 (*gi nàda*), PR-08 (*helatòriu*), PR-10 (*ta'bèi'*), PR-11 (*por favòh*); BIB-05 (F59/F60).
- **Exercícios/chaves:** EX-02, GAB-01 (ch. 2).
- **Visual:** DG-15 (remover); LAY-13 (p.103).

### Cap. 16 (p.104–114)
- **Preservar:** honestidade sobre a série 1/3/8/21 e sobre *g*; rubrica; «Dopo le dodici settimane».
- **Reorganizar:** PL-01 (plano), PL-02.
- **Corrigir:** IT-10 (flashcard, ripasso, «ti torna», «fa il lavoro»); EX-03, EX-04 (verificações); EX-12, EX-13 (prova); GAB-01 (verifica 8); PED-08.
- **Verificar:** F63, F65, F67 (BIB-06).
- **Visual:** DG-16; LAY-13 (p.114).

### Allegati (p.115–121) e Scheda delle fonti (p.122–128)
- **Preservar:** um anexo, uma função; tabela de frases prontas; remissões aos capítulos.
- **Corrigir:** A sincronizado com a nova legenda (G.6); B: P0-05.2 (n.º 32), PB-08 (33), PB-09 (35), PB-11 (14), FA-06 (remover 29), FA-08 (24 e †), FA-09 (ordem + coluna «Si legge»), FA-10; C: GAB-03; ordem A–G (LAY-16); G reduzido (PL-04).
- **Scheda:** BIB-01 (remover não citadas), BIB-02 (Treccani), BIB-03 (F61), BIB-09, BIB-10.
- **Visual:** LAY-15.

---

# PARTE X — TABELA DE RASTREABILIDADE (resumo)

| ID | Prior. | Correção | Validação |
|---|---|---|---|
| P0-01 | P0 | Pacotes U.6/U.7; Crediti verdadeiros | V.8–V.10 |
| P0-02 / PR-01 | P0 | Convenção única de nasalidade | T1-a, leitura da legenda |
| P0-03 | P0 | *fácil*, regra de acento, gráfico *Brasil* | Revisão nativa, T6 |
| P0-04 a–e | P0 | *ghèha*, *gìa*, «*ci* di *cinema*», *nè*, *vièh* | T1-d |
| P0-05 | P0 | *delicioso* (comida), *logo*, respostas legítimas | T3, U.6 |
| P0-06 | P0 | «Prima che usciamo» | U.7 |
| P0-07 | P0 | Subtítulo da capa | T6 |
| P0-08 / TEC-01 | P0 | Título, autor, `lang="it"` | T5 |
| PR-02 a PR-16 | P1 | Consistência da transcrição | T1 |
| PED-01, PED-02 | P1 | Fondamenti após o cap. 3; formas faltantes | T9, U.6 |
| PED-05, PED-10 | P1 | Regra ir/levar; F46 | U.7, BIB-06 |
| PB-03 a PB-09, PB-13 | P1 | Naturalidade e sentidos | U.6 |
| TR-02 a TR-04 | P1 | Traduções naturais | U.7 |
| EX-03 a EX-07, EX-12 | P1 | Exercícios | T3 |
| GAB-01 a GAB-03 | P1 | Chaves | T3, T2 |
| PL-01 | P1 | Plano | T3, T9 |
| IL-01, IL-06 | P1 | *gramado*; alt | T6, TEC-03 |
| DG-00, 05, 08, 09, 10, 13, 16 | P1 | Diagramas vetoriais e corretos | T6 |
| LAY-12 (73–74), LAY-13 | P1/P2 | Tabelas e páginas vazias | T6 |
| BIB-01 a BIB-05 | P1 | Fontes | T4, BIB-06 |
| TEC-02 a TEC-05 | P1 | Lang, tags, links, capa | T4, T5 |
| ARQ-01, ARQ-04 | P1 | Fontes reconstruídas; build reproduzível | ARQ-04 |
| AUD-01 a AUD-04 | P1 | Áudio corgly.app: textos, marcadores, roteiro, conferência | T11, V.12 |
| IT-01 a IT-05 | P1 | Italiano | U.7 |

*(Os IDs P2/P3 restantes seguem a mesma lógica: correção descrita na parte temática; validação por T6/T7 e pelas revisões humanas.)*

---

**INSTRUÇÃO FINAL À IA EXECUTORA:** aplique as correções na ordem da regra A.4.6. Registre cada alteração com seu ID. Reconstrua e **inspecione visualmente** o PDF até passar em T6. Entregue os arquivos da PARTE U. Declare com exatidão o que ficou pendente. Não reescreva o que não está listado aqui, salvo para manter a coerência com uma correção listada (registre também essas alterações). Não declare revisões humanas, testes com leitores ou verificações de fontes que não ocorreram.
