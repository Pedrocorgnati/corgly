# CHANGELOG — correção do prompt mestre (ebook italiano)

Data: 2026-10-23. O PDF de venda não inclui este arquivo.

## Passagem v3 — prompt mestre `docs/ebooks/it/05-it-PROMPT_MESTRE_FINAL_v3.md`

| ID | Arquivo | Antes | Depois | Por quê |
|---|---|---|---|---|
| T-01…T-10 | anexos, 08, 14 | acento tônico solto em vogais tônicas | grave em `ma'tèiga`, `cherìdu`, `ja'tà`, `espesialìsta`, `marmìta`, `oglià`, `macahàu'`, `pêsegu`, `delisiòzu`, `puscià`, `achì`, `eschìna` | A convenção do cap. 3 exigia a vogal tônica marcada |
| F-07 | 10 | frase sobre i verbi del passato | «Non devi impararli tutti oggi: ti servono per leggere e per raccontare che cosa hai fatto ieri.» | Promessa irreala sobre a carga de estudo |
| F-08 | 07 | cartão *figa* sem nota de registro; sem seção de precisazioni | «amuleto portafortuna: in Brasile non è volgare»; nova sezione `## Precisazioni` | O sentido italiano da palavra induzia erro |
| F-10 | anexos (Fondamenti) | elenco parcial de verbos | inclui *ser, estar, ter, ir, fazer, querer, poder, precisar, saber, pedir, vir, trazer, ver, dizer* | A lista não cobria o módulo |
| F-11 | creditos, orientamento, 01, 03 (×2), 16 (×2), anexos | URLs de áudio genéricos ou ausentes | 8 links `[corgly.app](https://corgly.app)` visíveis | O áudio complementar passa a apontar para o domínio real |
| F-12 | copy.ts, outline.md | Fondamenti «dopo il capitolo 7»; `Ripresa` | Fondamenti «fra il capitolo 3 e il capitolo 4»; `ripasso` | Posição real do módulo e italiano correto |
| H-01 | 02, 07, anexos, research.md | 127 adagas (†) de equivalente não confirmado | 78 retiradas só de equivalentes confirmados; restam 51 com fonte (Aulete, Dicio, Priberam → F87) | † afirmava diferença sem fonte |
| Q-01 | 13, 15, 16, 1, 4, 5, 6, 14, anexos, research.md | afirmações absolutas sem verificação | F19, F41, F59, F60, F61, F63, F65, F67 relidos no PDF/página oficial; F41+F86 corrigem o mapa do *tu*; «giustificazione falsa» restaurada com números da Tabela 1 | A auditoria pedida pelo plano exigia fonte final |
| Q-02 | 4, 5, 6, 14, anexos | sem fonte fonética primária | F83 (Barbosa & Albano JIPA 2004), F84 (Cristófaro Silva 1999 via resenha), F85 (Castilho 2010 via resenha), usados com limite de leitura | Generalizações de ritmo e proclise sem fonte primária |
| SVG-01…08 | layout/html_figures.py; slots em 07, 09, 13, 16 | nenhum diagrama vivo | oito diagramas HTML/SVG vivos com texto real ≥ 8 pt; mapa do Brasil por estado (Natural Earth) | O plano v3 exigia figuras vivas acessíveis |
| SVG-06 | layout/html_figures.py; 13 | três faixas por estado «secondo F41» | RS «prevalente in molte località [F86]»; demais «quote variabili per località»; SP cidade «quasi assente [F41]»; ressalva F86 | F86 mostra que a projeção anterior superestimava *tu* no Nordeste |
| F-61 | anexos (scheda) | só o DOI | URL oficial `riviste.unimi.it/index.php/promoitals/article/view/13756` + DOI; percentuais 83,5%/98,1% relidos e confirmados na Tabela 5 do PDF | O DOI resolve para a URL; números agora verificados |
| Áudio | anexos H, 11, 01; COPIONE_AUDIO.md | tabela H resumida; promessa universal de transcrição | 06-02/08-02/09-01 completos (lugAR/mudança/permanência, formas curtas); 11-01 repetido junto de *Antes de sairmos*; «dove presente» no cap. 1; copione v3 com 36 faixas e notas de produção | Sincronia manuscrito/copione/H |
| Imagem | illustrations, assets, layout/qa_images.py | aberturas verticais; cenas fora de 3:2; vocabulário sem alfa; alts de projeto | 19 aberturas 2:1; 12 cenas 3:2; 52 objetos PNG RGBA; manifesto bidirecional de 80 assets; alts finais sincronizados | Especificação M.4 do plano v3 |
| IMG-00 | illustrations/cover.png, sales/cover.webp | capa 832×1248 legada | capa 1600×2560 regenerada (zona de título calma); capa de venda 1200×1800 WEBP nova | Especificação v3 da capa |

