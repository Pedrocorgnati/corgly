# Auditoria independente — *Brazilian Portuguese for English Speakers: A Strategy Guide for False Beginners*

Versão auditada: PDF de 140 páginas (WeasyPrint 69.0, 140 × 210 mm) + 11 arquivos Markdown de conteúdo + `outline.md`, `research.md`, `images-plan.md`. Data da auditoria: 23/10/2026.

---

## O que foi feito, e os limites

**Examinado de fato:**
- Leitura integral de todos os arquivos Markdown (capítulos 1–9, "How to use this book" — que está no arquivo `credits.md` —, apêndice, outline, research, images-plan).
- Renderização das 140 páginas do PDF e inspeção visual página a página (folhas de contato a 90 dpi), e zoom a 220 dpi nos trechos com IPA e respelling.
- Extração e inspeção, na resolução nativa, das 15 imagens embutidas (capa + IMG01–IMG14).
- Checagem técnica: metadados, fontes embutidas, tamanhos de corpo, marcação (tags), idioma, marcadores, links internos e externos (188 anotações), resolução das imagens, páginas quase vazias.
- Reconciliação automática PDF × Markdown, frase a frase: **toda a prosa dos .md está no PDF**. As únicas "ausências" detectadas foram linhas de tabela que a extração quebra (todas confirmadas visualmente). O PDF acrescenta o sumário e as legendas das figuras. **As divergências reais ficam nos links (4 URLs corrompidas) e no conteúdo das figuras** (IMG08 e IMG14 não batem com o texto).
- Cruzamento dos códigos [F]: todo código citado existe na lista de fontes, e toda fonte listada é citada.

**Não verificado (limitações):**
- **A checagem externa das fontes ficou bloqueada.** O acesso às páginas (WebFetch) dependia de uma autorização que não chegou a ser respondida. A busca na web funcionou e confirmou só um ponto: o site *Practice Portuguese* [F12] se apresenta como "Learn Portuguese from Portugal". Os números de [F9] (0,20), [F10] (83%), [F24], [F25] (93%), [F27], [F78] (78,1%) e [F79] (77%/85%) **não foram conferidos contra os textos originais**. Ficam como "não verificados", e o prompt manda a próxima revisão conferir.
- A acessibilidade com leitor de tela não foi testada com software real. Que o PDF não é marcado (*Tagged: no*) foi medido.
- Não houve validação humana nativa. As observações de naturalidade em português e inglês são julgamento especializado simulado e estão marcadas para confirmação humana.

---

# PARTE 1 — Diagnóstico executivo

### Qualidade geral

O livro tem uma **arquitetura pedagógica boa e honesta**: foco contrastivo real (inglês → português), escopo declarado, nenhuma promessa de fluência e um modelo de capítulo consistente (objetivos, explicação, boxes, autoteste, gabarito, revisão). Várias escolhas didáticas são melhores do que a média do mercado: a divisão do *present perfect* em três formas, ser/estar por tipo de frase em vez da regra "permanente × temporário", o capítulo de registro falado e a pergunta de confirmação diante de uma recusa velada.

Mas **ainda não está pronto para venda**. Há quatro tipos de bloqueio:

1. **Erros que ensinam conteúdo falso** (P0): um gabarito errado, uma tradução errada, uma figura que contradiz o texto e uma explicação gramatical incorreta.
2. **Credibilidade**: o próprio livro declara (p. 8 e p. 37) que nenhum linguista, foneticista, professor ou editor o revisou. A fonte mais citada (15 citações) é um site de português europeu, quatro fontes são Wikipedia, e quatro links estão quebrados.
3. **Voz editorial**: o texto é defensivo e mecânico. A construção "is not a" aparece 42 vezes, a mesma frase de abertura do box de espanhol se repete 9 vezes e as frases são curtas em sequência. Isso cansa o leitor e soa como texto gerado sem edição.
4. **Acabamento comercial**: faltam folha de rosto, página de copyright e créditos; a capa tem baixa resolução (832 × 1248 px); o PDF não é marcado; há 7 páginas quase vazias.

### Rubrica (1 = inadequado, 3 = aceitável com correções, 5 = padrão premium)