## Passagem v2 — prompt mestre `docs/ebooks/04-it-PROMPT_MESTRE_CORRECAO_v2.md`

| ID | Arquivo | Antes | Depois | Por quê |
|---|---|---|---|---|
| P0-03 | 05, cap-05.png | *fácil* na antepenúltima; barra alta em *Bra* | *fácil* penúltima; *sil* alto; *ca-sa* acrescentado | Acento tônico errado ensinava a sílaba forte |
| P0-04 | 03, 05, 11, 14 | *gèha*, *già*, *ciao*, *nè'*, *viê* | *ghèha*, *gìa*, *ci* de *cinema*, *nè* oral, *vièh* | A leitura italiana apagava o *i* ou nasalizava *né* |
| P0-05 | 02, 07, 15, anexos | *delicioso* para filme; *logo* só «não subito» | prato; *logo* muda com a frase; *já* para «agora» | Uso falso ou contraste inventado |
| P0-06 | 11 | «Prima di uscire, chiudi» | «Prima che usciamo, chiudi»: nós sai, você fecha | A tradução mudava o sujeito |
| P0-07 | compose capa | «che l'italiano non ti prepara» | «a cui l'italiano non ti prepara» | Italiano agramatical |
| P0-08 | stamp após o PDF | Title «Livro restaurado» | Title, Author, Subject reais | Metadado visível ao leitor |
| PR-01 | manuscrito | *n'* antes do apóstrofo (*sin'*, *òn'gi*) | apóstrofo sozinho (*sì'*, *ò'gi*); *n* inicial de *não* permanece | O italiano lia *sin'* com /n/ |
| PR-05–12 | 03, 06, anexos | palatalização em duas etapas; *mèsci-mu* | forma final desde o cap. 3; *sh* / *z* sem vogal extra | A convenção se contradizia |
| PB-03–09, 13 | 07, 09, 13, 14, 15 | comida com *Foi ótimo*; bar empilhado; *a gente* «calco»; *câmera* só vídeo; *Onde fica* único | comida *Estava ótimo*; bar direto; forma popular estigmatizada; alternativas de lugar | Português ensinado de forma estreita ou pouco natural |
| G2 | créditos, 01, 03, 16, anexos H | «não há áudio» | áudio em corgly.app, sem pontuar pronúncia e sem inventar URL, acesso, vozes ou lançamento | O autor informou o áudio complementar |
| PED-01, PL-01 | compose, 16, fondamenti | Fondamenti depois do cap. 7; semana 7 cheia; verificação da semana 4 cobrava *leite* | Fondamenti depois do cap. 3; plano redistribuído; verificação 1 só cobra o já visto | O presente chegava tarde e a prova cobrava capítulo futuro |
| IT-01, 02, 07–10 | 01, 04, orientação, CSS, 16 | «accento chiaro», *Dì*, «cartellino», rótulo TIENI | acento estrangeiro marcado, *Di'*, flashcard, OBIETTIVO | Italiano que dizia o contrário ou soava errado |
| PB-07, PB-14, FA-06 | 02, 07, 13, 14, anexos | *a gente* «não é o tu»; mail com *Onde você está?*; linha *cognato* | título *la gente*; rótulo scritto sorvegliato; tabela alfabética sem *cognato* | Armadilha falsa e exemplo de e-mail implausível |
| BIB-01, LAY-16 | anexos, research.md | 25 fontes sem citação na scheda; ordem A–E, G, F | fontes só em research.md; scheda F antes de G | A scheda prometia uma linha para cada marca do livro |
| IT-03, IT-04, IT-11 | 01 | sujeito incoerente; «quasi tutte»; «Cosa promette» | transferência com sujeito claro; «è la variante che usano»; «Che cosa promette» | Italiano que não dizia o que o livro queria |
| IT-06, IT-11, IT-16, IT-19 | 03, 06, 07, 12, 14, outline | «portare dietro», «spelling», títulos antigos, «Traduci, distinte», «Tre usi» | «portarti dietro», «grafia», títulos novos, «senza confonderle», «Tre registri» | Italiano e títulos do índice |
| IT-10 | 12, 16 | «ripresa», «non sta in piedi», «fa il lavoro» | «ripasso», «non funziona», «raggiunge lo scopo»; uma ocorrência de «non sta in piedi» fica no cap. 8 | O termo de estudo e a rubrica |
| BIB-08 | 01, anexos, research | frase TIM Brasil [F80] | frase removida; F80 só em research.md, marcada non citata | Fonte datada e fraca |
| PED-03, PED-05, TR-04, EX-05, EX-12, EX-13 | orientamento, 08, 16 | principiante sem aviso; ir/vir só como glosa; prova pedia «onde você está» | aviso de vocabulário de base; contraste com o italiano; cinco cenas novas; prova pede um arquivo | Progressão e gabarito |
| TEC-09 | creditos | sem bloco de direitos | direitos de Pedro Corgnati; ano, edição e contato ausentes de propósito | Não inventar ISBN nem contato |
| PEND-01 | 16, compose | Ripresa, ti torna, non sta in piedi, legenda do cap. 16 | Ripasso, ti riescono, è sbagliata, ripasso na legenda | Terminologia que sobrou na v2 |
| PEND-02, PEND-06, PEND-07, PEND-08, PEND-08a–c | 03, 07, 09, 10, 11, 12, 13 | leituras e traduções fora da convenção | all'italiana; Sì, grazie; Sì, è lì; ci lìgu; co'prèi; u'; interior | Prompt v2 |
| PEND-04, PEND-05, NEW-03, PEND-11 | 08, 10, 11, 13 | passado sem fiz/vi; exercício da porcentagem; F46 no par | tabela de passados; escolha de tratamento; parte (a) pedir/perguntar; só [F46] no futuro | Prompt v2 |
| NEW-01, NEW-02, NEW-04, NEW-05, PEND-12, PEND-13, PEND-14 | créditos, 01, 03, 06, anexos, 15, 16 | frases de bastidor, Pista, F61 de teste, apóstrofo Treccani | texto de leitor, Traccia, https://corgly.app, URL oficial, %27, scusa | Prompt v2 |
| LAY-03, SVG, PEND-10, PEND-17, PEND-18, IMG-COVER | compose, css, anexos, build_pdf | PNG de texto; sem cartão de erro; anexo B sem leitura; PDF sem tags | diagramas HTML; Diresti/In portoghese; coluna Si legge; tags; sobretítulo Corso contrastivo | Prompt v2, parte visual em código |
| M.7.3 | 07, 09, 10, 12, 14, 15, illustrations/scenes | só 4 cenas (sc-03a/03b/07c/13) | +8 cenas: sc-07a/sc-07b (compostas de vocab); sc-09 e sc-15b (geradas, codex); sc-10/12/14/15a (recortes 3:2 das aberturas) | Prompt v2, rodada de 2026-10-23 |
| M.7.4 | 02, 04, 07, illustrations/vocab | 17 cartões de vocabulário | +31 cartões: 26 processados do banco corgly-desktop/public, 4 gerados (la, roxo, figa, estancia), mao do banco; glosses fiéis ao capítulo | Prompt v2, rodada de 2026-10-23 |
| NEW-04 | COPIONE_AUDIO, 03, 05, 07, 14, fondamenti, anexos | 27 faixas | 36 faixas (03-04, F-02, F-03, 05-02, 05-03, 07-04, 14-02, 14-03, D-01); marcadores ▶ ao lado de cada bloco; Allegato H sincronizado | Expansão do áudio |
| P-02 | layout/ebook.css | table.vocab sem quebra interna (grade de página inteira) | quebra permitida entre linhas (tr intacto); elimina a página órfã «In casa e in strada»; 141 → 139 páginas | Reflow do cap. 7 |