| Dimensão | Nota | Critério aplicado |
|---|---|---|
| Correção do português brasileiro | 3,5 | A maior parte está correta e natural; há poucos erros reais (gabarito, frases de teste pouco naturais, generalização de gênero) |
| Fonética, IPA e respelling | 3 | Os pares mínimos estão certos; há contradições internas (r em coda, *tom*/*bom*), exemplo errado (Rio/*mesma*), âncoras do inglês mal formuladas e IPA renderizado com defeito |
| Traduções PT↔EN | 3 | A maioria é confiável; algumas ensinam significado errado (*pão na chapa*, *Fica quieto*, "an old map") |
| Inglês editorial | 2,5 | Gramaticalmente limpo, mas defensivo, repetitivo, em staccato, com mistura de inglês americano e britânico e frases crípticas |
| Pedagogia e design instrucional | 3,5 | Boa sequência e foco; autotestes com muitas perguntas meta, gabarito visível na mesma página, método de revisão ambíguo |
| Evidência e referências | 2,5 | Rastreável, mas com fontes fracas ou de outra variedade, números não verificados, uma descrição errada de estudo (Cepeda) e links quebrados |
| Design visual e diagramação | 3,5 | Identidade limpa e coerente; figuras com rótulos minúsculos, áreas vazias, uma figura errada (IMG08) e outra sem valor (IMG07) |
| Técnica e acessibilidade | 2 | Fontes embutidas, idioma en-US e marcadores OK; sem tags, sem texto alternativo, sem autor nos metadados, URLs corrompidas |
| Prontidão comercial | 2 | Sem página legal nem créditos, capa em baixa resolução, declaração explícita de ausência de revisão |

As notas são julgamento editorial fundamentado, não medição.

### Pontos fortes a preservar

- Escopo honesto: sem promessa de exame, sem meta numérica. (A ausência de áudio deixa de existir: o autor decidiu oferecer áudio complementar em corgly.app.)
- A distinção "changes meaning / accent only" como **ordem de estudo**, com o acento tônico colocado do lado do significado.
- Pares mínimos bem escolhidos e corretos: *avô/avó*, *pôde/pode*, *sede/sede* (com os significados certos), *caro/carro*, *sábia/sabia/sabiá*, *mão/mau*, *lã/lá*, *pato/bato*, *cola/gola*.
- Ser/estar/ficar por tipo de frase; *Onde você fica?* explicado corretamente no texto.
- Tabela do futuro do subjuntivo correta (incluindo *ver → vir*, *vir → vier*, *ir/ser → for*).
- *Present perfect* em três formas (*Já vi*, *Moro aqui há anos*, *Tenho estudado*).
- Capítulo 6: formas reduzidas tratadas como registro, não como erro; *cadê* explicado direito; *vamo* com a vogal nasal mantida.
- Capítulo 7: futuro do pretérito como polidez; recusa velada tratada como possibilidade, com uma única pergunta de confirmação.
- Capítulo 9: baralho pequeno, intercalação só de pares parecidos, pedido de correção implícita ao parceiro.
- Identidade visual sóbria e consistente (azul-petróleo, mostarda, coral, verde); EB Garamond a 11 pt; marcadores completos; sumário clicável.
- Ressalvas de direção dos estudos (brasileiros aprendendo inglês). O princípio é correto; só precisa ser enxugado.

### Prontidão comercial

**Não vender na forma atual.** Corrigindo os P0 e os P1 e fazendo a revisão humana, o livro tem base para um produto de boa qualidade. A revisão humana é o item crítico de caminho: um linguista nativo de PT-BR, um foneticista e um revisor nativo de inglês.

---

# PARTE 2 — Matriz prioritária de problemas

Status: **C** = confirmado (observado ou medido); **Pr** = provável; **R** = risco; **NV** = não verificado.

| ID | Prior. | Local (arquivo · pág. PDF) | Problema | Evidência | Correção | Status |
|---|---|---|---|---|---|---|
| P0-01 | P0 | credits.md "How this book was made" · p8; cap. 3 · p37; "Examples…" · p6–7 | O livro declara que nenhum linguista, foneticista, professor ou editor o revisou e que nenhuma frase foi aprovada por nativo | "No linguist, phonetician, teacher or editor has reviewed this book." | Fazer a revisão humana (PT-BR nativo + fonética + inglês nativo) antes da venda; depois reescrever a seção | C |
| P0-02 | P0 | cap. 5 autoteste Q8 e gabarito 8 · p74–75 | Gabarito errado: "an old map" → "O mapa antigo, or O mapa é antigo" | Artigo indefinido; *O mapa é antigo* = "the map is old" | **Um mapa antigo** | C |
| P0-03 | P0 | cap. 6 cena da padaria · p81 | *Pão na chapa* traduzido como "grilled cheese roll" | Pão na chapa = pão com manteiga tostado na chapa; queijo seria *misto quente* | "a buttered roll toasted on the griddle" | C |
| P0-04 | P0 | IMG08 · p63 | A figura põe "A place on the map: Onde fica a clínica?" na coluna **ESTAR** | Contradiz o texto da p63 (*ficar* para lugar) e o apêndice | Mover para a coluna SER/FICAR; refazer a figura | C |
| P0-05 | P0 | cap. 5 · p65 | "A guess about a past that did not happen uses… Se eu tivesse tempo, eu iria" | É hipótese sobre o **presente**; o passado irreal seria *Se eu tivesse tido tempo, teria ido* | Reescrever a explicação | C |
| P1-01 | P1 | appendix.md Sources · p135, p139–140 | 4 URLs quebradas: o hífen virou U+2011 dentro do link e do texto ([F38], [F83], [F90], [F97]) | Medido: `UFC%E2%80%917…`, `IBICT%E2%80%911…`, `PS%E2%80%912008`, `META%E2%80%91ANALYSIS` | Tirar URLs da regra de hífen inseparável; rodar teste ASCII | C |
| P1-02 | P1 | cap. 2 tabela · p25 | Respelling errado: *livraria* = "lee-vah-REE-ah" (some o r de "vr") | li-vra-ri-a | **lee-vrah-REE-ah** | C |
| P1-03 | P1 | cap. 4 · p52 | Exemplo do Rio contradiz a própria regra: "s… before a voiceless consonant… so mesma… 'meSH-mah'" | Em *mesma* o s vem antes de m (sonora): no Rio soa [ʒ] | Usar *festa* ≈ FESH-tah para "sh"; *mesmo* ≈ MÊZH-moo para "zh" | C |
| P1-04 | P1 | cap. 1 · p16 (*importante*: r em coda = "light h"/some) × cap. 4 · p52 (*tarde* [ˈtaɾdʒi], "The r is one tap") | Contradição sobre o r em fim de sílaba | Mesma posição, instruções opostas | Declarar a variação regional uma vez e notar de forma coerente | C |
| P1-05 | P1 | cap. 3 · p38, p40, p46; apêndice · p126–128; IMG14 | *tom/dom* [tõ] TÕ, mas *bom* [bõw̃] BÕW; IMG14 traz [ˈtõ] com acento, o texto não | Inconsistência | Uniformizar as três palavras, em todas as ocorrências | C |
| P1-06 | P1 | cap. 1 · p14 | "If your 'law' and your 'note' are the same vowel…" | Raciocínio errado: o problema real é *law* = *lot*/*father* (fusão norte-americana) ou *law* ≈ [oː] (Austrália, sul da Inglaterra) | Reescrever a âncora do ó para cada variedade | C |
| P1-07 | P1 | cap. 3 · p39 | "English has one sliding e, the vowel of 'day'" | Contradiz a própria chave (é = "bet") | Reescrever | C |
| P1-08 | P1 | p40, p46, p127; IMG05 (p42); IMG14 (p128) | IPA com til mal posicionado em [ɐ̃] e [w̃] — glifo de fallback | Visto em zoom a 220 dpi | Fonte com suporte a IPA (Charis SIL, Gentium, Doulos) nos trechos IPA | C |
| P1-09 | P1 | IMG07 · p53 | "Diagramas articulatórios" anatomicamente sem sentido (oval sem dentes, alvéolo, palato, véu, glote) | Inspeção | Refazer com corte sagital validado por foneticista, ou remover | C |
| P1-10 | P1 | IMG09 · p67 | Risca a frase inglesa correta "I've seen this movie" (o erro é *tenho visto*); mistura dois tópicos | Inspeção | Riscar *Tenho visto esse filme*; separar os temas | C |
| P1-11 | P1 | cap. 9 · p114 | Cartão: "Você vem no sábado?" → "Gostaria muito, mas **hoje** não vai dar" | Incoerência temporal | "…mas no sábado não vai dar" | C |
| P1-12 | P1 | cap. 2 Q1 · p33; cap. 9 Q4 · p119 | Frases de teste pouco naturais: *Vou pretender viajar…*, *Atualmente vou pretender viajar* | Nativo diria *Pretendo viajar…* | Substituir | Pr (confirmar com nativo) |
| P1-13 | P1 | cap. 5 · p69 | "-ema, -ama and -oma are often masculine" | Muitos -ama/-ema são femininos (*a cama, a fama, a chama, a gema*) | Restringir aos -ma de origem grega | C |
| P1-14 | P1 | cap. 2 · p23 | "-vel… does not come from an English ending" e a exceção *diferença* sem a regra -ência | -vel corresponde a -ble; falta "-ence → -ência" | Adicionar linhas -ble/-vel, -ence/-ência, -ty/-dade | C |
| P1-15 | P1 | livro inteiro | Não ensina *obrigada* (mulheres), embora use *obrigado* como exemplo-chave | grep: 0 ocorrências | Nota na chave e em "Before you start" | C |
| P1-16 | P1 | cap. 6 · p81 | *Tá* usado como "OK" (*Tá, então a gente espera*) sem glosa; a tabela só dá "is, are" | Inspeção | Acrescentar "tá = OK" | C |
| P1-17 | P1 | appendix · p4, p112, p120; credits.md | Descrição errada de Cepeda et al. 2008 [F90]: "measured one gap" | O estudo variou muitos intervalos e retenções | Reescrever | C (conhecimento do estudo; research.md confirma "3, 8, 12 e 27 dias") |
| P1-18 | P1 | Sources [F12] (15 citações) | Fonte mais citada é um site de **português europeu** usado para sentidos brasileiros | Busca: "Learn Portuguese from Portugal" | Trocar por dicionário brasileiro (Houaiss, Michaelis, Aulete, Dicio) | C |
| P1-19 | P1 | [F9], [F10], [F20], [F50] | Wikipedia para números centrais; [F21] (um falante) como base para "cinco vogais nasais"; [F64] trabalho de graduação; [F81] trata de ensino de **espanhol** | Títulos em research.md | Substituir por fontes primárias ou de referência | C/Pr |
| P1-20 | P1 | [F9] 0,20; [F10] 83%; [F25] 93%; [F27]; [F78]; [F79] | Números não conferidos; 93% pode se referir a um contexto em que nativos também apagam; corpora de [F78]/[F79] são mineiros e isso não é dito | — | Verificar no original e contextualizar | NV |
| P1-21 | P1 | PDF inteiro | Sem folha de rosto, copyright, edição, ISBN/ASIN, créditos de imagem e fonte, contato de errata | Inspeção | Criar | C |
| P1-22 | P1 | capa · p1 | 832 × 1248 px (151 ppi no PDF); slogan ambíguo "the Portuguese people actually say" (pode ser lido como "o povo português"); "FALSE BEGINNERS" sem definição | Medido | Arte ≥ 1600 × 2400 px; reescrever o slogan; definir o termo | C |
| P1-23 | P1 | livro inteiro | Voz defensiva: "is not a" ×42; box de espanhol com abertura idêntica ×9; frases curtas em série; metacomentário sobre as fontes | Contagem | Guia de estilo e reescrita (ver prompt §6) | C |
| P1-24 | P1 | autotestes, sobretudo do cap. 1 · p18–19 | Perguntas meta (o que mede o índice, o que o livro não oferece) em vez de português | Q1, Q2, Q8, Q10 | Trocar por itens que usem português | C |
| P1-25 | P1 | PDF | Não marcado (*Tagged: no*), sem texto alternativo nas 15 imagens, sem autor/assunto nos metadados, trechos em português sem `lang="pt-BR"` | pdfinfo/pypdf | PDF marcado (PDF/UA), alt text, XMP | C |
| P1-26 | P1 | cap. 8 · p103 | "Review the list on the dates at the end of the chapter" — não há datas no fim do capítulo | Referência quebrada | Apontar para "How to use this book" | C |
| P1-27 | P1 | cap. 9 · p113 | Cartão "O aeroporto é longe. Ser, not estar." contradiz o cap. 5 (*é longe* ou *fica longe*) e ignora *Ainda está longe?* | Inspeção | Reescrever | C |
| P2-01 | P2 | cap. 5 · p63 | "Fica quieto. Stay still." | Mais comum: "Be quiet / Keep still" | Ajustar | Pr |
| P2-02 | P2 | cap. 6 · p83 | "Fica aqui, né? It stays here, right?" | "It's (around) here, right?" | Ajustar | C |
| P2-03 | P2 | cap. 4 · p54 | *caminhada* como exemplo de vogal pretônica "ah" | O a antes de m é nasalizado/alçado no PB | Usar *batata* ou *Paraná* | Pr |
| P2-04 | P2 | cap. 2 · p31 *poys É* × cap. 4 *NÔY-chee*, *DÔYS* | Mesmo ditongo [oj] notado de duas formas | Inspeção | "pôys É" | C |
| P2-05 | P2 | respellings em geral | Marcação incoerente de vogais átonas (o-bree, vô-SÊ, ê-vẽ, prê-tẽ) | Inspeção | Regra única | C |
| P2-06 | P2 | cap. 2 · p26–28 | *Assistir a* tratado como a única forma; a fala usa *assistir o filme* — contradiz a postura do livro sobre registro | Inspeção | Nota de registro | C |
| P2-07 | P2 | cap. 5 · p70 | *Havia uma fila* como o passado; a fala usa muito *teve* | Inspeção | Nota | Pr |
| P2-08 | P2 | cap. 7 | Falta *Eu queria…* como pedido educado cotidiano | grep: 0 | Acrescentar | C |
| P2-09 | P2 | cap. 7 · p91 | "é um sim, ou ainda não dá?" soa decalcado; "Gostaria muito" soa rígido | Julgamento | Validar com nativo; alternativas | Pr |
| P2-10 | P2 | cap. 3 · p43; cap. 4 · p55 | Box intitulado "non-rhotic", mas o texto diz que róticidade é irrelevante; exclui escoceses e irlandeses | Inspeção | Retitular | C |
| P2-11 | P2 | livro inteiro | Mistura de inglês americano e britânico: film/movie, bookshop/line, downtown | Inspeção | Escolher uma variedade | C |
| P2-12 | P2 | figuras × texto | Terminologia: "coda" nas figuras e não no texto; puff/aspiration/VOT; would form/conditional/past future | Inspeção | Glossário + uniformização | C |
| P2-13 | P2 | p21, p60, p76, p88, p110, p122, p140 (e p105) | Páginas com 22–55% de uso | Medido | Reflow | C |
| P2-14 | P2 | todos os capítulos | Gabarito na mesma página das perguntas ("Cover the key" não funciona); boxes partidos sem indicação | Inspeção | Gabaritos no fim do capítulo ou do livro | C |
| P2-15 | P2 | p9 | Sumário depois de "How to use"; omite front matter e Sources; números órfãos ("36") | Inspeção | Reordenar | C |
| P2-16 | P2 | IMG02, IMG05, IMG11, IMG08, IMG14 | Rótulos de ~5–6 pt; 35–45% de área vazia; IMG02 usa "-ation → -ação", a tabela usa "-tion → -ção" | Medido | Refazer | C |
| P2-17 | P2 | Sources | Numeração com lacunas (F8, F16, F19…); sem autor e ano | Inspeção | Renumerar; referência completa | C |
| P2-18 | P2 | cap. 9; How to use | Método ambíguo: o que é "day 1"; o que vem depois do dia 27; "several"; limite de 10 min dito de duas formas | Inspeção | Regra operacional única | C |
| P2-19 | P2 | cap. 8 · p104 | *Constipação*: no Brasil o sentido principal é prisão de ventre (e é falso cognato do inglês) | Julgamento | Reordenar a explicação | Pr |
| P2-20 | P2 | cap. 3 · p43 | Box sobre o "puff" menciona a ponte do "butter" (que é do r) | Inspeção | Mover | C |
| P2-21 | P2 | cap. 4 · p53 | "stress on one of the last two syllables" e logo depois três posições | Inspeção | Harmonizar | C |
| P2-22 | P2 | produto e 16 trechos do livro (p7, p13, p19–20, p36, p42, p45–47, p55, p59, p77, p105, p113, p128–129) | Livro centrado em pronúncia sem áudio, repetindo "no audio" | Declarado | **Decidido pelo autor:** áudio complementar em corgly.app. Reescrever todos os trechos, criar códigos de faixa e "Listening checks", remover a seção Pimsleur [F110] (prompt §4A) | C |
| P2-23 | P2 | p23 | Quebra de linha "-\nveis"; aspas retas em todo o livro | Inspeção | Tipografia | C |
| P2-24 | P2 | apêndice · p123–125 | Duplica quase literalmente as tabelas do cap. 2 | Inspeção | Enxugar ou remeter | C |
| P2-25 | P2 | fonte "Fig-UI" | Licença de embutimento não documentada | pdffonts | Verificar ou trocar | R |
| P2-26 | P2 | [F88] | *Língua da Gente* atribuída ao COERLL; o próprio livro admite que a fonte não lista os títulos | Inspeção | Verificar cada título e URL | NV |
| P3-01 | P3 | p31 | Pontuação dentro do respelling ("Pois é. = poys É.") | — | Limpar | C |
| P3-02 | P3 | arquivos | `credits.md` contém "How to use this book"; não existe arquivo de créditos | — | Renomear | C |
| P3-03 | P3 | p13 e outras | Espaçamento de justificação largo em linhas curtas | — | Ajuste fino | C |
