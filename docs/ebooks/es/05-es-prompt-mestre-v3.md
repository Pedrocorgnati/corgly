# PROMPT MESTRE DE CORREÇÃO (v3, final) — *Portugués de Brasil para hispanohablantes: lo que ya sabes y lo que cambia*

> **Decisão do autor (23/10/2026): eliminadas TODAS as regras que exigem aprovação intermediária dele** (inclusive W.2 passo 1 e o passo 9 do prompt W.4). A revisão do autor é entre produções, no artefato final. Executar o fluxo inteiro sem paradas para aprovação.
>
> Este prompt foi produzido a partir de uma auditoria completa da edição de 179 páginas (PDF gerado com WeasyPrint 69.0) e de todos os arquivos de produção anexados. Ele é autossuficiente: use-o junto com os arquivos do projeto. Cada problema traz localização, evidência, gravidade, correção, arquivos afetados e critério de aceitação. Os números de página referem-se ao PDF auditado (a numeração impressa coincide com a do arquivo).
>
> **Versão 3 (final).** O PDF enviado para a terceira análise também é **idêntico** ao das anteriores (mesmo MD5): nenhuma correção foi aplicada até agora. Esta v3 **substitui** a v1 e a v2. Novidades da v3: tabela final e completa de traduções e naturalidade (F.2, 31 linhas com a forma corrigida em PT e ES), acabamento de navegação (O.5), alinhamento do elenco às folhas de personagem, **Seção W** com o fluxo de geração no imagegen do Codex CLI e o prompt de execução pronto, revisão cruzada pelo Grok, e o **Apêndice 1** com o manifesto de 111 imagens (prompts completos). O histórico da v2 segue abaixo.
>
> **Versão 2.** O PDF reenviado para a segunda análise era **idêntico** ao da primeira (mesmo MD5 `02284d72e4f4dcb8a0c1d399aba85b4d`): nenhuma correção da v1 foi aplicada ainda. Esta v2 **substitui** a v1 por inteiro: mantém todos os diagnósticos da v1 (revalidados), incorpora a decisão do áudio complementar na corgly.app e acrescenta um **programa visual completo** (Seções O e P), porque o livro está visualmente maçante e há um banco de imagens grande em `../corgly-desktop/public/`, além de as IAs executoras (Codex e Grok) gerarem imagens. Novos itens desta versão: VIS-00 a VIS-11, EST-07, EST-08, J.5, DES-04, Q.5 (índice de palavras), T.11 a T.13.

---

## SEÇÃO A — Missão da revisão

### A.1 Papel
Você atuará como uma equipe editorial que executa correções em um ebook comercial de português brasileiro para falantes de espanhol. Você **não** está reescrevendo o livro: está aplicando correções específicas, verificáveis e rastreáveis, preservando os acertos.

### A.2 Objetivo final
Gerar uma nova edição (manuscritos Markdown, figuras, créditos, anexos e PDF) em que:
1. nada do que o livro ensina esteja errado ou contradiga outra parte do livro;
2. todo exercício possa ser resolvido com o que já foi ensinado e tenha solução correta;
3. as figuras ensinem o que o texto diz, com texto legível e acessível;
4. a bibliografia seja utilizável por um comprador;
5. o PDF seja navegável, marcado (tagged) e coerente em metadados;
6. as pendências que dependem de pessoas (revisão nativa, licenças, decisões de produto) fiquem registradas, nunca declaradas como resolvidas;
7. o livro deixe de ser maçante: ensine também pela imagem, com um sistema visual coerente (Seções O e P), sem imagens decorativas.

### A.3 Restrições invioláveis
- Não invente fontes, estudos, números, DOIs, links, recursos de áudio, ISBN, datas ou revisões humanas. Os DOIs citados neste prompt como "candidatos" devem ser resolvidos e conferidos antes de entrar no livro.
- Não declare que houve revisão nativa, científica ou de espanhol. A página de créditos deve continuar dizendo a verdade.
- Não altere trechos corretos só para "melhorar o estilo". Toda mudança precisa estar ligada a um ID deste prompt.
- Mantenha: tuteo neutro latino-americano no texto explicativo; variante ensinada = português do Brasil; meta = inteligibilidade, não sotaque nativo; tom honesto sobre limites (sem promessa de fluência em 30 dias).
- Não transforme o livro contrastivo em gramática genérica. Acréscimos só os classificados aqui como Essencial ou Importante.
- Não aumente o número de páginas sem necessidade demonstrada. O programa visual tem orçamento próprio de até +28 páginas (P.3); as correções de diagramação (LAY-01) devem, ao contrário, eliminar páginas quase vazias.
- Imagens: nenhum texto gerado dentro de imagem; nenhuma pessoa real, marca ou logotipo; nenhuma imagem sem função didática; todas registradas em `imagens-log.csv` (P.2).
- Toda frase nova em português do Brasil escrita por você entra na lista "Pendiente de revisión nativa" de `research.md` (ver S.3).

### A.4 Limitações desta auditoria (registradas, não inventadas)
- As páginas web das fontes **não puderam ser abertas** durante a auditoria (acesso à web bloqueado). Nenhuma afirmação deste prompt sobre o *conteúdo* das fontes foi verificada externamente; o que se verificou foi a correspondência entre o texto do livro e o resumo "Sustenta:" de cada fonte em `research.md`, e a coerência interna. A verificação externa é tarefa obrigatória sua (Seção N).
- O template HTML/CSS e o script `layout/render_figures.py` citados em `images-plan.md` **não foram anexados**. As correções de diagramação e de figuras estão descritas em termos de resultado e de regras CSS; localize os arquivos reais antes de editar.
- Os links externos não puderam ser testados (ver T.6).
- As afirmações linguísticas que sustentam os P0 e P1 (GRAM-01, FON-01 a FON-05, LEX-01 a LEX-03, TRAD-01, PRAG-01, ESP-01b/e, REF-02c) passaram por uma segunda conferência independente, também feita por IA. Ela **não substitui** a revisão nativa (S.1).
- **Decisão do autor registrada após a auditoria:** a nova edição **terá áudio complementar**, disponível na plataforma **corgly.app**. Isso define a opção de J.4 e muda créditos, exercícios de percepção, plano, Anexo C e capa (ver COM-01). O endereço exato de cada faixa, a forma de acesso (aberto, login, código do comprador) e a lista de faixas gravadas **não** foram informados: peça-os ao autor e não invente URLs, números de faixa nem conteúdo de gravações.
- Os quatro PDFs anexados (dois na primeira análise, um na segunda, um na terceira) são idênticos (mesmo MD5 `02284d72e4f4dcb8a0c1d399aba85b4d`); não há versão anterior para comparar.
- A pasta `../corgly-desktop/public/` **não pôde ser vista** nesta auditoria (sem acesso ao computador do autor). O inventário do banco de imagens é tarefa sua (P.1); as recomendações de P.3 indicam o que procurar e o que gerar se não existir.

---

## SEÇÃO B — Inventário de arquivos e dependências

Os anexos chegaram com prefixos aleatórios (ex.: `7ac72c0b-01-siete-vocales-no-cinco.md`). Abaixo, os nomes canônicos.

| Arquivo | Papel | Depende de / afeta |
|---|---|---|
| `00-ya-sabes-mucho-portugues.md` … `09-plan-de-30-dias.md` | Capítulos 0–9 (texto integral do livro) | Anexos A–D, plano de 30 dias, figuras IMG01–IMG12 |
| `anexos.md` | Anexos A (falsos amigos), B (correspondências), C (recursos), D (consulta rápida), E (fontes) | Repete regras dos caps. 0–4, 6–8; Anexo E depende de `research.md` |
| `creditos.md` | Páginas 2–3 do PDF | Figuras (material Corgly), revisão, IA |
| `research.md` | Dossiê de 82 fontes (F1–F98, com lacunas) + seção "Pendiente de revisión nativa" | Anexo E, todas as citações [Fn] |
| `outline.md` | Decisões editoriais e mapa critério→capítulo | Desatualizado em relação aos anexos D/E |
| `images-plan.md` | Contrato das figuras (proporção, nome, propósito) | IMG00–IMG12, `render_figures.py` |
| PDF final (179 p., A5 396,85 × 595,28 pt) | Produto | Gerado a partir dos .md + template (não anexado) |
| `layout/render_figures.py`, template HTML/CSS | **Não anexados** | Figuras e diagramação |
| `../corgly-desktop/public/` | Banco de imagens do Corgly (objetos 3D, nomeados pela palavra portuguesa) | Fonte primária das imagens R2 (P.1); créditos |
| Ferramentas de imagem de Codex e Grok | Geração das imagens R1/R2 que faltarem | `imagens-log.csv`, créditos |
| Novos (a criar) | `layout/estilo-visual.md`, `layout/elenco.md`, `layout/inventario-imagens.csv`, `layout/imagens-log.csv`, ícones SVG, `guion-audio.csv` | Seções O, P, J.4 |

Verificação feita: o texto do PDF corresponde parágrafo a parágrafo aos Markdown (as únicas diferenças são de formatação: caixas "En una frase", tabelas e links do Anexo E). Portanto, **corrija sempre no Markdown e regenere o PDF**; nunca edite o PDF diretamente.

---

## SEÇÃO C — Diagnóstico consolidado da versão atual

### C.1 Parecer
**Aprovável após correções, condicionado — com reforma visual obrigatória.** A arquitetura pedagógica é boa (abordagem contrastiva coerente, honestidade sobre limites, rotina de recuperação ao fim de cada capítulo, soluções separadas, plano diário com critério de conclusão, bookmarks e índice com links funcionando). Mas há erros que ensinam algo incorreto (P0), exercícios que exigem conteúdo ainda não ensinado, uma figura de abertura que risca as formas corretas, bibliografia pouco utilizável, PDF sem marcação de acessibilidade e ausência de áudio na edição auditada, num livro em que dois capítulos são de pronúncia (o autor decidiu publicar áudio complementar na corgly.app; o livro ainda precisa ser integrado a ele). **Não comercializar** antes de: (1) resolver todos os P0 e P1; (2) concluir a revisão nativa PT-BR e a revisão de espanhol registradas em `research.md`; (3) ter o áudio complementar publicado na corgly.app e citado corretamente no livro; (4) executar o programa visual mínimo (aberturas de capítulo, figuras corrigidas, imagens de vocabulário e falsos amigos, diálogos ilustrados — U.9); (5) passar nos testes da Seção T.

### C.2 Notas por dimensão (juízo editorial estruturado, não medição)
| # | Dimensão | Nota | Base observada |
|---|---|---|---|
| 1 | Correção do PT-BR | 7 | Maioria correta; erros: transcrições [papew]/[sow]/[mew], "O banco é perto" proibido, *jeito* "casi siempre con ter", *nome* com "n", regra da *z*, *Fica reto* |
| 2 | Qualidade do espanhol | 8 | Claro e consistente; problemas pontuais (translinguaje, "de a un", "hasta el viernes", aspas mistas, "Tres acuerdos") |
| 3 | Precisão das traduções | 8 | Glosas boas; poucas incongruências (Fica reto ↔ Sigue recto) |
| 4 | Linguística contrastiva | 7 | Excelente proposta; generalizações excessivas (ue→ó, ll→ch, categorias de IMG01) |
| 5 | Fonética | 6 | Bom recorte; transcrições erradas, regra da *z*, *lã/lá*, *muito* |
| 6 | Cobertura | 6 | Falta pretérito perfeito regular (usado em exercícios e na regra do futuro de subjuntivo), números, possessivos *seu/dele*, terminação *-am* |
| 7 | Progressão | 6 | Exercícios antes da explicação (cap. 1 e 5); plano não prevê leitura |
| 8 | Exemplos | 8 | Cotidianos e bem glosados; poucos pouco naturais |
| 9 | Diálogos | 7 | Bons intercâmbios no cap. 8; falantes sem identificação |
| 10 | Exercícios | 6 | Variados; dependências não ensinadas; um com duas armadilhas |
| 11 | Soluções | 7 | Completas; algumas erradas ou que rejeitam respostas corretas |
| 12 | Avaliação de progresso | 4 | Diagnóstico A/B com itens idênticos, itens treinados como flashcards, sem rubrica |
| 13 | Plano de estudos | 6 | Bem detalhado; leitura não agendada, contradições (Dia 5, 7, 29), intercalação não fornecida |
| 14 | Autonomia | 4 | Sem áudio na edição auditada (áudio complementar na corgly.app previsto); recursos = um arquivo arquivado + categorias genéricas |
| 15 | Precisão científica | 7 | Linguagem cautelosa; descrições imprecisas (F78, F84, F11, F93) |
| 16 | Bibliografia | 4 | Títulos sem acentos, "e" em vez de "y", links para API JSON, fontes não citadas |
| 17 | Clareza editorial | 7 | Voz coerente; "Nota del libro" sobrecarregada (53 ocorrências) |
| 18 | Capa | 6 | Título forte; tagline ilegível em miniatura; nada mostra ES→PT; resolução baixa |
| 19 | Identidade visual | 7 | Paleta e tipografia coerentes; cores sem semântica estável |
| 20 | Ilustrações | 3 | Só 6 objetos e uma capa em 179 páginas; nenhuma pessoa ou cena no miolo; 29 páginas seguidas sem imagem; sobreposição em IMG07 |
| 21 | Diagramas | 4 | IMG01 risca formas corretas; IMG05 com erro; texto de 5–6 pt; texto rasterizado |
| 22 | Legibilidade | 6 | Corpo bom; legendas e textos internos das figuras pequenos |
| 23 | Diagramação | 5 | 12 páginas com mais da metade vazia; título órfão; listas partidas |
| 24 | Navegação | 6 | Bookmarks e índice OK; nenhum link de [Fn], exercício↔solução ou capítulo |
| 25 | Acessibilidade | 2 | PDF não marcado, sem alt text, figuras sem texto real, sem `lang` PT |
| 26 | Acabamento técnico | 5 | Fontes embutidas; sem XMP; hifenização PT com regras do espanhol |
| 27 | Adequação ao público | 8 | Bem calibrado para falso principiante hispanofalante |
| 28 | Valor entregue | 6 | Conteúdo útil; perde valor sem áudio e com os erros acima |

### C.3 Matriz de defeitos (índice)
Classificação: **EC** erro confirmado · **IC** inconsistência confirmada · **LP** lacuna pedagógica demonstrável · **RR** risco relevante · **MR** melhoria recomendada · **VE** exige validação externa.

| ID | Pri. | Cl. | Onde | Resumo |
|---|---|---|---|---|
| IMG-01 | P0 | EC | p.9, IMG01, cap. 0 | Letras que mudam aparecem **riscadas** (tachado) em vez de sublinhadas; categorias incoerentes |
| FON-01 | P0 | EC | p.40 (ME4 cap. 2), p.50 (solução) | [papew], [sow], [mew] com vogal fechada: [sow] = *sou*, [mew] = *meu* |
| PUB-01 | P0 | — | p.3, `research.md` §Pendiente | Sem revisão nativa PT-BR nem de espanhol: condição de publicação |
| GRAM-01 | P1 | EC | p.118, p.121, p.126, p.127 | Proíbe *O banco é perto*, que é natural no PB |
| FON-02 | P1 | EC | p.27; Anexo B p.169 | "*nome* … la *n* se pronuncia" (a palavra tem *m*) |
| FON-03 | P1 | EC | p.40; IMG05 p.46 | "la z … suenan [z]" sem restrição; *z* final soa [s]/[ʃ] |
| FON-04 | P1 | RR | p.27; p.31; Anexo B p.169 | Pista ie/ue→vogal aberta contradita por *novo*, *fogo*, *jogo*, *ovo*, *corpo* |
| LEX-01 | P1 | RR | p.8; p.42; p.51; Anexo B p.169 | *ll*→*ch* só vale no início da palavra |
| LEX-02 | P1 | EC | p.66 | "*jeito* funciona casi siempre con *ter*" |
| LEX-03 | P1 | RR | p.19; p.55; p.60; Anexo A p.166 | *presunto* "no es el jamón curado": no Brasil o curado é *presunto cru* |
| TRAD-01 | P1 | RR/VE | p.139 | *Fica reto e depois à direita* ≠ "Sigue recto" |
| PRAG-01 | P1 | RR | p.28 | *gostosa* dito de pessoa tem sentido sexual; o livro não avisa |
| IMG-02 | P1 | EC | p.46, IMG05 | *cidade* "suena che"; "y de Río"; "no una rr"; ficha "j y ch" sem *ch* |
| IMG-03 | P1 | EC | p.80, IMG08 | "puder ," (espaço antes da vírgula) |
| EXE-01 | P1 | LP | p.24 vs p.28 | ME2 do cap. 1 pede *novo/nova* antes da metafonia |
| EXE-02 | P1 | LP | p.81 vs p.82 | ME1 do cap. 5 pede formas antes de "Cómo se forma" |
| EXE-03 | P1 | LP | caps. 5–7 | Pretérito perfeito regular nunca ensinado, mas exigido |
| AVA-01 | P1 | EC/IC | p.15, p.19, p.151, p.158, p.165 | Avaliação A/B não comparável; conflito sobre quando fazer A |
| PLAN-01 | P1 | IC | p.152 (Dia 5) | Objetivo impossível: *sede* e *olho* não têm pista escrita |
| PLAN-02 | P1 | LP | p.146–159 | Leitura dos capítulos não agendada nos 30 dias |
| PLAN-03 | P1 | LP | p.156 (Dia 21) | Intercalação anunciada, conjunto misto não fornecido |
| EST-01 | P1 | IC | 53 ocorrências; p.2, p.6 | "Nota del libro" marca fatos linguísticos e conselhos, contra a própria definição |
| DES-01 | P1 | RR | p.101, 109, 112, 122, 123 | Formas erradas no mesmo estilo (teal itálico) das corretas |
| REF-01 | P1 | EC | Anexo E p.172–179 | Títulos sem diacríticos, "e" português, links para API JSON, F55/F57/F58/F59 não citadas |
| REF-02 | P1 | RR/VE | p.7, 25, 41, 47, 147 | Números/afirmações com fonte fraca ou descrição imprecisa |
| A11Y-01 | P1 | EC | PDF inteiro | Não marcado, sem alt text, texto de figura rasterizado e com 5–6 pt, sem `lang="pt-BR"` |
| COM-01 | P1 | LP | capa p.1; p.3; p.24; p.30; p.37; p.160; Anexo C | Edição auditada sem áudio; integrar o áudio complementar da corgly.app (decisão do autor) |
| LAY-01 | P1 | EC | p.18, 32, 90, 105, 125, 163, 45, 79, 172, 7–8, 60–61, 118 | Páginas quase vazias, título órfão, listas partidas, caixa vazia |
| ESP-01 | P2 | EC | p.6, 12, 29, 58, 79, 148 | Espanhol: "Tres acuerdos" (são 5), translinguaje, "de a un", "hasta el viernes", "al-CO-ol", "creen dar" |
| ESP-02 | P2 | IC | todo o livro | Aspas retas "…" misturadas com «…» (~85 pares × ~135 pares) |
| ESP-03 | P2 | RR | p.46, 113, 132, 137 | "Río" ambíguo (Rio de Janeiro × Río de la Plata) |
| FON-05 | P2 | RR | p.37, IMG04 p.36 | *lã/lá*: "lo que cambia es la nariz" omite o fechamento de [ɐ̃] |
| FON-06 | P2 | EC | p.36 | *muito* "no se escriba ninguna m": a palavra começa por *m* |
| FON-07 | P2 | IC | caps. 1–2 | Sistema de transcrição misto ([r] para tepe, sem acento tônico) |
| GRAM-02 | P2 | RR | p.78, p.80 | Lista de gatilhos do futuro de subjuntivo apresentada como fechada ("estos cinco") |
| GRAM-03 | P2 | IC | p.82 × p.115 | "pretérito perfecto" × "pretérito simple" para a mesma forma |
| GRAM-04 | P2 | RR | p.68 | "*Ninguém* lleva la negación delante" contradiz *Ninguém sabe* |
| GRAM-05 | P2 | IC | p.145 | Solução de "Qué dirías" 6: "correo formal → *você*" |
| LEX-04 | P2 | IC | p.64 | *embora* classificado em gaveta errada |
| LEX-05 | P2 | VE | p.55, 56, 58, 61, 70, 74 | Frases pouco naturais (*corrigir a prova* com borracha, *embaraçada*, *tem sintoma*) |
| EXE-04 | P2 | EC | p.123/127; p.106; p.92 | Item com duas armadilhas; soluções com ruído ou sem explicação |
| IMG-04…IMG-11 | P2 | vários | IMG02–IMG12 | Ver Seção P |
| CAP-01 | P2 | MR | p.1 | Capa: tagline ilegível, sem marca ES→PT, artefato, 832×1248 px |
| DES-02 | P2 | IC | todo o livro | Componentes sem semântica estável (amarelo = exercício e nota) |
| DES-03 | P2 | RR | p.8, 34 e outras | Palavras espanholas citadas no mesmo estilo das portuguesas |
| PLAN-04 | P2 | IC | p.151–158 | Dia 7, Dia 21, Dia 29; dias em blocos de texto corrido |
| EST-02 | P2 | IC | p.2–3 | Créditos: "el puente" não aparece; sem copyright/edição; IA nas imagens não explicitada |
| EST-03 | P3 | IC | `outline.md`, `images-plan.md` | Documentos internos desatualizados |
| NAV-01 | P2 | MR | PDF | Sem links [Fn]→Anexo E, exercício↔solução, "capítulo N"→capítulo |
| REF-03 | P2 | MR | Anexo E | 15 entradas de Wikipedia/Wiktionary sustentam regras linguísticas |
| PED-01 | P2 | MR | início de cada capítulo | Sem objetivos "al terminar podrás…" ligados a exercícios |
| PED-02 | P2 | LP | ver J.3 | Lacunas: números, *seu/dele*, *-am*, presente de subjuntivo |
| VIS-00 | P1 | LP | miolo inteiro (p.5–179) | 1 figura a cada 14,5 p; 29 p seguidas sem imagem; nenhuma pessoa/cena; livro maçante |
| VIS-01 a VIS-04 | P1 | LP | sistema visual | Falta guia de estilo, elenco recorrente, ícones e componentes visuais |
| VIS-05 | P1 | — | `../corgly-desktop/public/` | Inventariar e mapear o banco Corgly às palavras do livro |
| VIS-06 | P1 | RR | geração com Codex/Grok | Regras para imagens consistentes, sem texto gerado, registradas |
| VIS-07 / VIS-08 | P1 | LP | caps. 0–9 e anexos | Plano de 71 entradas de imagem com função didática |
| VIS-09 / VIS-10 | P1 | — | `images-plan.md`; QA | Contrato de figuras e controle de qualidade de cada imagem |
| EST-07 | P2 | MR | cap. 7 (p.108–128) | 21 páginas; metade não é "trampa pequeña" |
| EST-08 | P2 | MR | 10 rotinas | Parágrafo-padrão com [F78][F79][F80] repetido em todos os capítulos |
| J.5 | P2 | MR | novo Anexo F | Material imprimível (folhas de avaliação, tracker, cartões ilustrados) |
| VIS-11 | P1 | LP | diagramação | Ritmo visual: ≤ 3 páginas seguidas sem elemento visual |
| VIS-12 | P2 | MR | índice, aberturas, cabeçalhos, soluções, créditos, fecho | Legenda visual, índice ilustrado, páginas de solução reconhecíveis, página final |
| TRAD-05 | P2 (com itens EC/RR) | EC/IC/RR | 31 pares PT/ES (F.2) | *Chamei ela* ≠ telefonar; «vale» peninsular; *acordar* glosado como «levantarse»; calcos «¿Es eso?», «Todo.»; frases pouco naturais |
| W | P1 | — | geração de imagens | Fluxo imagegen do Codex CLI + manifesto de 111 imagens (Apêndice 1) |
| DES-04 | P3 | MR | mancha de texto | Justificado com linhas frouxas |
| P3-xx | P3 | MR | ver Seção Q.5 e K.4 | Refinamentos |

---

## SEÇÃO D — Correções linguísticas específicas em português do Brasil

### GRAM-01 · P1 · EC — "O banco é perto" tratado como erro
- **Onde:** `07-trampas-pequenas.md`, seção "*Ser*, *estar* y *ficar*" (p.118); Mini ejercicio 6, item 3 (p.121) e solução (p.126); "Cuatro frases tuyas" — solução (p.127).
- **Evidência:** «"El banco queda cerca" no se dice *O banco é perto*. *O banco está perto* se entiende, y lo oirás; la forma de todos los días para «queda» es *fica*.» / Solução 3: «*fica*. «Queda» es *ficar*, no *ser*.» / Critério: «la primera lleva *fica*, no *é*».
- **Problema:** *É perto*, *é longe*, *o banco é perto da praça* são correntes no português do Brasil falado. O livro proíbe uma forma natural e a solução rejeita uma resposta correta.
- **Correção (texto em espanhol para a p.118):**
  > Para decir dónde queda un lugar, lo más frecuente es *ficar*: *O banco fica perto daqui.* En la conversación también oirás *O banco é perto* y *É longe?*, y son naturales. Lo que no conviene es traducir «queda» palabra por palabra: *ficar* es el verbo que más te va a servir.
- **Exercício:** substituir o item 3 do Mini ejercicio 6 por um que só admita *ficar*: `3. Vou __________ em casa hoje. Quiero decir «quedarme». (*ser* / *ficar*)` → solução `*ficar*: *Vou ficar em casa hoje.* «Quedarse» es *ficar*.`
- **"Cuatro frases tuyas":** critério passa a «la primera lleva *fica* (también vale *é*)…».
- **Arquivos impactados:** `07-trampas-pequenas.md`; `00-ya-sabes-mucho-portugues.md` (Soluciones, diagnóstico item 2, p.19: aceitar também *O banco é perto*); `anexos.md` (Anexo D, linha *ser, estar, ficar* — manter *O banco fica perto* sem dizer que *é* é errado); `09-plan-de-30-dias.md` Dia 20 ("Producción: *O banco fica perto*" pode ficar) e Dia 30 (modelo *O mercado fica perto* + aceitar *é perto*).
- **Aceitação:** nenhuma ocorrência de "no se dice *O banco é perto*" ou equivalente; nenhuma solução rejeita *é perto*; item 3 tem resposta única.

### LEX-02 · P1 · EC — *jeito* "casi siempre con *ter*"
- **Onde:** `04-palabras-que-no-adivinas.md`, "Objetos, lugares y maneras" (p.66).
- **Evidência:** «Fíjate en *jeito*: funciona casi siempre con el verbo *ter*.»
- **Problema:** falso. *Dar um jeito*, *de jeito nenhum*, *desse jeito*, *do jeito que* são tão ou mais frequentes.
- **Correção:**
  > *Jeito* casi nunca va solo: se aprende en bloques. *Tem jeito?* (¿Tiene arreglo?), *dar um jeito* (arreglárselas, encontrar la manera), *de jeito nenhum* (de ninguna manera), *desse jeito* (así).
- **Impacto:** cartões de recuperação do cap. 4 (p.73) e Dia 11 não mudam; incluir os blocos na revisão nativa.
- **Aceitação:** a frase "casi siempre con el verbo *ter*" não existe mais; há ≥3 blocos com glosa.

### LEX-03 · P1 · RR — *presunto* e o presunto cru
- **Onde:** cap. 3 "Comida, animales y objetos" (p.55); cena da lanchonete (p.60); Anexo A (p.166); Soluções do cap. 0 (p.19); cap. 8 (p.139).
- **Evidência:** «No es el jamón curado. Si buscas ese, mira la palabra del menú en lugar de dar por bueno *presunto*.» / Anexo A, "No significa: … ni el jamón curado".
- **Problema:** no Brasil o jamón curado costuma aparecer como *presunto cru* (ou *presunto parma*). Dizer que *presunto* "no es el curado" sem isso leva o leitor a não reconhecer o item no cardápio.
- **Correção (p.55):**
  > Nota del libro: en Brasil, *presunto* a secas es el jamón cocido del sándwich. El jamón curado suele aparecer en la carta como *presunto cru*.
- **Anexo A:** coluna "Significa": «jamón cocido (el curado es *presunto cru*)»; coluna "No significa": «supuesto (el adjetivo español)».
- **Aceitação:** *presunto cru* aparece no cap. 3 e no Anexo A; marcado como VE na lista de revisão nativa.

### TRAD-01 · P1 · RR/VE — "Fica reto e depois à direita"
- **Onde:** cap. 8, "Cuatro intercambios — Pedir ayuda" (p.139).
- **Evidência:** «*Fica reto e depois à direita.* (Sigue recto y después a la derecha.)»
- **Problema:** para dar direções, o natural é o imperativo coloquial (*segue*, *vira*); *fica reto* não corresponde a "sigue recto" e é pouco natural. A glosa não traduz o português dado.
- **Correção:** `*Segue reto e depois vira à direita.* (Sigue recto y después gira a la derecha.)` — a linha seguinte (*Reto, e depois à direita. Perto da praça.*) pode ficar.
- **Impacto:** Dia 24 (p.157) cita esse intercâmbio; nada mais muda.
- **Aceitação:** a frase nova entra na revisão nativa com a observação "imperativo coloquial dirigido a *você*".

### PRAG-01 · P1 · RR — *gostosa*
- **Onde:** cap. 1, "Metafonía" (p.28).
- **Evidência:** «*gostoso* (sabroso) con *o* cerrada, pero *gostosa* (sabrosa) con *o* abierta.»
- **Problema:** dito de uma pessoa, *gostosa/gostoso* tem sentido sexual. O próprio livro já evita *pau* pelo mesmo motivo (p.35); falta coerência.
- **Correção:** manter o par e acrescentar:
  > Ojo: dicho de una persona, *gostoso* y *gostosa* tienen un sentido sexual. Para practicar la vocal, úsalos con comida: *A comida está gostosa.*
- **Aceitação:** aviso presente; o exemplo de prática é sobre comida.

### LEX-05 · P2 · VE — frases pouco naturais (submeter à revisão nativa com estas propostas)
| Página | Original | Problema | Proposta |
|---|---|---|---|
| 55 | *Preciso de uma borracha para corrigir a prova.* (…para corregir el examen.) | Com borracha se *apaga*; "corrigir a prova" é tarefa do professor | *Preciso de uma borracha para apagar isso.* (Necesito una goma para borrar esto.) |
| 61 | b. *Preciso de uma ___ para corrigir o caderno.* | Mesma colocação estranha | b. *Errei a conta. Preciso de uma ___.* |
| 56 | *Fiquei embaraçada com o que disse.* | *Embaraçada* é menos frequente no PB que *com vergonha*; falta sujeito em "o que disse" | Manter *embaraçada* como verbete (é o falso amigo), mas o exemplo: *Fiquei embaraçada com o que eu disse.* + nota «En la conversación es más frecuente *fiquei com vergonha*.» |
| 58 | *Ele tem sintoma de gripe.* | Mais natural no plural / com *estar com* | *Ele está com sintomas de gripe.* (Tiene síntomas de gripe.) — a frase continua servindo para ouvir *sin-TO-ma* |
| 74 | 1. *Não encontrei minha ___. (silla)* | Semanticamente estranho | 1. *Puxa uma ___ e senta aqui.* (silla) — solução *cadeira* |
| 60 | d. *No Brasil, o meu ___ é o nome que meus amigos usam.* | Construção artificial | d. *Meu nome é Roberto, mas meu ___ é Beto.* — solução *apelido* |

**Aceitação:** cada linha tem decisão registrada da revisão nativa (manter/substituir).

---

## SEÇÃO E — Correções do espanhol

### ESP-01 · P2 · EC — erros pontuais
| ID | Página | Original | Correção | Motivo |
|---|---|---|---|---|
| ESP-01a | 6 | «Tres acuerdos, para leerlo como un manual.» | «Cinco acuerdos, para leerlo como un manual.» | A seção lista cinco itens (Intenta antes de mirar; Nota del libro; Las marcas; Los ejemplos; Cómo sabes que avanzas). Se EST-01 mudar a marca "Nota del libro", reconte. |
| ESP-01b | 12 | «(lo que se llama translinguaje)» | «(lo que se llama translenguaje)» | "Translinguaje" é decalque do português *translinguagem*; o termo usual em espanhol é *translenguaje*. |
| ESP-01c | 29 | «la pronunciación se enseña mejor de a un rasgo» | «la pronunciación se enseña mejor rasgo por rasgo» | "De a un" é regionalismo (Río de la Plata), fora do tuteo neutro definido em `outline.md`. |
| ESP-01d | 79 | «(Quien quiera participar, tiene que inscribirse hasta el viernes.)» | «(Quien quiera participar tiene que inscribirse a más tardar el viernes.)» | "Hasta el viernes" como prazo é ambíguo (em várias regiões significa "não antes de sexta"); também retire a vírgula entre sujeito e verbo. |
| ESP-01e | 58 | «En español la norma la pone al final, *al-co-HOL*, aunque mucha gente dice *al-CO-ol*.» | «En español la fuerza va al final: *al-co-HOL* (en el habla suele sonar *al-COL*).» | A pronúncia corrente reduz o hiato mantendo a tônica final; "al-CO-ol" não é a variante habitual. Marcar VE (revisor de espanhol). Atualizar Anexo B (p.170). |
| ESP-01f | 148, 164 | «más corrección de la que los profesores creen dar [F89]» | «más corrección de la que sus profesores consideran conveniente [F89]» — **depois** de conferir o resumo de F89 (N.2) | "Creen dar" é ambíguo (acreditam que dão? que deveriam dar?). |
| ESP-01g | 59 (texto), 60 | «En una lanchonete…» | «En una *lanchonete* (un local de comidas rápidas)…» | Palavra portuguesa sem glosa no texto explicativo. |

### ESP-02 · P2 · IC — aspas
- **Evidência:** ~85 pares de aspas retas `"…"` (170 caracteres) e ~135 pares de angulares `«…»` com a mesma função (glosa ou palavra citada), às vezes na mesma página (ex.: p.54 «polvo» × p.55 "cachorro").
- **Correção:** padronizar **todas** as aspas do texto em espanhol para `«…»` (primeiro nível) e `“…”` (segundo nível). Dentro de frases em **português**, usar `“…”` (convenção brasileira): p.138 *Eu disse «amanhã», não «hoje»* → *Eu disse “amanhã”, não “hoje”*; *Se diz «janela»* → *Se diz “janela”*.
- **Atenção:** não toque nas aspas de atributos HTML (`class="en-una-frase"`).
- **Aceitação:** `grep -c '"' *.md` só encontra atributos HTML; nenhuma `«` dentro de trecho em português.

### ESP-03 · P2 · RR — "Río"
- **Onde:** IMG05 p.46 («j como la y de Río»), IMG11 p.132 («Sur, Nordeste, Norte y Río»), p.113 («Vivo en Río»), p.137 («alguien de Río o de Recife»).
- **Problema:** o livro usa "Río" tanto para Rio de Janeiro quanto para Río de la Plata.
- **Correção:** "Río de Janeiro" por extenso na primeira menção de cada capítulo e em todas as figuras; "Río de la Plata" sempre completo. Em IMG05: «como la *y* del Río de la Plata».
- **Aceitação:** `grep -n 'Río\b' *.md` sem ocorrência isolada ambígua; figuras regeneradas.

### ESP-04 · P3 · MR — regionalismos sem nota
*bolo* → «pastel» (p.96) é «torta», «tarta» ou «queque» conforme a região; *celular*/*computadora* (p.69, p.56) são latino-americanos. Não exige nota (o leitor espanhol entende), mas em *bolo* acrescente «(pastel, torta o tarta, según dónde vivas)» na primeira ocorrência.

---

## SEÇÃO F — Correções de traduções

| ID | Página | Par atual | Problema | Correção |
|---|---|---|---|---|
| TRAD-01 | 139 | *Fica reto e depois à direita.* / Sigue recto y después a la derecha. | Ver Seção D | *Segue reto e depois vira à direita.* / Sigue recto y después gira a la derecha. |
| TRAD-02 | 14 | *Pode repetir, por favor?* (¿Puede repetir, por favor?) ao lado de *Você pode me ajudar?* (¿Puedes ayudarme?) | *Pode* sem sujeito é neutro; a glosa em *usted* sugere que é forma de respeito | (¿Puedes repetir, por favor?) e acrescentar uma vez: «Sin *você*, *Pode…?* sirve tanto para tú como para usted.» (o cap. 8, p.138, já diz isso: unificar) |
| TRAD-03 | 116 | *tomei café* = «he desayunado» | *Tomar café* também é literalmente "tomar café" | «*tomei café* (o *tomei café da manhã*): en Brasil, *tomar café* también es desayunar» |
| TRAD-04 | 79 | ver ESP-01d | — | — |

Não altere glosas corretas só porque existe outra possibilidade.

---

### F.2 · TRAD-05 · P2 — Tabela final de traduções e naturalidade (segunda leitura de todas as 338 frases com glosa)
Nesta terceira análise, todas as frases portuguesas com glosa espanhola dos capítulos e anexos foram lidas de novo. A tabela abaixo é **completa**: as linhas não citadas aqui foram consideradas corretas e naturais e **não devem ser alteradas**. Aplique cada linha exatamente; as marcadas VE entram na revisão nativa com a proposta já escrita.

| # | Pág. | Original (PT · ES) | Problema | Corrigido (PT · ES) | Cl. |
|---|---|---|---|---|---|
| 1 | 139 | *Fica reto e depois à direita.* · (Sigue recto y después a la derecha.) | *Fica reto* não é como se dão direções; o ES não traduz o PT | *Segue reto e depois vira à direita.* · (Sigue recto y después gira a la derecha.) | RR/VE |
| 2 | 97 | *Chamei ela na segunda.* · (La llamé el lunes.) | *Chamar* não é telefonar; o próprio livro ensina *ligar para* (p.121). O leitor aprende o sentido errado | *Convidei ela pra festa.* · (La invité a la fiesta.) — mantém *ela* como objeto | EC |
| 3 | 133 | «*tá* … funciona como "vale" o "de acuerdo"» | "Vale" é da Espanha (o próprio livro diz isso na p.73); o livro adota tuteo neutro latino-americano | «funciona como «de acuerdo» o «está bien» (en España, «vale»)» | IC |
| 4 | 133, 144 | *Tá, eu faço.* · (Vale, lo hago yo.) | Idem | (De acuerdo, lo hago yo.) | IC |
| 5 | 139 | *Tá. Obrigado.* · (Vale. Gracias.) | Idem | (De acuerdo. Gracias.) | IC |
| 6 | 145 | Rotina: «*Tá* es *está* y también «vale»» | Idem | «*Tá* es *está* y también «de acuerdo»» | IC |
| 7 | 109 | *Amanhã a gente vai acordar cedo.* · (Mañana vamos a levantarnos temprano.) | O cap. 3 ensina *acordar* = despertar(se) (p.56); a glosa "levantarse" confunde com *levantar* | (Mañana vamos a despertarnos temprano.) | IC |
| 8 | 116 | *Não gosto de acordar cedo. Eu também não.* · (No me gusta levantarme temprano. Yo tampoco.) | Idem | (No me gusta despertarme temprano. Yo tampoco.) | IC |
| 9 | 115 | *Fiz o almoço.* · (Hice la comida.) | *Almoço* é almoço; "la comida" = almoço só em algumas regiões; o livro usa "almuerzo" em todo lugar | (Hice el almuerzo.) | RR |
| 10 | 139 | *Tudo. E você?* · (Todo. ¿Y tú?) | "Todo." sozinho não é resposta natural em espanhol | (Todo bien. ¿Y tú?) | EC |
| 11 | 138 | *É isso mesmo?* *Isso. É isso mesmo.* · (¿Es eso? Sí. Es eso.) | Calco; em espanhol confirma-se com "¿Es así?" / "Así es" | (¿Es así? Sí, así es.) | EC |
| 12 | 140 | *Às dez. É isso mesmo?* · (A las diez. ¿Es eso?) | Idem | (A las diez. ¿Es así?) | EC |
| 13 | 140 | *Isso. Até amanhã.* · (Eso. Hasta mañana.) | "Eso." é regional; neutro: "Exacto." | (Exacto. Hasta mañana.) | P3 |
| 14 | 140 | *Queria, mas não posso. Fica para a próxima.* · (Quería, pero no puedo. Queda para la próxima.) | "Queda para la próxima" soa a calco; a recusa cortês em espanhol usa condicional | (Me gustaría, pero no puedo. Lo dejamos para la próxima.) — o texto explicativo seguinte continua citando *Queria, mas não posso* | RR |
| 15 | 42 | *Hoje chove bastante.* · (Hoy llueve mucho.) | Para chuva que está acontecendo, o PB usa *estar* + gerúndio; o presente simples soa a previsão ou texto escrito | *Hoje está chovendo muito.* · (Hoy está lloviendo mucho.) — continua servindo para *ch* | VE |
| 16 | 44 | *Água fria, por favor.* · (Agua fría, por favor.) | No Brasil pede-se *água gelada*; *água fria* soa a "água da torneira" | *Uma água gelada, por favor.* · (Un agua fría, por favor.) — continua servindo para o *g* de *água* | VE |
| 17 | 57 | *Todo dia eu tomo leite com café.* · (Todos los días tomo leche con café.) | A colocação corrente é *café com leite* | *Todo dia eu tomo café com leite.* · (Todos los días tomo café con leche.) | VE |
| 18 | 15 | *Onde fica o banheiro?* · (¿Dónde queda el baño?) | Em espanhol pergunta-se "¿Dónde está el baño?" | (¿Dónde está el baño?) — o PT fica igual | P3 |
| 19 | 135 | *Vou ali rapidinho.* · (Voy allí un momento.) | "Voy allí un momento" não é natural | (Voy aquí cerca un momentito.) | P3 |
| 20 | 135, 145 | *Já volto, é rapidinho.* / *Espera um minutinho, é rapidinho.* · (…es un momento.) | Repete "momento"; perde o diminutivo que é o tema da seção | (Ya vuelvo, es rapidito.) / (Espera un momentito, es rapidito.) | P3 |
| 21 | 86 | *Ótimo.* · (Estupendo.) | "Estupendo" é mais peninsular | (¡Genial!) | P3 |
| 22 | 130 | *Vocês querem sair?* · (¿Queréis salir?) | Está na nota para a Espanha, mas o leitor latino-americano também lê | (¿Queréis salir? / ¿Quieren salir?) | P3 |
| 23 | 113 | *Moro no Rio.* · (Vivo en Río.) | Ambíguo com o Río de la Plata (ESP-03) | (Vivo en Río de Janeiro.) | RR |
| 24 | 45 | *O pneu furou.* · (Se pinchó el neumático.) | Muito regional | (Se pinchó la llanta / el neumático.) | P3 |
| 25 | 56 | *Fiquei embaraçada com o que disse.* | Ver LEX-05 | *Fiquei embaraçada com o que eu disse.* + nota «*Fiquei com vergonha* es más frecuente.» | VE |
| 26 | 55, 61 | *Preciso de uma borracha para corrigir a prova / o caderno.* | Ver LEX-05 | *Preciso de uma borracha para apagar isso.* · (Necesito una goma para borrar esto.) | VE |
| 27 | 58 | *Ele tem sintoma de gripe.* · (Tiene un síntoma de gripe.) | Ver LEX-05 | *Ele está com sintomas de gripe.* · (Tiene síntomas de gripe.) | VE |
| 28 | 79 | (…tiene que inscribirse hasta el viernes.) | Ver ESP-01d | (…tiene que inscribirse a más tardar el viernes.) | RR |
| 29 | 14 | *Pode repetir, por favor?* · (¿Puede repetir, por favor?) | Ver TRAD-02 | (¿Puedes repetir, por favor?) | P3 |
| 30 | 116 | *tomei café* = «he desayunado» | Ver TRAD-03 | «*tomei café* (o *tomei café da manhã*)» | P3 |
| 31 | 138 | *Eu disse «amanhã», não «hoje».* / *Se diz «janela».* | Aspas espanholas dentro do português | *Eu disse “amanhã”, não “hoje”.* / *Se diz “janela”.* | P3 |

**Reflexos obrigatórios:** linhas 3–6 aparecem também nas soluções e na rotina do cap. 8 (já listadas); as frases portuguesas das linhas 11–14 são citadas nos Dias 25 e 26 (p.157) e no Anexo D — o português não muda, só confira se alguma glosa espanhola foi copiada para lá; *Chamei ela* (linha 2) só ocorre uma vez. As frases portuguesas novas (1, 2, 15, 16, 17, 25–27) entram em `revision-nativa.csv` (S.4) e no roteiro de áudio (J.4.2).

---

## SEÇÃO G — Correções fonéticas e fonológicas

### FON-01 · P0 · EC — transcrições que viram outras palavras
- **Onde:** `02-nasales-y-sonidos-nuevos.md`, Soluciones, "Mini ejercicio 4" (p.50); o exercício está na p.40.
- **Evidência:** «**Mini ejercicio 4:** [braziw], [papew], [finaw], [sow], [mew].»
- **Problema:** pelo próprio sistema do livro (p.23: «[e] y [o] son las vocales cerradas. [ɛ] y [ɔ] son las abiertas»), *papel*, *sol* e *mel* têm vogal **aberta**. [sow] é a transcrição de *sou* e [mew] a de *meu*: a solução ensina pronúncias erradas que coincidem com outras palavras.
- **Correção:** `**Mini ejercicio 4:** [braˈziw], [paˈpɛw], [fiˈnaw], [ˈsɔw], [ˈmɛw]. Ojo con la vocal: en *papel*, *sol* y *mel* es abierta. [sow] sería *sou* y [mew] sería *meu*.`
- **Impacto:** se adotar FON-07 (marca de tônica), aplique em todo o livro.
- **Aceitação:** nenhuma ocorrência de `[papew]`, `[sow]`, `[mew]` no projeto.

### FON-02 · P1 · EC — *nome* tem *m*
- **Onde:** cap. 1, "Pistas ortográficas" (p.27); Anexo B, "Pistas ortográficas para las vocales" (p.169).
- **Evidência:** «En *nome* (nombre) esa *o* es cerrada y la *n* se pronuncia.» / «*nome* (nombre: *o* cerrada, la *n* se pronuncia)».
- **Correção:** «En *nome* (nombre) esa *o* es cerrada y la *m* se pronuncia.» (Opcional, VE: «En casi todo Brasil esa *o* suena además un poco nasal por la *m* que sigue.»)
- **Aceitação:** as duas ocorrências corrigidas.

### FON-03 · P1 · EC — regra da *z*
- **Onde:** cap. 2, "s y z" (p.40); IMG05 (p.46).
- **Evidência:** «En portugués, la z y la s sola entre vocales suenan [z]…»
- **Problema:** a frase vale para *z* inicial e intervocálica; no fim da palavra a *z* soa [s] (e [ʃ] no Rio de Janeiro): *feliz*, *vez*, *rapaz*, *nariz* — duas destas palavras aparecem no próprio livro (p.45 e p.57).
- **Correção:**
  > En portugués, la *z* al principio de palabra o entre vocales, y la *s* sola entre vocales, suenan [z], con vibración en la garganta, como el zumbido de una abeja: *zero*, *casa*, *doze*. Al final de palabra, la *z* suena como una *s*: *feliz*, *vez*, *nariz* (en Río de Janeiro y otras zonas, como [ʃ]); si la palabra siguiente empieza por vocal, vuelve a sonar [z]: *feliz aniversário*. La *ss* y la *ç* suenan siempre [s], sin vibración [F11].
- **Também:** p.41 «los estudios con hispanohablantes encuentran» → «un estudio con hispanohablantes encontró» (só há F11).
- **Aceitação:** a regra cita a posição; *rapaz* e *nariz* não contradizem o texto.

### FON-04 · P1 · RR — pista ie/ue → vogal aberta
- **Onde:** cap. 1, "Pistas ortográficas" (p.27, tabela); "Lo que ya sabes" (p.31); Anexo B (p.169).
- **Evidência:** «**Donde el español tiene diptongos con *ie* y *ue*, el portugués suele tener *e* y *o* abiertas.**» — e na p.28 o mesmo capítulo usa *novo* (nuevo) com *o* fechada.
- **Problema:** a pista falha justamente em masculinos terminados em *-o*: *novo*, *fogo* (fuego), *jogo* (juego), *ovo* (huevo), *corpo* (cuerpo), *medo* (miedo) têm vogal fechada. O leitor vê a contradição sem explicação.
- **Correção (substituir o parágrafo da pista):**
  > **Donde el español tiene *ie* o *ue*, el portugués suele tener *e* u *o* abiertas, sobre todo si la palabra termina en *-e* o en *-a*:** *quero*, *festa*, *dorme*, *pode*, *forte*, *porta*. En las palabras que terminan en *-o* la pista falla a menudo: *novo* (nuevo), *fogo* (fuego), *jogo* (juego), *ovo* (huevo) y *corpo* (cuerpo) tienen *o* cerrada. Es la metafonía que verás más abajo: en *nova*, *jogos* o *corpos* la *o* se abre.
- **Impacto:** Anexo B (linha correspondente: acrescentar coluna "Falla en" com *novo, fogo, ovo*); "Lo que ya sabes" (p.31); solução 8.3 (p.33) segue válida.
- **Aceitação:** o capítulo não apresenta a pista sem o limite; *novo* deixa de ser contraexemplo silencioso. Itens novos entram na revisão nativa.

### FON-05 · P2 · RR — *lã* × *lá*
- **Onde:** p.37 e IMG04 (p.36).
- **Evidência:** «La lengua y los labios hacen casi lo mismo en las dos; lo que cambia es la nariz.»
- **Correção:** «La lengua y los labios hacen casi lo mismo; lo que más cambia es la nariz. En *lã*, además, la boca se abre un poco menos que en *lá*.» (VE)

### FON-06 · P2 · EC — *muito*
- **Onde:** p.36. **Evidência:** «*muito* (mucho): suena nasal aunque no se escriba ninguna m o n que lo anuncie.»
- **Correção:** «*muito* (mucho): suena nasal aunque después de la vocal no haya ninguna *m* ni *n*. Es un caso casi único: apréndelo como palabra suelta.»

### FON-07 · P2 · IC — sistema de transcrição
- **Problema:** mistura IPA e aproximações: [r] (que no IPA é vibrante múltipla) para tepe em [abistratu] (p.44); [h] para *r* forte; nenhuma marca de tônica; "una *a* suave" para [ɐ].
- **Correção:** declarar na p.23 que as transcrições são **aproximadas** e fixar: [ɾ] para *r* simples, [h] para *r* forte, [ˈ] antes da sílaba tônica em palavras de 2+ sílabas. Revisar todas: [braˈziw], [ˈkaza], [ˈkasa], [ˈdosi], [ˈdozi], [ˈtʃia], [siˈdadʒi], [ˈnojtʃi], [ˈnomi], [miˈninu], [kuˈmida], [ˈhitʃimu], [adʒivoˈgadu], [piˈnew], [abisˈtɾatu], [bẽj].
- **Aceitação:** script de T.2 lista todas as transcrições; cada uma segue a convenção declarada.

### FON-08 · P3 · MR — variação regional das átonas finais
p.28–29: acrescentar uma frase: «En partes del Sur, la *e* final se mantiene más cerca de [e]: si la oyes así, no es un error.»

### FON-09 · P2 · IC — "seis ajustes"
p.46: «El tablero junta los seis ajustes de este capítulo» — o capítulo trata nove tópicos. Corrigir para «El tablero junta seis de los ajustes de este capítulo».

---

## SEÇÃO H — Correções gramaticais e lexicais

### LEX-01 · P1 · RR — *ll* → *ch*
- **Onde:** cap. 0, mapa (p.8); cap. 2, "j y ch" (p.42); solução da rotina do cap. 2 (p.51); Anexo B (p.169).
- **Evidência:** «La correspondencia de forma más útil de esta sección es esta: la ll española suele corresponder a ch en portugués, como tendencia [F1][F18]».
- **Problema:** a correspondência vale para o *ll* **inicial** (vindo do latim *pl-*, *cl-*, *fl-*, como registra o resumo de F18 em `research.md`). No meio da palavra o *ll* quase nunca dá *ch*: *caballo/cavalo*, *ella/ela*, *estrella/estrela*; às vezes dá *lh*: *batalla/batalha*, *medalla/medalha*. Sem a restrição, o leitor fabrica formas inexistentes.
- **Correção (p.42):**
  > La *ll* española **al principio de la palabra** suele corresponder a *ch* en portugués, como tendencia [F1][F18]: *llamar / chamar*, *llegar / chegar*, *lluvia / chuva*, *lleno / cheio*, *llave / chave*. En medio de la palabra casi nunca pasa: *caballo / cavalo*, *ella / ela*, *estrella / estrela*; a veces da *lh*: *batalla / batalha*.
- **p.8:** «La *ll* inicial de *llamar* suele pasar a *ch*: *chamar*.»
- **Anexo B (tabela "Sonidos y letras"):** primeira linha "*ll* al principio"; ajustar a linha "*j* o *ll* → *lh*" com o exemplo *batalla/batalha* (hoje só traz exemplos com *j*).
- **Aceitação:** as quatro ocorrências citam a posição; exemplos novos na revisão nativa.

### GRAM-02 · P2 · RR — gatilhos do futuro de subjuntivo
- **Onde:** p.78 («un grupo corto de palabras que la disparan: *quando*, *assim que*, *enquanto*, *se* y *quem*») e p.80 («Estos cinco desencadenantes…»).
- **Correção:** «los más frecuentes son…» e, depois da lista: «También aparece después de *como*, *onde*, *o que*, *depois que* y *sempre que*: *Pode sentar onde quiser.* (Puedes sentarte donde quieras.)» — "Estos cinco" → "Estos desencadenantes".
- **Opcional (P3):** alertar para *vier* (vir) × *vir* (ver): *Quando você vier* (cuando vengas) × *Quando você vir* (cuando veas).

### GRAM-03 · P2 · IC — terminologia do pretérito
- **Onde:** p.82, 89, 91 ("pretérito perfecto") × p.115, 116, 148 ("pretérito simple").
- **Correção:** usar em todo o livro «pretérito perfecto simple» (termo da gramática espanhola para *hice, hizo*), com «(«ellos hicieron»)» na p.82. Nunca "pretérito perfecto" sozinho, que para o leitor espanhol é *he hecho*.

### GRAM-04 · P2 · RR — *ninguém*
- **Onde:** p.68. **Evidência:** «*Ninguém* lleva la negación delante: *não vi ninguém*. La frase funciona como un solo bloque negativo.»
- **Correção:**
  > Como en español: si *ninguém* va después del verbo, delante va *não*: *Não vi ninguém.* Si va antes, no hace falta: *Ninguém sabe.* Lo que cambia es la *a*: el portugués no dice *não vi a ninguém* (lo verás en el capítulo 7).

### GRAM-05 · P2 · IC — tratamento no e-mail
- **Onde:** solução "Qué dirías" 6 (p.145). **Evidência:** «No. En un correo formal van *você*, *está* y *para*.»
- **Correção:** «No. *Cê* es de la conversación entre iguales. En un correo de trabajo escribe *está* y *para*; el trato será *você* o *o senhor* / *a senhora*, según la relación con tu jefe.»

### GRAM-06 · P3 · MR — infinitivo pessoal, ponte com o espanhol
p.84: acrescentar «El español tiene algo parecido, sin terminación: *antes de salir ustedes*. El portugués marca la persona en el verbo: *antes de vocês saírem*.»

### LEX-04 · P2 · IC — *embora*
- **Onde:** p.64, gaveta 3: «*Embora* no es una sola palabra.»
- **Correção:** mover *embora* para a gaveta 1 e escrever: «*Embora* no se parece a nada y tiene dos usos que no se deducen uno del otro.»

### LEX-06 · P3 · MR — pequenas imprecisões
- p.58: regra «La *-l* final pasa a *-is*» → «La *-l* final suele dar *-is*…».
- p.65: *chato* também significa "plano" em PT (*pé chato*): acrescentar «(también "plano": *pé chato*)».
- p.19: «Las palabras que suelen frenar son las pequeñas (*hoje*, *sobre*, *com*, *muitas*…)» — *sobre*, *com*, *muitas* são transparentes; trocar por *hoje*, *ficam*, *prédios* e anotar que *prédio* é "edificio" (em espanhol *predio* é um terreno).
- p.57 (cap. 3): ampliar a lista de heterogenéricos com os de alta frequência: *o sal* (la sal — o livro usa *Pega aí o sal*, p.56), *a dor* (el dolor), *a cor* (el color), *o sangue* (la sangre), *o mel* (la miel), *a origem* (el origen), e a regra «las palabras en *-agem* son femeninas: *a viagem, a mensagem, a garagem*». (MR, sujeito à revisão nativa.)

---

## SEÇÃO I — Reestruturação editorial

### EST-01 · P1 · IC — a marca "Nota del libro"
- **Onde:** definição nos créditos (p.2) e no cap. 0 (p.6); 53 ocorrências.
- **Evidência:** a definição diz «es un consejo o un ejemplo… No la trates como una ley», mas a marca aparece em fatos linguísticos: *precisar de* + substantivo (p.111), sentidos de *acordar* (p.57), *presunto* (p.55), plurais (p.58), *ser/estar/ficar* (p.117), «*Está* lleva acento» (p.120), *por/para* (p.119). Também há uma caixa vazia (p.118: só «Nota del libro.»).
- **Problema:** o leitor não sabe se uma regra de ortografia é obrigatória ou "um conselho". A marca perdeu função.
- **Correção:**
  1. Separe duas marcas: **Consejo** (estratégia de estudo, opinião do autor; não leva fonte) e **Nota regional** (já existe). Fatos linguísticos não levam marca: são texto normal e, se não tiverem fonte, entram em `research.md` como "Pendiente de revisión nativa" até a revisão.
  2. Classifique cada uma das 53 ocorrências numa planilha (`notas-revision.csv`: arquivo, linha, texto, nova classe). Exemplos: p.150 «cada día de este calendario pide unos 25 minutos» → Consejo; p.111 *precisar de* → texto normal; p.120 «*Está* lleva acento» → texto normal; p.159 «en la experiencia del autor» → ver EST-04.
  3. Remova a caixa vazia da p.118 (o parágrafo seguinte vira texto normal).
  4. Atualize a definição nos créditos e no cap. 0, e a contagem de "acuerdos" (ESP-01a).
- **Aceitação:** zero "Nota del libro" (ou a marca é renomeada e usada só para conselhos); planilha anexada ao relatório; nenhuma caixa vazia.

### EST-02 · P2 · IC — créditos
- **Onde:** `creditos.md` (p.2–3).
- **Problemas e correções:**
  1. «Algunos objetos (el puente, la ventana, la silla, la calle, el jamón, la goma y el pan)…» — nenhuma figura desta edição mostra uma ponte. Remova "el puente" (ou inclua a ponte em alguma figura, se for decisão do autor).
  2. "Corgly" não é explicado. Como a corgly.app passa a hospedar o áudio complementar, apresente-a uma única vez nos créditos (o autor fornece o texto): o que é a plataforma, que ali está o áudio do livro, e de quem são os direitos do material visual reutilizado e das gravações. **Não invente** licenças, relação societária nem nomes de locutores: se o autor não fornecer, registre como pendência.
  3. A capa é "una escena ilustrada de personas inventadas". `images-plan.md` indica que as imagens nasceram de prompts (item 017). Se a ilustração da capa e os objetos 3D foram gerados por IA, diga isso explicitamente (algumas lojas exigem essa declaração). Confirme com o autor antes de escrever.
  4. Acrescente: aviso de direitos autorais (titular e ano), "Edición 1.1 — [mes] de 2026", contato do autor. Não invente ISBN.
  5. A seção "Título" repete o título: remova ou converta em "Ficha".
  6. Mantenha "Revisión" verdadeira. Se a revisão nativa for feita (S.3), atualize com nomes/funções **somente** com autorização das pessoas.
  7. Fontes tipográficas: EB Garamond tem licença livre (confirmar arquivo de licença). "Libro Sans" (nome embutido no PDF) não é identificável: confirme a fonte real e sua licença de incorporação; registre no relatório.
- **Aceitação:** cada objeto citado existe numa figura; pendências de licença listadas no relatório.

### EST-03 · P3 · IC — documentos internos
- `outline.md` diz que os anexos são A, B e C; o livro tem A–E. Atualize a seção "Anexos".
- `images-plan.md`: as proporções reais divergem do contrato (IMG05, IMG08 e IMG12 saíram 1536×1180 ≈ 4:3, não 16:9; IMG03, IMG04, IMG06, IMG07, IMG09 e IMG11 saíram 3:2, não 4:3/16:9). Depois de refazer as figuras (Seção P), atualize a tabela com a proporção final.

### EST-04 · P2 · VE — afirmação atribuída ao autor
p.159: «El momento de mayor riesgo, en la experiencia del autor, llega al final de la primera semana». Como o texto foi redigido com IA, confirme com o autor que isso é experiência dele. Se não for, reescreva: «Un momento de riesgo frecuente llega al final de la primera semana: …» sem atribuição.

### EST-05 · P3 · MR — "En una frase" do cap. 2
p.34: o quadro diz um conselho de método («Un ajuste de boca cada vez…»), enquanto os outros resumem o conteúdo. Proposta: «Las vocales nasales, una *t* que suena *ch*, una *r* que suena *j*, una *l* que suena *u*: sonidos que ya sabes hacer, colocados en otro sitio.»

### EST-06 · P3 · MR — pilares
Os "siete pilares" (p.12–13) não reaparecem depois. Ou marque no início de cada capítulo qual pilar ele trabalha (uma linha), ou reduza a seção a um parágrafo.

---

### EST-07 · P2 · MR — capítulo 7 sobrecarregado
- **Evidência:** o cap. 7 tem 21 páginas (p.108–128), o maior do livro. O título promete «Trampas pequeñas», mas a segunda metade (p.117–121: *ser/estar/ficar*, *tem/há/existe*, *por/para*, *estar* + gerúndio, "Unas formas", "Llegar, llamar…") é outro assunto, anunciado no próprio texto: «Lo que sigue no es una trampa más» (p.117).
- **Correção (sem renumerar capítulos):** dividir o cap. 7 em **Parte 1 · Seis trampas** e **Parte 2 · Verbos que se cruzan**, cada parte com meia abertura visual própria (V7-01 e uma cena nova para a Parte 2: Lucía decidindo entre *é*, *está*, *fica* diante de um mapa), seus exercícios e sua rotina curta. A tabela de pretérito perfeito (EXE-03) entra na Parte 2. Atualize o índice, o cap. 0 ("Cómo está organizado el libro") e os Dias 19–21.
- **Aceitação:** o leitor vê, pelo índice e pela página, onde termina cada parte; nenhuma referência cruzada quebrada.

### EST-08 · P2 · MR — parágrafo-padrão repetido nas rotinas
- **Evidência:** a frase «Responde sin mirar y comprueba en Soluciones. Intentar recordar, y luego comprobar, fija más que releer [F78][F79][F80].» (ou variação) se repete no fim de quase todos os capítulos.
- **Correção:** explicar o porquê **uma vez** no cap. 0 (já está) e no cap. 9; nos demais, usar o componente "Rutina de práctica" com ícones (O.4) e só a instrução «Responde sin mirar y comprueba en Soluciones.». O mesmo para «Vuelve en otro momento. Si fallaste, acorta el hueco; si salió solo, alárgalo [F75][F81].» — manter só o ícone `repaso` + a frase sem citação a partir do cap. 2.
- **Aceitação:** as citações [F75][F78][F79][F80][F81] deixam de aparecer em todas as rotinas; continuam no cap. 0 e no cap. 9.

## SEÇÃO J — Correções pedagógicas

### J.1 · DES-01 · P1 · RR — formas erradas com cara de corretas
- **Onde:** p.101 (*Eu vejo-te amanhã*), p.109 (*Vou a comprar pão*), p.112 (*Vi a meu irmão*, *Conheci ao João*), p.122–123 (Corrige la trampa), p.103 (Corrige el error típico), p.86 (\*Quando eu tenha tempo, com asterisco literal). As formas a evitar usam o mesmo itálico teal das formas corretas; só no cap. 5 há asterisco.
- **Correção:** convenção única: forma a evitar = `✗` + estilo próprio (cor terracota, sem itálico teal, sem tachado para não prejudicar a leitura); forma recomendada = `✓` quando aparecer ao lado. Implemente como classe (`<span class="incorrecto">`), não com cor apenas (acessibilidade). Os enunciados de exercícios "Corrige…" ficam neutros (são material de trabalho), mas as soluções usam ✓.
- **Aceitação:** nenhuma forma marcada como errada aparece no estilo das corretas; o asterisco literal some.

### J.2 · PED-01 · P2 · MR — objetivos verificáveis
No início de cada capítulo, sob "En una frase", 2–3 objetivos "Al terminar podrás…" ligados a exercícios. Ex. cap. 7: «Al terminar podrás: decir *Vou comprar pão* sin *a* (Mini ejercicio 1); usar *gostar de* con la persona como sujeto (Mini ejercicio 2); contraer *em/de/por/a* con el artículo (Mini ejercicio 4).» Não acrescente objetivos sem exercício correspondente.

### J.3 · PED-02 / EXE-03 — lacunas de conteúdo
| Tema | Classificação | Evidência da necessidade | Ação |
|---|---|---|---|
| Pretérito perfeito regular (*falei/falou/falamos/falaram*, *comi/comeu…*, *parti/partiu…*) | **Essencial** | A regra do futuro de subjuntivo (p.82) parte da 3ª plural do pretérito; exercícios do cap. 6 pedem *comprei, guardei, mandei, encontrei, vimos, se reuniu* (p.102–103) e o cap. 7 pede *li, almocei* (p.116, 127); o livro só lista irregulares (p.120) | Tabela curta em "Unas formas, no una tabla" (cap. 7) com o contraste: *hablé/habló* → *falei/falou*; *comí/comió* → *comi/comeu*. No cap. 5 (p.82), uma linha remetendo a essa tabela. No cap. 6, mover os exercícios que exigem pretérito para depois de uma nota de 3 linhas com *-ei/-ou* |
| Números, horas e preços | Importante | Cap. 8 e Dia 28 usam *três e meia*, *quinze reais*, *vinte reais*, "que horas" | Quadro de meia página no cap. 8: 0–20, dezenas, *dezesseis/dezessete/dezenove*, *meia* = seis em números de telefone, *e meia* nas horas |
| *seu/sua* × *dele/dela* | Importante | O livro usa *Qual é o seu apelido?*, *Meu sobrenome* sem explicar que *seu* é "tu/su (de usted)" e que "su (de él)" é *dele* | 1 parágrafo + 3 exemplos no cap. 6 (mapa de pronomes) |
| Terminação verbal *-am* (*falam* [ˈfalɐ̃w]) e *-em* | Importante | Cap. 2 trata *-ão* só em *pão*; o leitor vai ler *falam* com [am] espanhol | 2 linhas + 3 exemplos em "Las vocales nasales" |
| Presente do subjuntivo irregular (*seja, esteja, tenha, vá, saiba, queira, possa, faça*) | Complementar | Usado sem explicação: *chova*, *esteja* (p.68), *venha*, *saibam* (p.81, 87) | Caixa de 5 linhas no cap. 5, como contraste |
| Exames, gramática completa, português europeu | Fora do escopo | `outline.md` | Não incluir |

### J.4 · COM-01 · P1 · LP — áudio complementar na corgly.app
- **Evidência (edição auditada):** a capa promete «el sonido que cambia la palabra» (p.1); os créditos dizem «Este PDF no trae audio» (p.3); os exercícios de percepção pedem «una persona nativa» ou «dos voces distintas de una serie o de un podcast» (p.24) — é irrealista achar *avó/avô* isolados num podcast; o único recurso concreto está arquivado (p.30, p.160).
- **Decisão do autor:** haverá **áudio complementar**, publicado na plataforma **corgly.app**. O livro deve ser integrado a esse áudio.

**J.4.1 · Antes de editar, obtenha do autor (não invente nada disto):**
1. o endereço exato onde o leitor encontra o áudio do livro (página dentro de corgly.app) e se haverá QR code;
2. a forma de acesso: aberto, cadastro, ou código/comprovante de compra (e onde o comprador encontra esse código);
3. a lista de faixas efetivamente gravadas (ou o roteiro aprovado), com identificador, texto gravado e número de vozes;
4. se o áudio estará publicado na data de lançamento do livro.
Se algum item faltar, escreva as referências com marcador `[[AUDIO-PENDIENTE: …]]` e liste-as no relatório final; o PDF não pode ir à venda com esses marcadores.

**J.4.2 · Roteiro de gravação a entregar ao autor** (`guion-audio.csv`: `id_pista, capitulo, seccion, texto_pt, tipo, voces, notas`). Use identificadores estáveis por capítulo (ex.: `1.03`). Cobertura mínima, priorizando o que o livro hoje deixa sem áudio:
| Capítulo | Conteúdo a gravar | Tipo |
|---|---|---|
| 1 | *café, você, avó, avô*; *sede/sede*, *olho/olho* em frase; *novo/nova, gostoso/gostosa (com comida), porco/porcos*; *quero, festa, dorme, pode, forte*; *nome, menino, comida*; lista do Mini ejercicio 7 | pares mínimos, ≥2 vozes, cada par também em ordem aleatória para discriminação |
| 2 | *pão, mãe, bem, muito, lã/lá*; *tia, cidade, noite, ponte*; *carro/caro, rato, correr*; *Brasil, papel, sol, mel, mal/mau*; *casa/caça, doce/doze, mesa, rosa*; *hoje, gente, chuva, chegar*; *banho, filho, mulher*; *nada, água*; *ritmo, advogado, pneu*; frases de exemplo de cada seção | palavras isoladas + frases; ≥2 vozes de regiões diferentes onde o livro fala de variação (palatalização, *r* final) |
| 3–4 | frases de prova dos falsos amigos; cena da lanchonete, papelaria e oficina; blocos *Tá bom, Ainda não, Pode ser, A gente se vê* | frases e microdiálogos |
| 5–7 | exemplos-chave (*Quando você chegar, me liga*; *Me dá um café*; *Vou comprar pão*) | frases |
| 8 | formas reduzidas *tá, pra, cê, né* (forma completa × forma falada); "Preguntas para seguir"; "Cuando no entendiste"; os quatro intercâmbios | diálogos com falantes identificados (A/B) e velocidade natural; repetir os intercâmbios em velocidade lenta |
| 9 | fragmentos curtos para shadowing (30–60 s) com transcrição | escuta e shadowing |
Todo texto do roteiro passa pela revisão nativa (S.3) **antes** da gravação.

**J.4.3 · Integração no livro**
1. **Créditos (p.3):** substituir «Este PDF no trae audio. Los ejercicios de sonido se resuelven por la escritura, o con una grabación que busques fuera del libro. No miden si el oído ya distingue un par.» por (ajuste ao que o autor confirmar em J.4.1):
   > El audio complementario de este libro está en **corgly.app**, [forma de acceso]. Cada grabación lleva el número que ves junto al ejemplo, por ejemplo 🔊 1.03. Los ejercicios de oído se hacen con ese audio; sin él, solo puedes resolverlos por la escritura, y eso no mide si el oído ya distingue un par.
   Na seção "Revisión", diga quem gravou só se o autor fornecer e autorizar.
2. **Cap. 0, "Cómo usar este libro":** acrescentar um acordo: «**El audio.** Cuando veas 🔊 y un número, esa grabación está en corgly.app. Escúchala antes de leer la transcripción.» (recontar os "acuerdos", ESP-01a).
3. **Marcador no texto:** no Markdown, use um token neutro `{{audio:1.03}}` (identificador real); o renderizador o converte no ícone SVG `audio` (VIS-03) + o número, com link clicável para a faixa se o autor fornecer URL por faixa (senão, para a página geral do áudio). **Não use o emoji 🔊 no PDF**: a fonte do livro pode não ter o glifo. Neste prompt, «🔊 1.03» significa esse ícone + número. Não pôr marcador em exemplo sem faixa gravada.
4. **Exercícios de percepção** (cap. 1 ME2, ME3, ME4, ME6, ME7; cap. 2 ME1, ME2, ME3, ME5, ME7, ME9, exercícios A–D): reescrever o enunciado para usar a faixa (ex.: «Escucha 🔊 1.05. Sin mirar la lista, decide si cada vocal tónica es abierta o cerrada. Después mira la escritura y comprueba.»). Remover «dos voces distintas de una serie o de un podcast» (p.24) e «Pide a una persona nativa que las grabe». Manter a variante sem áudio só como plano B explícito.
5. **Soluções:** onde o exercício é de discriminação, a solução dá a ordem em que as palavras soam na faixa.
6. **Cap. 1 "Un recurso para consultar como archivo: Tá Falado" (p.30) e Anexo C:** manter Tá Falado como arquivo (com data conferida, REF-02g) e acrescentar no topo do Anexo C a linha «Audio complementario de este libro — corgly.app — activo».
7. **Plano de 30 dias:** nos Dias 3, 5, 6, 7, 23 e 24, trocar «si hay audio con transcripción» pelas faixas correspondentes e separar o critério «Listo» de leitura (pista escrita) do critério de ouvido (acertos na faixa de discriminação). O Dia 7 grava a apresentação e compara com uma faixa modelo, se o autor gravar uma.
8. **Diagnóstico A/B (AVA-01):** opcional acrescentar um item de discriminação auditiva igual em formato e diferente em palavras (A: faixa com *avó/avô*; B: faixa com *casa/caça*), pontuado à parte, sem somar ao total escrito.
9. **Capa e descrição:** com o áudio publicado, a promessa do som deixa de ser problema. A capa pode trazer um selo discreto «Con audio en corgly.app» (sans, ≤ 4% da altura, sobre o fundo escuro, longe do título). Não usar o selo antes de o áudio estar no ar.
- **Arquivos:** `creditos.md`; caps. 0, 1, 2, 3, 4, 8, 9; `anexos.md` (Anexo C); capa; `guion-audio.csv` (novo); `research.md` (revisão nativa do roteiro).
- **Aceitação:** cada 🔊 do livro corresponde a uma faixa existente na corgly.app com o mesmo identificador e o mesmo texto (T.10); nenhum exercício de percepção depende de «una serie o un podcast»; créditos e Anexo C citam a corgly.app; zero `[[AUDIO-PENDIENTE]]` no PDF de venda.

**J.4.4 · Recursos externos complementares (opcional, P3):** para escuta longa, além do áudio do livro, pode listar no Anexo C fontes gratuitas com voz do Brasil **depois de abri-las e verificar** (candidatos: BBC News Brasil, Agência Brasil/EBC; para palavras isoladas, Forvo e YouGlish com filtro Brasil). Registre a data. Não liste nada que não tenha aberto.

---

### J.5 · P2 · MR — material imprimível (novo Anexo F «Para imprimir»)
O livro pede caderno, hoja guardada, tarjetas e montones, mas não oferece nenhum material pronto. Criar o Anexo F (VA-02): folhas de resposta das avaliações A e B com rubrica (AVA-01); tracker de 30 dias (IMG12 refeita); cartões recortáveis com imagem R2 na frente e glosa + frase de prova no verso para os falsos amigos (cap. 3) e as palavras opacas (cap. 4), usados nos Dias 8 e 11. Página A5 com marcas de corte; cartões de 2 × 4 por página. Os Dias 8, 11 e 14 passam a citar o Anexo F.

## SEÇÃO K — Correções dos exercícios

### EXE-01 · P1 · LP — cap. 1, Mini ejercicio 2
- **Original (p.24):** «Identifica si la vocal tónica es abierta o cerrada: *café*, *você*, *avó*, *avô*, *novo*, *nova*. Pide a una persona nativa que las grabe en orden aleatorio…»
- **Problemas:** (a) *novo/nova* depende da metafonia, explicada só na p.28; (b) quatro itens se resolvem pelo acento escrito, embora o exercício diga treinar o ouvido; (c) a fonte de áudio sugerida é irrealista.
- **Nova versão:**
  > **Mini ejercicio 2.** Escucha 🔊 [id de la pista en corgly.app]: oirás *café*, *você*, *avó* y *avô* en orden aleatorio, con dos voces. Sin mirar la lista, decide si la vocal tónica de cada una es abierta o cerrada. Después mira el acento escrito y comprueba. Si todavía no tienes el audio, haz solo la segunda parte y anota que el oído quedó sin entrenar.
- *novo/nova* passa para o Mini ejercicio 5 (metafonia), que já os usa.
- **Solução:** «La pista suena en este orden: [orden real de la grabación]. Abiertas: *café*, *avó*. Cerradas: *você*, *avô*. Si acertaste mirando el acento, eso es lectura; si acertaste antes de mirarlo, es oído.»
- **Critério:** o exercício separa explicitamente percepção auditiva e leitura.
- **Impacto:** Dia 3 (p.151).

### EXE-02 · P1 · LP — cap. 5, Mini ejercicio 1 antes da formação
- **Onde:** Mini ejercicio 1 (p.81) vem antes de "Cómo se forma" (p.82); pede *chegarem* (3ª plural), cuja tabela só aparece na p.83.
- **Correção:** mover o Mini ejercicio 1 para depois da tabela de pessoas (fim de "Cómo se forma"), renumerar os seguintes e atualizar as referências do Dia 15 (p.155: «Producción: el mini ejercicio 1, con las formas que el capítulo ya preparó»).
- **Critério:** nenhum exercício do cap. 5 exige forma ainda não mostrada.

### EXE-04 · P2 — outros exercícios e soluções
| Página | Original | Problema | Correção |
|---|---|---|---|
| 123 / 127 | Corrige la trampa: «Cada frase tiene una trampa…» — item 8 *Ela vai a comprar o presente de a mãe.* | Duas armadilhas | Trocar o item 8 por *Ela vai a comprar um presente.* (solução *Ela vai comprar um presente.*) ou mudar o enunciado para «Cada frase tiene al menos una trampa». |
| 91 | Mini ejercicio 3, solução 4: «*falar*» | Sem explicação; parece infinitivo comum | «4. *falar*: es infinitivo personal con *eu*; con *eu* la forma coincide con el infinitivo.» |
| 106 | Frases para completar 1, solução: «*Liguei*, después de *ligou para o banco*, deja fuera un complemento…» | Comentário alheio ao item | Remover a frase sobre *Liguei* desta solução (o assunto está no item 7 da rotina). |
| 104 / 166 | Diagnóstico e Dia 30 | Ver AVA-01 | — |
| 33 | Soluções do cap. 1 numeradas 1–8 sem rótulo | Formato diferente dos outros capítulos | Rotular «**Mini ejercicio 1.**» … «**Rutina.**» como nos outros. |
| 69–70 | "Mini ejercicio: elige el par" sem número vem antes do "Mini ejercicio 1" | Ordem confusa | Numerar todos na ordem em que aparecem; atualizar soluções e Dia 12. |
| 39 | Mini ejercicio 3: «*correr* (la primera r)» | "Primera r" é parte do *rr* | «*correr* (la *rr* del medio)». |

### K.4 · P3 — exemplos a ajustar sem urgência
- p.117 *Eu sou brasileiro*: o leitor não é brasileiro; trocar por *Eu sou argentino/mexicano/espanhol*. (Revisão nativa.)
- p.57 *Estava cansada; todavia, saí para caminhar.* — acrescentar «*todavia* es más de texto escrito; al hablar se dice *mas* o *só que*».

---

## SEÇÃO L — Correções das avaliações

### AVA-01 · P1 · EC/IC — Diagnóstico A (cap. 0) × Avaliação B (Dia 30)
- **Onde:** p.15 (A), p.19 (soluções A), p.151 (Dia 1), p.158 (Dia 30), p.165 (soluções B).
- **Problemas:**
  1. **Quando fazer A:** o cap. 0 manda fazer «ahora, antes de estudiar los capítulos siguientes»; o Dia 1 manda «lee el capítulo 0 y haz el diagnóstico», e o cap. 9 diz que o plano converte «lo que viste en los capítulos anteriores». Se o leitor lê o livro antes do plano, o diagnóstico A fica contaminado (as respostas de *cachorro*, *presunto*, *janela* estão nos caps. 3–4).
  2. **Itens idênticos:** os itens 3 e 4 de A e B são a mesma pergunta; mede-se memória da resposta.
  3. **Itens treinados:** o item 1 de B (*borracha*, *rato*, *oficina*, *cadeira*) são exatamente os cartões dos Dias 8 e 11; A tinha um cognato transparente (*problema*), B não. A diferença A→B mede recordação de cartões, não a competência.
  4. **Sem rubrica:** «subraya lo que hoy contestas y el día 1 no» não define o que conta como acerto.
- **Correção:**
  1. Instrução única (cap. 0 e Dia 1): «Haz la evaluación A antes de leer el capítulo 1. Si ya leíste el libro, hazla igual y anota "hecha después de leer": la comparación del día 30 valdrá menos.»
  2. Novo item 1 de B, paralelo a A (1 cognato + 2 falsos amigos + 1 opaca), sem repetir nenhum cartão dos Dias 8 e 11 nem da lista de cartões do cap. 4 (p.73): *hospital*, *polvo*, *largo*, *bolo*. Solução: hospital; pulpo; ancho; pastel (torta, tarta).
  3. Novo item 3 de B: «Le preguntas una dirección a una señora mayor que no conoces. ¿*Você* o *a senhora*? ¿Por qué?» (solução: *a senhora*; desconocida mayor, trato de respeto).
  4. Novo item 4 de B: «No oíste el número de la sala. Pide que lo repitan más despacio.» (solução: *Não entendi. Pode repetir mais devagar, por favor?*).
  5. Rubrica idêntica para A e B, impressa nas duas soluções: cada subitem 0 (em branco/errado), 1 (compreensível com erro da armadilha), 2 (correto). Itens 1–2: 8 subitens × 2 = 16; itens 3–4: 2 × 2 = 4; total 20. Texto: «Compara solo los puntos. No es una nota de nivel ni de fluidez.»
  6. Mantenha a consolidação do Dia 30 separada (já está).
- **Aceitação:** nenhum item de B é idêntico a A nem a um cartão; rubrica igual nos dois; instrução de momento sem contradição.

### L.2 · Leitura × audição
Com o áudio da corgly.app, os exercícios de som passam a ter duas medidas distintas: acerto pela pista escrita e acerto pela faixa ouvida antes de ver a escrita. Registre as duas separadamente nos exercícios e nos Dias 3, 5 e 6; nunca some uma à outra nem apresente a de leitura como prova de audição. Acertar a faixa também não mede produção oral (para isso, o Dia 7 grava a própria voz).

---

## SEÇÃO M — Correções do plano de 30 dias

### PLAN-01 · P1 · IC — Dia 5
- **Original (p.152):** «Objetivo: separar por la escritura *avó/avô*, las dos lecturas de *sede* y las dos de *olho*. … Listo cuando marcas la abierta de cada par por la pista escrita y aciertas al comprobar.»
- **Problema:** o cap. 1 diz que em *sede* e *olho* «la escritura casi no te avisa» (p.25). O critério é impossível.
- **Nova versão:** «Objetivo: separar *avó/avô* por el acento y memorizar por el significado las dos lecturas de *sede* y de *olho*, donde la escritura no avisa. … Listo cuando marcas la abierta de *avó/avô* por el acento y dices de memoria qué *sede* y qué *olho* llevan vocal abierta.»

### PLAN-02 · P1 · LP — leitura não agendada
- **Problema:** cada dia tem "unos 25 minutos" e manda fazer exercícios (ex.: Dia 3 — Mini ejercicio 2 do cap. 1), mas nenhum dia prevê ler o cap. 1 inteiro; seções inteiras nunca são lidas nem praticadas no plano (cap. 2: *j/ch*, *nh/lh*, *b/d/g*, vogal de apoio).
- **Correção:** acrescentar a cada dia um campo **Lectura** com as seções exatas, de modo que cada seção dos caps. 1–8 apareça em exatamente um dia; ajustar o tempo para "25–40 minutos" onde houver leitura. Sugestão de distribuição para a semana 1 (ajuste as outras no mesmo padrão):
  - Dia 1: cap. 0 até "Diagnóstico de partida" (avaliação A antes do cap. 1).
  - Dia 2: cap. 0 "Un mapa de correspondencias" + Anexo B (palavras emparentadas).
  - Dia 3: cap. 1 "La regla 7-5-3" a "Pares mínimos".
  - Dia 4: cap. 1 "Pistas ortográficas".
  - Dia 5: cap. 1 "Metafonía" a "Entrenar la percepción".
  - Dia 6: cap. 2 "Las vocales nasales" a "La r fuerte".
  - Dia 7: cap. 2 "La l final" a "La vocal de apoyo" (leitura rápida) + exercícios A e D.
- Inclua também no início do cap. 9 uma linha: «El plan es también tu orden de lectura: cada día dice qué leer.»
- **Aceitação:** script (T.4) confirma que cada `##`/`###` de conteúdo dos caps. 1–8 é citado em algum dia.

### PLAN-03 · P1 · LP — intercalação não fornecida
- **Onde:** Dia 21 (p.156): «tres frases ya hechas, una del capítulo 5, una del 6 y una del 7» — o leitor escolhe e portanto sabe qual é; o cap. 9 defende a intercalação (p.147–148), mas o livro não traz nenhum conjunto misto.
- **Correção:** criar no fim do cap. 9 (ou como Anexo F) **"Práctica mezclada"**: 12 itens embaralhados (4 do cap. 5, 4 do 6, 4 do 7), sem indicação do capítulo, com soluções que dizem de qual capítulo vem cada um. Use apenas estruturas já ensinadas. O Dia 21 passa a mandar fazer esse conjunto.
- **Aceitação:** o conjunto existe, tem soluções e é citado no Dia 21; os itens novos entram na revisão nativa.

### PLAN-04 · P2 · IC — outras correções do plano
| Dia | Original | Correção |
|---|---|---|
| 7 (p.152) | «Objetivo: reconocer *t/d*, la *r*, la *l* final y *s/z*… Actividad: el ejercicio D del capítulo.» | O exercício D não cobre *t/d* nem *l* final. «Actividad: los ejercicios A y D del capítulo 2.» |
| 29 (p.158) | «Capítulos 1, 3, 7 y 8.» | As perguntas vêm dos caps. 2 (*casa/caça*), 3 e 4 (*presunto*, *janela*), 7 e 8: «Capítulos 2, 3, 4, 7 y 8.» |
| 3 (p.151) | Usa o Mini ejercicio 2 com *novo/nova* | Atualizar após EXE-01 |
| 15 (p.155) | Mini ejercicio 1 do cap. 5 | Atualizar a numeração após EXE-02 |
| Todos | Cada dia é um parágrafo corrido de 6–8 campos | Diagramar cada dia como ficha com rótulos fixos em linhas separadas: **Capítulo · Tiempo · Lectura · Objetivo · Recuperar · Practicar · Producir · Listo cuando**, e um quadradinho ☐ para marcar. Mesmo texto, outra apresentação. |
| Figura IMG12 | Semanas "sonidos / vocabulario / gramática / registro" | Igualar aos títulos do texto: "Sonidos / Palabras / Gramática / Habla" (ver IMG-11) |

---

## SEÇÃO N — Fontes e bibliografia

### REF-01 · P1 · EC — Anexo E inutilizável como bibliografia comercial
- **Evidências (p.172–179):**
  1. Títulos copiados do dossiê sem diacríticos: «Ta Falado, licoes de pronuncia», «A percepcao das vogais do portugues», «Tambem x Tambem nao», «Las formas de cortesia del espanol», «Educacao», «Ciberduvidas».
  2. Conjunção portuguesa "e" no texto em espanhol: «Karpicke e Roediger 2008», «Peres Martorelli e Andion Herrero», «Lyster e Saito 2010».
  3. Links para a API do OpenAlex (`https://api.openalex.org/works/doi:…`): o comprador clica e recebe JSON. Afetados: F45, F46, F47, F48, F49, F52, F53.
  4. PDFs de artigos hospedados por terceiros (F78 em brucehayes.org, F79 em ecu.edu, F80 em courseware.epfl.ch, F75/F76 em evullab.org); F86 aponta para uma ficha do todoele; F90 para o FORRT.
  5. F55, F57, F58, F59 estão no Anexo E mas **nunca são citadas** no livro (Celpe-Bras, Wikipedia, R4V), apesar de o Anexo E dizer «El libro cita con un código».
  6. Formato sem autor/ano para a maioria das entradas.
- **Correção:**
  1. Reformate cada entrada em espanhol, estilo APA 7 adaptado: `Autor, A. y Autor, B. (año). *Título original con sus tildes*. *Revista*, vol(n), páginas. https://doi.org/…` ; para páginas web: `Título. Sitio. URL (consultado el 18/10/2026)`. Use "y" e "et al.".
  2. Restaure os diacríticos copiando o título **da fonte**, não por adivinhação.
  3. Troque links OpenAlex por `https://doi.org/` + DOI que já está no próprio link (ex.: `10.1177/0267658310386439`, `10.1075/ihll.24.01cab`, `10.3390/languages2030014`, `10.3390/languages5040045`, `10.1515/iral-2017-0113`, `10.1111/flan.12579`, `10.1080/15348431.2017.1418351`; F90: `10.1111/j.1467-1770.1995.tb00963.x`; F84: `10.1075/lald.52.19gro`).
  4. Para F75, F76, F78, F79, F80, F83, F88, F97, encontre o DOI do editor. Candidatos **a confirmar** (resolva cada um e compare título/autores/ano): F78 `10.1126/science.1152408`; F79 `10.1111/j.1467-9280.2006.01693.x`; F75 `10.1037/0033-2909.132.3.354`; F76 `10.1111/j.1467-9280.2008.02209.x`; F80 `10.1037/a0037559`; F83 `10.1037/bul0000209`; F88 `10.1017/S0272263109990520`; F97 `10.1111/j.1540-4781.2011.01146.x`. Se um DOI não resolver para o trabalho certo, **não o use**.
  5. Remova F55, F57, F58, F59 do Anexo E (ou cite-as onde houver afirmação que sustentem — hoje não há). Mantenha-as em `research.md`.
  6. Faça cada `[Fn]` do corpo virar link para a entrada correspondente (NAV-01).
- **Aceitação:** script T.3: conjunto de códigos citados = conjunto do Anexo E; zero `api.openalex.org`; zero títulos sem acento quando o original tem; zero " e " entre autores.

### REF-02 · P1 · RR/VE — afirmações a reformular ou confirmar
| ID | Página | Trecho | Problema | Ação |
|---|---|---|---|---|
| REF-02a | 7, 16, 19 | «la similitud léxica … se mueve entre 85% y 89% según la fuente [F14]» | F14 é anúncio de evento universitário; fonte fraca para número | Procure fonte primária ou de referência que dê o número e substitua F14. Se não achar, troque o número por formulação qualitativa («una gran parte del vocabulario es parecida»). |
| REF-02b | 25 | «hasta el tercer semestre [F9]» | F9 é anúncio de defesa de tese | Procure a tese publicada; se não achar, marque «según el resumen de una tesis» |
| REF-02c | 147 | «quienes se evaluaban recordaron cerca de un 80%, frente a un 36% y un 33% de quienes solo volvieron a estudiar [F78]» | Em Karpicke e Roediger (2008), os grupos com 36% e 33% são os que **deixaram de se testar** (um deles continuava estudando) | Após conferir o artigo: «quienes siguieron poniéndose a prueba recordaron cerca de un 80% una semana después; quienes dejaron de ponerse a prueba, aunque siguieran estudiando, se quedaron en torno al 36% y al 33% [F78].» |
| REF-02d | 7 | «los cognados … son lo más fácil de aprender de todo el vocabulario [F84]» | Generalização maior que o resumo da fonte | «los cognados se aprenden mejor y se olvidan más despacio que las palabras sin cognado [F84]» (como já diz a p.65) |
| REF-02e | 41 | «los estudios con hispanohablantes encuentran» | Uma fonte (F11) | «un estudio con hispanohablantes encontró» |
| REF-02f | 47 | «La evidencia sobre shadowing indica…» | Uma fonte (F93) | «Un estudio sobre shadowing indica…» |
| REF-02g | 30, 160, Anexo C | «archivado (desde el 02/03/2026)» | Data a conferir; formato ambíguo | Confira na página do COERLL; escreva «desde el 2 de marzo de 2026» |
| REF-02h | 71 | «Existe un diccionario de frecuencia del portugués … [F23]» | OK, mas é obra paga | Acrescentar «(obra de pago)» para não sugerir recurso gratuito |

### REF-03 · P2 · MR — dependência de Wikipedia/Wiktionary
15 entradas (F17–F21, F54, F63, F65, F67–F71, F73, F95) sustentam regras linguísticas. Sem retirar o que está correto, acrescente, onde possível, uma fonte de referência que você consiga abrir e citar com página ou verbete: dicionários (Michaelis, Aulete Digital para PT-BR; DLE da RAE para o espanhol) e gramáticas do PB (por exemplo Perini, *Gramática do português brasileiro*; Castilho, *Nova gramática do português brasileiro*; Whitlam, *Modern Brazilian Portuguese Grammar*). **Cite só o que você verificou**; não invente páginas.

---

## SEÇÃO O — Capa, identidade visual e sistema de design

### O.0 · VIS-00 · P1 · LP — Diagnóstico visual: o livro é maçante (medido, não opinião)
Medições feitas no PDF auditado:

| Medida | Valor |
|---|---|
| Páginas internas | 174 (p.5–179) |
| Figuras internas | 12, todas diagramas de cartões com texto (IMG01–IMG12) |
| Imagens figurativas internas | 6 objetos isolados (presunto, borracha, janela, cadeira, rua, pão) em 3 figuras; **nenhuma pessoa, nenhuma cena** |
| Densidade | 1 figura a cada 14,5 páginas; ~38.500 palavras, ~215 palavras/página |
| Maior sequência sem nenhuma imagem | **29 páginas** (p.151–179: plano dos dias 1–30, soluções e anexos inteiros) |
| Sequências por capítulo sem imagem | cap. 0: 11 p · cap. 5: 12 · cap. 6: 13 · cap. 7: 14 · cap. 8: 13 · cap. 9: 15 · anexos: 14 |
| Aberturas de capítulo | só título + caixa "En una frase"; nada visual |
| Diálogos (caps. 3, 5, 8) | listas de travessões, sem falantes nem cena |
| Componentes repetidos | "Rutina de práctica" repete o mesmo parágrafo com [F78][F79][F80] em 10 capítulos; 4 caixas coloridas iguais em todos |

Causas: (1) as figuras existentes são quase só texto dentro de cartões — mais texto, não imagem; (2) o banco de imagens do Corgly (`../corgly-desktop/public/`) foi usado para 7 objetos apenas; (3) nenhuma imagem de pessoas, lugares ou situações, embora o livro seja sobre conversar no Brasil; (4) os conteúdos mais visuais por natureza (pares mínimos com objetos, falsos amigos, distância *este/esse/aquele*, mapas de tratamento, linhas do tempo de tempos verbais, posição da boca) estão só em prosa.

Meta desta edição: **o livro precisa ensinar também pela imagem**. Cada imagem nova deve ter função didática verificável (mostrar o significado, o contraste, a posição, a sequência, a situação). Imagem só decorativa continua proibida.

### O.1 · VIS-01 · P1 — Guia de estilo (criar `layout/estilo-visual.md` antes de produzir imagens)
Três registros, cada um com papel fixo. Não misture registros fora destas regras.

| Registro | Uso exclusivo | Origem | Aparência |
|---|---|---|---|
| **R1 · Escenas** | Aberturas de capítulo, situações de diálogo, quadrinhos, frases de prova com contexto | Gerar (Codex/Grok) | Ilustração pictórica em guache digital, **igual à capa**: traço suave, luz quente de fim de tarde, paleta dessaturada (petróleo, terracota, creme, verde-sálvia), adultos de 25–70 anos, Brasil urbano cotidiano |
| **R2 · Objetos** | Vocabulário, falsos amigos, pares mínimos, objetos citados em exemplos | **Primeiro** o banco Corgly; o que faltar, gerar no mesmo estilo | 3D suave, objeto único isolado, fundo transparente, luz de estúdio difusa, cantos arredondados, sem sombra dura — idêntico a `presunto`, `borracha`, `janela`, `cadeira`, `rua`, `pão` já usados |
| **R3 · Diagramas** | Fonética, gramática, plano, mapas, linhas do tempo | SVG gerado por código (texto vivo) | Vetorial plano, cartões arredondados (raio 16 px na escala de origem), EB Garamond para português/espanhol, sans do livro para rótulos |

**Tokens de cor** (medidos no PDF; confirme no CSS): tinta `#20272d`, teal (português) `#17645d`, terracota (espanhol / forma a evitar) `#994938`, creme de fundo `#f6f3ed`, teal claro `#dcede9`, rosa claro `#f3dfd7`, amarelo de exercício (confirmar no CSS), petróleo da capa `#192d34`. Regra semântica obrigatória em todas as figuras: **teal = português**, **terracota = espanhol**, dourado = destaque didático. Nunca o inverso.

**Tipografia em figuras:** texto real (SVG/HTML), ≥ 8 pt na página, português em itálico teal, espanhol em redonda.

### O.2 · VIS-02 · P1 — Elenco recorrente (resolve também os diálogos sem falantes)
Crie `layout/elenco.md` com uma folha de personagem por pessoa (descrição física fixa, roupa-base, idade, 3 poses de referência geradas e aprovadas). Use as mesmas pessoas em todo o livro, para que as cenas formem uma história e o leitor reconheça quem fala.

| Personagem | Papel no livro | Aparência base (manter igual em todas as imagens) |
|---|---|---|
| **Lucía** | Hispanofalante que aprende português; a "voz" do leitor; comete os erros típicos | ~32 anos, pele morena-clara, cabelo castanho-escuro em coque baixo, argolas douradas pequenas, camisa creme de manga curta, calça verde-oliva (texto canônico em inglês: W.3) |
| **Thiago** | Colega brasileiro; trato com *você*, formas reduzidas (*tá*, *né*, *cê*) | ~33 anos, pele morena, cabelo escuro curto e ondulado, camisa polo azul-clara, calça cinza |
| **Dona Cida** | Dona da padaria; trato com *a senhora*; pedidos, *Me dá…*, *presunto*, *pão* | ~65 anos, pele parda clara, cabelo grisalho curto, óculos na corrente, avental verde-sálvia sobre blusa branca |
| **Seu Jorge** | Senhor no ponto de ônibus / na oficina; *o senhor*, direções | ~70 anos, pele negra, cabelo branco curto, boina, camisa listrada de manga curta (na oficina, avental de trabalho por cima) |

- A capa será refeita (CAP-01) com Lucía e Thiago destas folhas; as pessoas da capa atual não precisam ser mantidas.
- O elenco deve refletir a diversidade do Brasil sem estereótipos: nada de carnaval, samba, futebol, favela ou praia como atalho de "brasilidade". Lugares: padaria, lanchonete, rua residencial, ponto de ônibus, escritório, oficina, papelaria, cozinha.
- No texto, os diálogos dos caps. 3, 5 e 8 passam a indicar o falante (**Lucía:**, **Thiago:**, **Dona Cida:**, **Seu Jorge:**) — isso corrige a falta de identificação de falantes.

### O.3 · VIS-03 · P1 — Ícones (SVG próprio; substitui emoji e símbolos sem garantia de fonte)
Criar um conjunto de ícones de traço único (SVG, `stroke` 1,75 px na escala final, cor herdada), desenhado no mesmo estilo:
`audio` (substitui 🔊 — o emoji pode não existir em EB Garamond e cair para uma fonte qualquer), `correcto` (✓), `incorrecto` (✗), `recordar` (cartão com interrogação), `repaso` (calendário com setas), `ya-sabes` (check em balão), `cambia` (setas cruzadas), `consejo` (lâmpada), `nota-regional` (alfinete de mapa), `ejercicio` (lápis), `soluciones` (chave), `tiempo` (relógio, para "25 min"), `escuchar` (orelha), `hablar` (balão), `leer` (livro aberto), `imprimir` (impressora).
Regras: ícone sempre acompanhado de texto (nunca é a única informação); `aria-hidden="true"` quando o texto ao lado já diz o mesmo. Teste T.13 confirma que nenhum glifo cai em fonte substituta.

### O.4 · VIS-04 · P1 — Componentes visuais novos (CSS/HTML)
| Componente | Para quê | Onde usar | Desenho |
|---|---|---|---|
| **Abertura de capítulo** | Entrar no capítulo por uma situação | Início dos caps. 0–9 | Meia página: cena R1 (proporção 3:2, largura total da mancha) com 2–4 rótulos sobrepostos em HTML (palavra PT em teal + glosa ES pequena), número do capítulo grande (60 pt, teal 25%), título, "En una frase", e **"En este capítulo podrás:"** com 2–3 objetivos (J.2) |
| **Tarjeta de contraste ES → PT** | Mostrar o par lado a lado | Mapas de correspondência, falsos amigos | Duas colunas: ES (terracota, redonda) à esquerda, PT (teal, itálico) à direita, objeto R2 opcional no centro |
| **Par mínimo ilustrado** | Ver que um som muda a palavra | Caps. 1 e 2 | Dois objetos R2 lado a lado (*doce* doce × *doze* relógio/12), palavra, transcrição, ícone `audio` + id da faixa |
| **Error típico** | Ver o calco e a forma correta | Caps. 5–7 | Faixa com `✗` + frase calcada (terracota, sem itálico teal) → `✓` + frase correta (teal) + 1 linha de porquê |
| **Regla en una tarjeta** | Fixar uma regra | Regras-chave (ex.: *ir* + infinitivo sem *a*) | Cartão com borda teal, regra em 1 linha, 1 exemplo |
| **Quadrinho (tira)** | Diálogos | Caps. 3, 5, 6, 8 | 3–4 quadros R1 em faixa horizontal; balões e texto **sobrepostos em HTML/SVG** (nunca gerados pelo modelo de imagem); glosa ES abaixo de cada quadro, em corpo menor |
| **Línea de tiempo** | Tempos verbais | Caps. 5 e 7 | SVG: eixo, "hoy", marcas de evento (ponto) e de repetição (série de pontos) |
| **Rutina de práctica** | Fim de capítulo sem parágrafo repetido | Todos | Quatro blocos com ícone (`recordar`, `repaso`, `ya-sabes`, `cambia`); a frase-padrão com [F78][F79][F80] aparece **uma vez** no cap. 0 e nos outros vira só o ícone + perguntas |
| **Lo que ya sabes / Lo que cambia** | Síntese | Fim de capítulo | Duas colunas lado a lado com ícones, em vez de duas caixas empilhadas |
| **Ficha de día** | Plano de 30 dias | Cap. 9 | Ficha com rótulos fixos (PLAN-04) + ícone `tiempo` + quadrado para marcar + pictograma da semana |
| **Pestaña de capítulo** | Navegar ao folhear e nas miniaturas do leitor de PDF | Margem externa de todas as páginas | Faixa vertical de 4 mm na borda externa com o número do capítulo; posição vertical diferente por capítulo; cor teal 60% |

### O.5 · VIS-12 · P2 — Páginas de navegação e acabamento (terceira análise)
| ID | Página atual | Problema observado | Correção |
|---|---|---|---|
| VIS-12a | — (nova, logo após o Índice) | O sistema visual novo (cores PT/ES, ícones, componentes) não tem legenda; hoje "Cómo usar este libro" (p.6) é só texto | **Página "Cómo leer este libro"**: uma linha por componente, com o próprio componente em miniatura à esquerda e 1 frase à direita: português (itálico teal) · español («…» redonda) · ✗ forma a evitar · ✓ forma recomendada · ícone de áudio + número · Consejo · Nota regional · Mini ejercicio · Soluciones · rotina. Em "Cómo usar este libro" (p.6) deixe só os acordos e remeta a esta página. |
| VIS-12b | Índice (p.4) | Lista de texto com pontilhados; nada antecipa o conteúdo; anexos sem subentradas | Índice visual: cada capítulo com miniatura (20 mm) da cena de abertura, cor/posição da aba (O.4), título e uma linha do que se aprende; Anexos A–F e Índice de palabras com subentradas. Manter os links atuais (testados: funcionam). |
| VIS-12c | Aberturas (p.5, 21, 34, 52, 64, 77, 93, 108, 129, 146) | O cabeçalho corrido «Capítulo N · Título» aparece logo acima do mesmo título | Suprimir cabeçalho corrido na página de abertura (`@page :first`-equivalente via `page: abertura`). |
| VIS-12d | Cabeçalhos e fólios (todas) | Sans cinza ~7 pt, difícil em tela pequena | 8 pt; número do capítulo em teal; fólio na margem externa. |
| VIS-12e | Soluciones (p.19, 33, 50, 63, 76, 91, 106, 126, 144, 164) | Só um título amarelo distingue a seção; fácil "espiar" por engano | Fundo creme `#f6f3ed` na página inteira + ícone `soluciones` no cabeçalho e aviso «Intenta antes de mirar» no topo; ao folhear, as páginas de soluções ficam reconhecíveis. |
| VIS-12f | — (nova, última página) | O livro termina no Anexo E, sem fechamento | Página "¿Y ahora?": o que fazer depois do dia 30 (texto já existente no cap. 9, «Si sigues…»), cartão do áudio na corgly.app com QR (só com URL confirmada, J.4.1) e convite a refazer a avaliação. |
| VIS-12g | Créditos (p.2–3) | Texto corrido em duas páginas, sem hierarquia de ficha técnica | Diagramar como ficha: título, edição, autor, direitos, IA (texto e imagens), banco Corgly, áudio, revisão, fontes tipográficas — em 1 página se couber. |

### CAP-01 · P2 · MR — capa (p.1; imagem embutida 832×1248 px, 151 ppi)
**Observado:** título em EB Garamond bem legível; sobretítulo "DESDE TU ESPAÑOL" em dourado espaçado; subtítulo e tagline em sans pequena; ilustração pictórica (dois adultos numa mesa, letreiro "PADARIA", caderno em branco); autor em sans negrito. Em miniatura de 120 px, a tagline vira uma mancha ilegível; nada na imagem comunica a passagem espanhol→português (a cena seria igual num livro de português para anglófonos); a xícara do homem tem uma marca vermelha de batom (artefato de geração, visível ao ampliar); a resolução é baixa para lojas que pedem capas de ~1600×2560 px (confirme o requisito da plataforma escolhida); o letreiro "PADARIA" foi gerado pelo modelo de imagem (texto gerado é frágil: deve ser sobreposto).
**Direção (o que mudar):**
1. **Remover a tagline** «Lo que ya se parece, el sonido que cambia la palabra y el portugués que de verdad se habla.» da capa (fica para a descrição da loja): é ilegível em miniatura. Se quiser sinalizar o áudio, use o selo «Con audio en corgly.app» (J.4.3), só depois de o áudio estar publicado.
2. **Assinatura contrastiva:** entre o subtítulo e a ilustração, um par tipográfico grande no sistema das figuras internas: `información → informação` (espanhol em terracota claro, português em teal claro sobre o fundo escuro; a parte que muda sublinhada **abaixo da linha de base**). Altura de x ≥ 4% da altura da capa. Sem bandeiras (bandeira = país, não língua).
3. **Narrativa visual:** a cena passa a mostrar Lucía (folha de personagem) apontando no caderno a palavra que acabou de ouvir de Thiago; o caderno mostra, **sobreposto em HTML/SVG**, `avó / avô` em letra manuscrita — liga a capa ao método do livro. Letreiro da padaria sem texto gerado; "PADARIA" sobreposto.
4. **Hierarquia:** sobretítulo (dourado) → título (branco, serif, 2 linhas) → subtítulo (branco 85%, sans) → par contrastivo → ilustração → autor. Margens laterais iguais (≥ 8% da largura).
5. **Arte:** gerar/reexportar a ≥ 1600×2400 px; sem artefatos (verificar mãos, xícaras, talheres, olhos).
6. **Teste de miniatura:** exportar a 120×180 px e 200×300 px; título e par contrastivo continuam legíveis (T.7).
**Preservar:** paleta (petróleo escuro, dourado, teal), título em serif, nome do autor, estilo pictórico.

### DES-02 · P2 · IC — semântica dos componentes
Hoje o amarelo serve a exercícios **e** a "Nota del libro"; "Nota regional" às vezes é texto corrido, às vezes caixa cinza («Nota del libro, para España», p.39, 99, 116). Aplique o sistema O.4 e esta tabela:
| Componente | Aparência |
|---|---|
| Exercício (cabeçalho) | barra amarela (atual) + ícone `ejercicio` |
| Soluções | título amarelo grande (atual) + ícone `soluciones` |
| Consejo (ex-"Nota del libro") | caixa com filete teal à esquerda, fundo neutro, ícone `consejo` |
| Nota regional | rótulo «Nota regional · España» em versalete + ícone `nota-regional`, sem caixa amarela |
| Forma a evitar | componente "Error típico" (O.4) |
| Lo que ya sabes / Lo que cambia | duas colunas (O.4) |
**Aceitação:** cada cor tem um só significado; tabela de componentes no relatório final.

### DES-03 · P2 · RR — espanhol citado com estilo de português
O livro diz (p.6): «La frase en portugués va en cursiva», mas palavras **espanholas** citadas também saem em itálico teal (ex.: p.8 *llamar*; p.34 *ocho*, *auto*, *ll*, *y*). O leitor perde o código de cores PT/ES, que agora vale também para todas as figuras (O.1).
**Correção:** itálico teal **só** para português. Formas espanholas citadas: redonda entre «…» (ou terracota em figuras). Implemente marcando o português com `lang="pt-BR"` (A11Y-01) e estilizando por idioma. Revise caso a caso (muitas ocorrências nos caps. 0, 2 e no Anexo B).

### DES-04 · P3 · MR — mancha tipográfica
Texto justificado em coluna estreita (A5) gera linhas frouxas (ex.: p.152, «Comprensión: comprueba en la solución o en el audio.»). Teste `text-align: left` (bandeira à direita) com hifenização moderada, ou mantenha justificado com `hyphenate-limit-chars: 6 3 2` e `word-spacing` máximo controlado; escolha pela inspeção de 10 páginas densas.

---

## SEÇÃO P — Programa de imagens e correção das figuras

### P.1 · VIS-05 · P1 — Inventário do banco Corgly (fazer primeiro)
A auditoria **não teve acesso** a `../corgly-desktop/public/` (a sessão não estava ligada ao computador do autor). Os nomes conhecidos por `images-plan.md` (`ponte`, `janela`, `cadeira`, `rua`, `presunto`, `borracha`, `pão`, `cachorro.png`) indicam que os arquivos são nomeados pela palavra portuguesa — use isso.
1. Liste recursivamente todas as imagens (`png`, `webp`, `jpg`, `svg`) de `../corgly-desktop/public/` com caminho, dimensões, transparência e peso; gere folhas de contato (24 por folha) e **olhe todas**.
2. Normalize os nomes (minúsculas, sem acento, sem extensão, `_`/`-` → espaço) e cruze com a lista de palavras portuguesas do livro: extraia todos os trechos em itálico dos `.md` (são o português; ver DES-03), tokenize, lematize de forma simples (plural → singular, feminino → masculino quando aplicável) e conte frequências.
3. Gere `layout/inventario-imagens.csv` com: `palabra_pt, capitulos, frecuencia, archivo_corgly, coincide_significado (sí/no/dudoso), estilo_coincide (sí/no), resolucion_ok (≥ 1024 px), usar (sí/no), motivo`.
4. **Verifique o significado de cada imagem antes de usar.** Exemplo já conhecido: `cachorro.png` é um filhote; no livro *cachorro* = cão adulto → **não usar**; gerar um cão adulto em R2.
5. Não use imagens com texto embutido, logotipos, marcas, pessoas reais reconhecíveis ou interfaces do app.
6. Registre a licença/permissão de uso do banco nos créditos (EST-02), com texto fornecido pelo autor.

Palavras concretas do livro que devem ser procuradas no banco (frequência no texto entre parênteses), por prioridade: *casa* (38), *café* (28), *carro* (24), *banco* (19), *mercado* (19), *rua* (17), *janela* (17), *presunto* (17), *copo* (15), *livro* (13), *filho* (13), *pão* (12), *olho* (12), *borracha* (12), *oficina* (12), *rato* (11), *cadeira* (11), *noite* (10), *ponte* (10), *mesa* (9), *cachorro* (9), *chave* (8), *festa* (8), *água* (8), *praia* (7), *tia* (7), *mãe* (8), *avó/avô* (33), *chuva* (5), *leite* (7), *árvore* (4), *nariz* (4), *sol* (4), *rosa* (4), *pneu* (4), *porta* (5), *aeroporto* (5), *prédio* (5), *estação* (4), *praça* (4), *sanduíche* (3), *cozinha* (3), *escola* (3), *polvo* (3), *bolo* (2), *xícara*, *taça*, *mel*, *papel*, *doce*, *lã*, *mala*, *celular*, *ônibus*, *relógio*.

### P.2 · VIS-06 · P1 — Regras de geração de imagens (Codex e Grok)
As duas IAs executoras geram imagens. Para que o livro não vire uma colagem de estilos:
1. **Nenhum texto dentro de imagem gerada.** Letreiros, cadernos, telas, embalagens e placas saem em branco; todo texto é sobreposto depois em HTML/SVG pelo `render_figures.py`. Inclua isso em todo prompt e rejeite imagens com letras.
2. **Use referências.** Sempre que a ferramenta permitir, envie como referência visual a capa (R1) ou 2–3 objetos do banco Corgly (R2) e as folhas de personagem (O.2). Gere a folha de personagem primeiro e reutilize.
3. **Ferramenta:** gere todas as imagens R1 e R2 com o **imagegen do Codex CLI**, seguindo a Seção W e o manifesto `layout/imagegen-manifest.yaml` (Apêndice 1). O Grok faz a revisão cruzada de QA (P.7) e não gera imagens finais, para não misturar estilos. Se o autor decidir usar o Grok para gerar, a regra é a mesma: uma só ferramenta por registro, registrada no relatório.
4. **Texto dos prompts:** o texto canônico (estilo R1, estilo R2, elenco, proibição de texto, negativos) está em W.3 e já vem composto, entrada por entrada, no manifesto. Não reescreva os prompts de memória: copie do manifesto; se mudar algo, mude no manifesto e registre.
5. **Tamanhos de saída:** os do manifesto (R1 aberturas 1536×1024; R1 retratos e quadros 1024×1024; R2 1024×1024 com fundo transparente; capa 1024×1536). A capa precisa de ≥ 1600×2400 para as lojas: amplie com um upscaler e confira nitidez a 100% (W.5). No PDF, exportar R1 em JPEG q85 e R2 em PNG otimizado; meta de peso total do PDF ≤ 30 MB (T.8).
6. **Registro obrigatório** (`layout/imagens-log.csv`): `id, registro, ferramenta, modelo/versão, data, prompt completo, referências usadas, arquivo_original, arquivo_final, revisado_por, aprovado (sí/no), motivo`. Guarde os originais sem edição no acervo interno (como já pede `images-plan.md`). Confirme nos termos da ferramenta usada que o uso comercial é permitido e registre.
7. **Créditos:** declarar quais imagens foram geradas por IA e quais vêm do banco Corgly (EST-02).
8. **Fidelidade cultural** (checar em cada cena): pão francês na padaria; *misto quente*/sanduíche de presunto e queijo na lanchonete; tomadas, placas de rua e ônibus urbanos genéricos do Brasil sem marcas; mão de direção à direita; preços sobrepostos em R$ quando houver; clima e vegetação urbanos plausíveis.
9. **Significado acima de tudo:** a imagem mostra o sentido **português** da palavra (como já faz IMG06). Nunca desenhe o sentido espanhol do falso amigo, a não ser num quadro explicitamente marcado `✗` dentro de um componente "Error típico".

### P.3 · VIS-07 · P1 — Plano de imagens por capítulo
Tipos: **B** = banco Corgly · **G** = gerar (R1/R2) · **S** = SVG por código (R3) · **C** = componente HTML/CSS. Cada linha vira uma entrada em `images-plan.md` (P.6). As cenas com fala usam o elenco (O.2) e balões sobrepostos. Toda frase nova em português entra na revisão nativa (S.3).

**Cap. 0 — Ya sabes mucho portugués**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V0-01 | Abertura | G R1 + C | Lucía numa rua comercial lendo vitrines e placas; rótulos sobrepostos: *informação* (información), *farmácia* (farmacia), *padaria* (panadería), *hoje* (¿?) — o último com interrogação | Grande parte se reconhece; as palavras curtas travam |
| V0-02 | "Un mapa de correspondencias" | S | IMG01 refeita (P.5, IMG-01) | Três graus de parecido |
| V0-03 | "Tu primer ejercicio de lectura" | G R1 + C | Cena noturna do parágrafo: prédios, lua, ruas, comida; **sem rótulos** na página do exercício; na Solução, a mesma imagem com rótulos *prédios*, *lua*, *ruas* | Decodificar pelo contexto e conferir depois |
| V0-04 | "Frases para usar desde hoy" | C + G R1 | 6 balões (as 6 frases) em grade 2×3, cada um com mini-retrato de Lucía em expressão correspondente (confusa, pedindo calma, procurando, agradecendo) + ícone `audio` | Frases de sobrevivência memoráveis |
| V0-05 | "Cómo está organizado el libro" | S | Mapa de percurso: Sonidos (1–2) → Palabras (3–4) → Gramática (5–7) → Habla (8) → Plan (9), com os ícones dos capítulos | Visão do caminho |
| V0-06 | "Diagnóstico de partida" | C | Folha de resposta imprimível com caixas, rubrica (AVA-01) e espaço para data | Avaliação comparável |

**Cap. 1 — Siete vocales, no cinco**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V1-01 | Abertura | G R1 + C | Lucía num almoço de família com uma avó e um avô; rótulos *avó* (abuela) e *avô* (abuelo) sobre as pessoas | Par mínimo que muda a pessoa |
| V1-02 | "La regla 7-5-3" (substitui IMG02) | S | **Trapézio vocálico**: as 5 vogais espanholas (terracota) e as 7 orais tônicas do PB (teal) nas posições articulatórias, [ɛ] e [ɔ] destacadas; eixo "boca más cerrada ↔ más abierta"; abaixo, as palavras-exemplo *café, avó, você, avô* | Onde ficam as vogais novas |
| V1-03 | Após V1-02 | S | Perfil da boca (corte sagital simplificado) lado a lado: *ê* (mandíbula mais alta) × *é* (mandíbula mais baixa), com seta de abertura | Instrução articulatória da p.22 |
| V1-04 | "Pares mínimos" | B/G R2 + C | Três pares mínimos ilustrados: *avó/avô* (mini-retratos), *sede* (copo d'água — sede de tener sed) × *sede* (prédio de escritório), *olho* (olho) × *olho* (pessoa olhando = yo miro) | O som muda o sentido |
| V1-05 | "Pistas ortográficas" | S | IMG03 mantida (P.5) | Acento agudo × circunflexo |
| V1-06 | "Metafonía" | B/G R2 | *novo* (carro novo, uma unidade) × *nova* (casa nova); *porco* (um porco) × *porcos* (três porcos) | Vogal abre no feminino/plural |
| V1-07 | "Las átonas que se escapan" | S | Palavra *nome* com a vogal final esmaecendo de *e* para [i], e *menino* → [miˈninu], tipográfico | Redução átona |

**Cap. 2 — Nasales y sonidos nuevos**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V2-01 | Abertura | G R1 + C | Padaria: Dona Cida entrega um pão a Lucía; rótulos *pão* e *Bom dia!* em balão | Nasais em situação real |
| V2-02 | "Las vocales nasales" (substitui IMG04) | S | Dois cortes sagitais: *lá* (véu palatino levantado, ar só pela boca) × *lã* (véu abaixado, ar pela boca e pelo nariz, setas); terceiro quadro *bem*: lábios abertos no final | Mecanismo da nasal e o erro do -m |
| V2-03 | Junto a V2-02 | B/G R2 | Par mínimo ilustrado *lã* (novelo de lã) × *lá* (mão apontando longe) | Ver o contraste |
| V2-04 | "t y d antes de i" | S | Posição da língua: *t* espanhol (ponta nos dentes) × [tʃ] (lâmina no palato), com *tia* e *cidade* | Palatalização |
| V2-05 | "La r fuerte" | B/G R2 + S | *carro* (carro) × *caro* (etiqueta de preço) + ícone de onde nasce o som (garganta) | Par *rr/r* e lugar do som |
| V2-06 | "s y z" | G R1 | Lucía com os dedos na garganta dizendo *casa*; ondas de vibração desenhadas | Sentir a sonoridade (instrução da p.41) |
| V2-07 | "s y z" | B/G R2 | Par mínimo *doce* (doce/bombom) × *doze* (relógio marcando 12 ou número 12 sobreposto) | Par com significado claro |
| V2-08 | "La l final" | S | *Brasil* com o *l* transformando-se em *u* + desenho dos lábios arredondados; *mal/mau* com o mesmo som | l → u |
| V2-09 | "nh y lh" | B/G R2 | *banho* (banheira/chuveiro), *filho* (menino), *mulher* (mulher adulta) | Palavras do exercício com imagem |
| V2-10 | "La vocal de apoyo" | S | *pneu* com o [i] "fantasma" inserido entre *p* e *n* (letra fantasma em cinza), ícone de pneu R2 | Epêntese |
| V2-11 | Fim do capítulo (substitui IMG05) | C | Tablero de seis sons (P.5, IMG-02) com um objeto R2 por ficha | Síntese |

**Cap. 3 — Falsos amigos**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V3-01 | Abertura | G R1 + C | Lanchonete: Lucía pede, Thiago ri; balão sobreposto *Tem sanduíche de presunto?* | O falso amigo em situação |
| V3-02 | "El antivirus" | S | Fluxo de 3 passos com ícones: detectar (lupa) → probar (frase) → guardar (cartão) | Rotina do capítulo |
| V3-03 | "La red de los recipientes" | B/G R2 + C | Tríptico *xícara* (taça de café) · *taça* (taça de vinho) · *copo* (copo d'água), com a glosa espanhola embaixo | A rede que não coincide |
| V3-04 | "La lista comentada" | B/G R2 + C | Cartões ilustrados para **todos** os falsos amigos concretos: *polvo* (polvo), *presunto* (presunto cozido fatiado), *cachorro* (**cão adulto**, gerar), *borracha* (borracha), *rato* (rato), *oficina* (oficina mecânica), *grávida* (mulher grávida, R1 retrato), *ruivo* (homem ruivo, R1 retrato), *largo* (rua larga com seta de largura), *pegar* (mão pegando o sal / pai buscando filho na escola), *acordar* (pessoa acordando com despertador), *brincar* (crianças brincando) | Ver o sentido português, não o espanhol |
| V3-05 | "Cuando cambia el género" | B/G R2 | *a ponte* (ponte do banco Corgly), *o leite*, *a viagem* (mala), *a árvore*, *o nariz*, com o artigo grande em teal | Artigo colado à imagem |
| V3-06 | "Una escena" | C + G R1 | Três tiras de 3 quadros: lanchonete (Lucía × Thiago no balcão), papelaria (Lucía × vendedor), oficina (Seu Jorge × Lucía) | Diálogos com falante e cena |

**Cap. 4 — Palabras que no adivinas**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V4-01 | Abertura | G R1 + C | Lucía numa janela olhando a rua, cadeira ao lado; rótulos *janela*, *rua*, *cadeira* | Palavras opacas no lugar |
| V4-02 | "Cuatro cajones" | S | Quatro gavetas com ícone e 2 palavras cada | Classificar antes de estudar |
| V4-03 | "El núcleo" | B R2 | IMG07 corrigida (P.5, IMG-07) | — |
| V4-04 | "Cadê / onde" | G R1 ×2 | Esquerda: Thiago revirando a mochila (*Cadê meu celular?*); direita: Lucía com mapa no celular (*Onde fica o banco?*); balões sobrepostos | A diferença de uso, numa imagem |
| V4-05 | "Já / ainda" | S | Linha do tempo: *já* (ação feita, à esquerda de "agora") × *ainda não* (ação à direita) | Aspecto em uma linha |
| V4-06 | "A gente" | G R1 ×2 | Esquerda: Lucía e amigos (*a gente* = nós, apontando para si mesmos); direita: multidão (*as pessoas* = la gente) | A armadilha de significado |
| V4-07 | "Bloques hechos" | C | Bloques como balões com ícone `audio` | Memorizar inteiro |

**Cap. 5 — Lo que el español no tiene**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V5-01 | Abertura | G R1 + C | Lucía no aeroporto, ao telefone com Thiago; balão *Quando você chegar, me liga.* | A forma num uso real |
| V5-02 | "El futuro de subjuntivo" (substitui IMG08) | S | Linha do tempo: "agora" | zona "todavía no pasó" com os gatilhos *quando, se, assim que, enquanto, quem* sobre ela; abaixo, "hábito real" com *Se chove, eu fico em casa* | Quando usar (IMG-03 corrigida) |
| V5-03 | "Se chove / Se chover" | G R1 ×2 | Esquerda: Lucía em casa num dia de chuva, calendário com vários dias marcados (hábito); direita: previsão do tempo de amanhã com nuvem e "?" | Hábito × condição futura |
| V5-04 | "Cómo se forma" | S | Esteira de transformação: *fizeram* → corta *-am* → *fizer* (6 verbos), com a tesoura como ícone | Regra sem exceções |
| V5-05 | "El infinitivo personal" | S | Diagrama de sujeitos: "Llegamos temprano" (nós) → seta → "para **vocês** terem tempo" com a terminação *-em* destacada ligada a *vocês* | Por que o infinitivo leva pessoa |
| V5-06 | "Dónde lo vas a oír" | C + G R1 | O diálogo A/B vira tira de 4 quadros (Lucía e Thiago carregando malas) | Contexto do diálogo |

**Cap. 6 — Pronombres a la brasileña**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V6-01 | Abertura | G R1 + C | Balcão da padaria; Thiago: *Me dá um café?*; Dona Cida servindo | Próclise no pedido |
| V6-02 | "El pronombre va antes" (substitui IMG09) | S | Blocos de palavras como peças: PT `[Me] [dá] [um café]` × ES `[Da][me] [un café]` com a peça *me* colada (sem espaço) | Posição do clítico (IMG-08 corrigida) |
| V6-03 | "El objeto que no está" | C + G R1 | Tira de 2 quadros: Thiago *Você comprou o pão?* / Lucía mostra o saco de pão: *Comprei.* — o pão aparece no quadro; nota: «el objeto se ve; no se repite» | Objeto nulo |
| V6-04 | "*Este*, *esse*, *aquele*" | S + B R2 | Cena esquemática com falante (Lucía), ouvinte (Thiago) e três chaves: perto de Lucía (*esta/essa chave aqui*), perto de Thiago (*essa chave aí*), longe (*aquela chave lá*) | Distâncias e *aqui/aí/lá* |
| V6-05 | "*Te* y *pra você*" | G R1 | Thiago entrega um presente a Lucía: balão *Comprei um presente pra você.* | Construção com *pra você* |

**Cap. 7 — Trampas pequeñas**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V7-01 | Abertura | G R1 + C | Lucía na porta da padaria; balão com `✗ Vou a comprar pão` em terracota (sem tachado) e, abaixo, `✓ Vou comprar pão` em teal | A armadilha principal |
| V7-02 | Primeira a sexta trampa | C | Uma tarjeta "Error típico" por armadilha (seis), com ícone | Padrão visual de erro |
| V7-03 | "Cuarta trampa" (substitui IMG10) | S | Peças que se fundem: `em + o → no`, `de + a → da`, `por + o → pelo`, `a + a → à`, com animação estática (antes/depois) | Contrações |
| V7-04 | "Quinta trampa" | S | Duas linhas do tempo: *fiz* (um ponto antes de "hoy") × *tenho feito* (série de pontos até "hoy") | Aspecto, não tempo |
| V7-05 | "*Ser*, *estar* y *ficar*" | S | Árvore de decisão curta: ¿identidad/profesión? → *ser* · ¿estado/lugar de algo móvil? → *estar* · ¿dónde queda un lugar fijo / quedarse / cambio? → *ficar* (com *é perto* aceito, GRAM-01) | Escolher pelo trabalho da frase |
| V7-06 | "*Tem*, *há* y *existe*" | G R1 ×2 | Rua com um mercado (*Tem um mercado perto.*) × Lucía com chave do carro (*Eu tenho um carro.*) | "Hay" × posse |
| V7-07 | "*Por* y *para*" | S | Setas: *para* → destino/finalidade (seta para alvo); *por* → caminho (seta atravessando a praça), motivo (coração) | Funções |
| V7-08 | "*Assistir*" | B/G R2 | Pessoa assistindo a um filme (TV/cinema) | *assistir* = ver |

**Cap. 8 — Hablar como en Brasil**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V8-01 | Abertura | G R1 + C | Ponto de ônibus: Lucía pergunta a Seu Jorge; balão *O senhor sabe onde fica a estação?* | *O senhor* em uso |
| V8-02 | "*Tu* en Brasil" (substitui IMG11) | S | **Mapa esquemático do Brasil** com as cinco grandes regiões (contornos de estados de fonte pública, ex.: malhas do IBGE — cite a fonte nos créditos): Sul, Nordeste (exceto a maior parte da Bahia), Norte e Rio de Janeiro hachurados "se oye *tu*"; São Paulo "casi solo *você*"; legenda «Esquema simplificado según [F63]; el uso real varía por ciudad, edad y relación» | Variação regional do *tu*, com a ressalva |
| V8-03 | "Formas reducidas" | S | Tipografia que encolhe: *está → tá*, *para → pra*, *você → cê*, *não é → né*, com ícone `audio` | Redução fonética |
| V8-04 | "El diminutivo" | B/G R2 | *café → cafezinho* (xícara pequena oferecida), *minuto → minutinho* (relógio) | Diminutivo funcional |
| V8-05 | "Cuatro intercambios" | C + G R1 | Quatro tiras: pedir ajuda (Lucía × Seu Jorge), comprar comida (Lucía × Dona Cida), colega (Lucía × Thiago), negativa (Thiago convida, Lucía recusa) — falantes identificados | Diálogo com situação |
| V8-06 | "Cuando no entendiste" | S | Fluxo de reparação: não entendi → *Pode repetir?* → *mais devagar?* → *É isso mesmo?* | Estratégias de reparo |

**Cap. 9 — Plan de 30 días**
| ID | Onde | Tipo | Conteúdo | O que ensina |
|---|---|---|---|---|
| V9-01 | Abertura | G R1 + C | Lucía à mesa com caderno, cartões e fones; calendário na parede (sem texto gerado) | Rotina possível |
| V9-02 | "Cómo es una sesión" | S | Ciclo de 3 passos com ícones: recordar → practicar → anotar → (volta) | Estrutura fixa |
| V9-03 | "Espaciar los repasos" | S | Linha de dias com repasos em intervalos crescentes, rotulada «Ejemplo de ritmo, no una regla» (sem números de estudo) | Espaçamento |
| V9-04 | "Mezclar, pero con criterio" | S | Dois montes de cartões: "palabras" (separados) × "gramática" (embaralhados) | Quando intercalar |
| V9-05 | IMG12 | S | Tracker imprimível com quadradinhos e pictograma por semana (P.5, IMG-11) | Acompanhamento |
| V9-06 | Dias 1–30 | C | Ficha de día (O.4) com pictograma da semana (ouvido / cartão / engrenagem / balão) | Escaneabilidade |

**Anexos**
| ID | Onde | Tipo | Conteúdo |
|---|---|---|---|
| VA-01 | Anexo A | B/G R2 + C | Miniatura (24 mm) do objeto ao lado de cada falso amigo concreto (reaproveita V3-04) |
| VA-02 | Novo Anexo F «Para imprimir» | C | (a) Folhas de resposta das avaliações A e B; (b) tracker de 30 dias; (c) **cartões recortáveis**: frente = imagem R2 + palavra PT, verso = glosa ES + frase de prova, para os falsos amigos e as palavras opacas dos caps. 3–4 (usados nos Dias 8 e 11) |
| VA-03 | Anexo C | C | Cartão do áudio na corgly.app com QR code (só com URL confirmada, J.4.1) |

**Limites para não inflar o livro:** aberturas em **meia página** (não página inteira); tiras em faixa de no máximo 1/3 de página; cartões de falsos amigos em grade de 2 colunas. Orçamento: até **+28 páginas** no total (Anexo F incluído). Se passar, reduza primeiro tamanhos, depois retire as imagens de menor valor (ordem de corte: V0-05, V9-04, V4-02, V7-08, V8-04).

### P.4 · VIS-08 · P1 — Prompts de cada imagem
Todos os prompts estão prontos no **Apêndice 1** (`layout/imagegen-manifest.yaml`): 111 entradas — 4 folhas de personagem, a capa, 11 aberturas, 56 cenas/retratos/quadros de tira, 32 objetos R2 a procurar no banco antes de gerar, e 7 objetos do banco Corgly a reutilizar sem gerar. Diagramas (tipo S) **não** são gerados por IA: desenhe em SVG (mapas e cortes articulatórios gerados por IA saem errados). Em especial: V6-04 (*este/esse/aquele*) é SVG com três figuras simples e a chave R2; V8-02 (mapa do *tu*) usa malha pública de estados, simplificada no código, com a fonte registrada.

### P.5 · Correção das 12 figuras existentes
**Regras gerais (IMG01–IMG12):**
- Texto das figuras como **texto real** (SVG com texto ou HTML/CSS), não rasterizado. Só os objetos 3D ficam em bitmap.
- Corpo mínimo de **8 pt na página** (hoje os rótulos internos medem cerca de 5–6 pt: ex. "se lee sin esfuerzo", "no es el jamón curado", "Seguir después es opcional").
- `alt` curto em cada `<img>`/`<svg>` + legenda que diga o essencial (a informação não pode existir só na imagem).
- Não repetir a mesma frase três vezes (texto do corpo + rodapé interno + legenda), como acontece hoje em IMG01.
- Aplicar O.1 (teal = PT, terracota = ES) e acrescentar objetos R2 onde a figura tratar de palavras concretas.

### IMG-01 · P0 · EC — IMG01 (p.9) "Tres grados de parecido"
- **Observado:** a legenda e o corpo dizem «Subrayado, lo que cambia», mas o traço passa **pelo meio** das letras (tachado) em *cidade/ciudad*, *porta/puerta*, *falar/hablar*, *lua/luna*, *olho/ojo*, *banho/baño*, *información*; só *ção* de *informação* e *canção* aparece sublinhado. As formas portuguesas corretas parecem riscadas como erro.
- **Erros de conteúdo:** (a) *novo/nuevo* está em "Casi igual" mas é o mesmo padrão de *porta/puerta* (ue→o) da coluna "Cambia la forma"; (b) *informação/información* em "Casi igual" e *canção/canción* em "Cambia el sonido" são a mesma correspondência *-ción/-ção* em duas categorias; (c) *banho/baño* em "Cambia el sonido" contradiz o cap. 2 («Si sabes decir *niño*, sabes decir *banho*», p.43); (d) em *lua*, o destaque cai no *a*, mas o que muda é o *n* ausente; (e) em *cidade/ciudad* destaca-se "dade/dad" inteiro.
- **Recomposição (mesmo formato 3 colunas):**
  - **Casi igual — se lee sin esfuerzo:** *família / familia*, *problema / problema*, *natural / natural* (destacar só o acento de *família*).
  - **Cambia la forma — suele cambiar así:** *porta / puerta* (o/ue), *falar / hablar* (f/h), *informação / información* (ção/ción). Destaque: sublinhado **abaixo da linha de base** (text-decoration com offset ≥ 2 px na escala final) + cor.
  - **Cambia el sonido — se escribe parecido, suena distinto:** *casa* [ˈkaza], *tia* [ˈtʃia], *Brasil* [braˈziw]; sob cada uma, em cinza, a palavra espanhola (*casa*, *tía*, *Brasil*). Destaque na letra cujo som muda (*s*, *t*, *l*).
  - Rodapé único: «Arriba, portugués. Abajo, español. En color, lo que cambia.» — e remover a repetição na legenda HTML.
- **Corpo (p.9):** ajustar o parágrafo «El dibujo junta el mapa en tres columnas…» para as novas colunas e trocar «La letra subrayada» por «Lo que está en color».
- **Arquivos:** `00-ya-sabes-mucho-portugues.md`, `images-plan.md` (descrição de IMG01), `render_figures.py`, `img01-lo-que-ya-sabes.(svg|png)`.
- **Aceitação:** inspeção visual a 110 dpi: nenhum traço cruza o miolo das letras; cada par está numa só categoria coerente com os caps. 0–2.

### IMG-02 · P1 · EC — IMG05 (p.46) "Seis sonidos nuevos"
- **Erros:** ficha "t y d antes de i" com *cidade* e «suena che / la d, con vibración» (*cidade* não tem *t*; o som de *d* é "dy", não "che"); «j como la y de Río» (ambíguo, e no Río de la Plata muitos falantes têm [ʃ]); «no una rr» (absoluto: a vibrante também se entende, como diz a p.39); ficha "j y ch" sem exemplo com *ch*; "L al final" com maiúscula fora do padrão; "s entre vocales" com *caça* (que tem *ç*).
- **Nova versão das fichas:** "t y d antes de i — *tia · cidade* — *t* como «ch», *d* como «dy»"; "r fuerte — *carro* — como una *j* suave"; "l al final — *Brasil* — se oye *u*"; "s y ç — *casa / caça* — *casa* con [z], *caça* con [s]"; "j y ch — *hoje · chuva* — ninguna es la jota española"; "nh y lh — *banho · filho* — *nh* como *ñ*; *lh*, un solo sonido".
- **Legenda:** «Seis de los ajustes del capítulo. En cada ficha, la pista es cómo se oye.» (ver FON-09).

### IMG-03 · P1 · EC — IMG08 (p.80)
«*Se eu puder , vou com você.*» → remover o espaço antes da vírgula. Verifique os outros dois exemplos com o mesmo gerador.

### IMG-04 · P2 — IMG02 (p.23)
Os dois quadros se chamam «Abierta: se oye distinta» e «Cerrada: se oye distinta» (rótulos que não distinguem nada). Trocar por «Abierta» / «Cerrada». Acrescentar sob cada círculo da fila portuguesa o símbolo [a ɛ e i ɔ o u] (o leitor pode crer que toda vogal aberta leva acento escrito).

### IMG-05 · P2 — IMG04 (p.36)
Texto «La -m no cierra la boca» → «Con la *-m* final, los labios no se cierran». Opcional (MR): substituir os três cartões de texto por um corte sagital simples com setas de ar (boca+nariz em *lã*; só boca em *lá*; lábios abertos em *bem*).

### IMG-06 · P2 — IMG06 (p.55)
Rótulos «portugués» / «en español» podem ser lidos como "em espanhol, *borracha* é goma de borrar" (o contrário). Trocar por «palabra portuguesa» / «significa». Rodapé «A la derecha, el sentido verdadero.» → «A la derecha, lo que significa en español.» Manter *cachorro* sem desenho (decisão correta, explicada na p.56).

### IMG-07 · P2 — IMG07 (p.67)
Os objetos encostam/sobrepõem as palavras *janela* e *rua*. Garantir espaço ≥ 12 px na escala final entre ícone e palavra. Glosa de *ficar*: «quedarse, quedar, ponerse» (o cap. 7 usa muito "quedar" = localização).

### IMG-08 · P2 — IMG09 (p.94)
O lado espanhol separa «Da   me   un café» em três blocos distantes, sugerindo "Da me". Mostrar «Da**me** un café» como uma palavra, com *me* colorido. Reduzir o vazio interno dos cartões.

### IMG-09 · P2 — IMG10 (p.114)
Metade inferior das três colunas vazia; reduzir a altura. Acrescentar às fórmulas *a + a = à* e *por + o = pelo* (o texto diz que *pelo/pela* são as mais difíceis [F48]). No corpo (p.114), «Los tres letreros» → «Las tres fichas».

### IMG-10 · P2 — IMG11 (p.132)
«Sur, Nordeste, Norte y Río» → «Sur, Nordeste, Norte y Río de Janeiro»; «se oye en unas regiones» → «se oye en algunas regiones»; centralizar o texto da terceira coluna (hoje desalinhado à esquerda).

### IMG-11 · P2 — IMG12 (p.150)
Rótulos das semanas: "sonidos / vocabulario / gramática / registro" → "sonidos / palabras / gramática / habla" (iguais ao texto). Texto "Seguir después es opcional." a ≥ 8 pt.

### IMG-12 · P3 — IMG03 (p.26)
Correta. Reduzir o vazio inferior dos dois painéis.

### P.6 · VIS-09 · P1 — `images-plan.md` como contrato
Reescreva `images-plan.md` com uma linha por imagem (as 12 existentes corrigidas + as novas de P.3 + capa): `id, capitulo, ancla (título da seção), tipo (B/G/S/C), registro (R1/R2/R3), proposito_didactico, texto_superpuesto (PT e ES, exatamente como no livro), alt, proporcion_final, archivo_fuente, archivo_final, origen (Corgly/IA/código), estado`. O marcador no Markdown passa a ser `<!-- figura: V3-04 -->`. O `render_figures.py` lê o contrato, compõe os textos sobrepostos e falha se faltar `alt` ou se o texto sobreposto divergir do Markdown.

### P.7 · VIS-10 · P1 — Controle de qualidade de cada imagem
Antes de aprovar uma imagem, inspecione-a ampliada e marque no `imagens-log.csv`:
1. O objeto/cena corresponde ao **sentido português** da palavra ou frase? (ex.: *cachorro* adulto; *rato* animal; *oficina* = mecânica; *polvo* = polvo do mar)
2. Há qualquer letra, número ou pseudo-texto gerado? → rejeitar ou limpar.
3. Mãos, dedos, olhos, xícaras, talheres, óculos sem defeitos? Nada incoerente (como a marca de batom na xícara do homem na capa atual)?
4. Personagens iguais às folhas (O.2): cabelo, idade, roupa-base, tom de pele?
5. Estilo igual ao registro (R1 pictórico / R2 3D suave)? Ao lado de 3 imagens já aprovadas, parece da mesma família?
6. Fidelidade cultural (P.2.8) e ausência de estereótipos?
7. Legibilidade na página: rótulos sobrepostos ≥ 8 pt, contraste ≥ 4,5:1 sobre a imagem (usar fundo/sombra sutil no rótulo quando necessário)?
8. `alt` escrito em espanhol, descrevendo o que ensina (ex.: «Una taza de café, una copa de vino y un vaso de agua: *xícara*, *taça* y *copo*»)?
Uma segunda passada de QA deve ser feita por outra instância (ex.: Grok revisa o que Codex gerou e vice-versa), registrando discordâncias.


---

## SEÇÃO Q — Diagramação

### LAY-01 · P1 · EC — páginas e quebras
| Problema | Páginas | Regra/ação |
|---|---|---|
| Páginas com 2–5 linhas antes de "Soluciones" (quebra forçada) | 18, 32, 90, 105, 125, 163 | Mantenha "Soluciones" em página própria (decisão pedagógica), mas evite as sobras: reduza espaçamentos da "Rutina de práctica" ou condense "Lo que cambia" para caber na página anterior. Critério: nenhuma página interna de capítulo (exceto a última de "Soluciones") termina antes de 40% da altura útil. |
| Meia página vazia antes de figura | 45 (IMG05), 79 (IMG08); também 113 e 131 com ~35% vazios | Limitar `figure { max-height: 60% da página }` e/ou mover o marcador `<!-- figura -->` um parágrafo depois; `figure { break-inside: avoid }` só para figura+legenda. |
| Título órfão | 172 ("Anexo E / Fuentes, por el código" no pé, conteúdo na 173) | `h2, h3, h4 { break-after: avoid; }` |
| Listas de exercício partidas | 7–8 (só o item 1 na p.7), 60–61 (só o item a na p.60), 12–13, 13–14 | `.ejercicio ol, .ejercicio ul { break-inside: avoid; }` para listas ≤ 10 itens; `p, li { orphans: 3; widows: 3; }` |
| Caixa "Nota del libro." vazia | 118 | Ver EST-01 |
| Dias do plano em parágrafo corrido | 151–158 | Ver PLAN-04 |

### Q.1b · VIS-11 · P1 — Ritmo visual e encaixe das imagens novas
- **Densidade:** nos caps. 0–9 (fora de "Soluciones"), nenhuma sequência de mais de **3 páginas seguidas** sem elemento visual (figura, cena, objeto, tira, diagrama ou componente com ícone e imagem). Nos anexos A e F, imagens conforme VA-01/VA-02. Medir com T.11.
- **Aberturas:** sempre no topo de página nova; meia página; o texto do capítulo começa na mesma página.
- **Tiras e cartões:** `break-inside: avoid`; tiras com no máximo 4 quadros por linha; legendas ES coladas ao quadro.
- **Proximidade:** cada imagem aparece na mesma página ou na seguinte do parágrafo que a cita; nunca antes dele.
- **Respiro:** margem de 6 mm entre imagem e texto; nada encostado na mancha (ver a colisão atual em IMG07).
- **Resolução efetiva:** ≥ 250 ppi para R2 e R3 rasterizados; ≥ 200 ppi para R1 no tamanho impresso na página.
- **Peso:** o PDF final ≤ 30 MB (T.8); se passar, reduzir qualidade JPEG das cenas antes de reduzir tamanho.

### Q.2 · Hifenização
Palavras portuguesas são hifenizadas com regras do espanhol: p.63 «O ca‐rro ficou na oficina» (em português, *car-ro*). Ao marcar `lang="pt-BR"` (A11Y-01), o WeasyPrint aplica o dicionário português; se não houver dicionário pt-BR instalado, use `hyphens: manual` nos trechos em português. **Aceitação:** nenhuma divisão *ca-rro*, *pá-ssaro* em palavras portuguesas.

### Q.3 · Legendas
As legendas HTML sob as figuras (sans cinza ~8 pt) repetem o texto do corpo. Mantenha legendas de 1 frase, ≥ 8,5 pt, contraste ≥ 4,5:1.

### Q.4 · Leitura em celular
O PDF A5 de página fixa exige zoom em telas pequenas. MR (P3): gerar também uma edição EPUB reflowable a partir dos mesmos Markdown, com as figuras em SVG; não é obrigatório para esta edição.

### Q.5 · P3 — refinamentos
- Marcação de letras citadas inconsistente (p.34: «una t que suena como ch» em redonda; noutras páginas em itálico): padronizar letras citadas em itálico.
- Índice (p.4): acrescentar subentradas Anexo A–E (e F, se criado).
- Índice de palavras (novo, ao fim dos anexos): cada palavra portuguesa ensinada → página(s) onde é explicada, com miniatura R2 quando houver; gerado por script a partir dos itálicos do Markdown (DES-03), revisado à mão para tirar ruído.

---

## SEÇÃO R — Acessibilidade e produção digital

### A11Y-01 · P1 · EC
**Observado (`pdfinfo`/`pypdf`):** `Tagged: no`; sem `/MarkInfo`; sem XMP; `/Lang (es)` presente; título e autor corretos; 6 fontes embutidas em subconjunto (EB Garamond ×4, "Libro Sans" ×2); 13 imagens raster (capa 832×1248; figuras 1536 px de largura a 375 ppi) sem texto alternativo; 63 links internos só no Índice; 149 links externos só no Anexo E.
**Correções:**
1. **Marcação:** gerar com as opções de PDF marcado/PDF-UA da versão do WeasyPrint em uso (confira `weasyprint --help`: versões recentes oferecem `--pdf-variant` com valor `pdf/ua-1` e uma opção de marcação de estrutura; use os nomes exatos que a ajuda mostrar). Validar com veraPDF (perfil PDF/UA-1) e, se possível, PAC.
2. **Idioma por trecho:** todo trecho português com `lang="pt-BR"` (ver DES-03). Implementação sugerida no conversor Markdown→HTML: o itálico reservado ao português vira `<em lang="pt-BR">`; espanhol citado vai entre «…» sem itálico.
3. **Figuras:** texto real (Seção P) + `alt` para cada uma. Exemplo IMG08: `alt="Tres ejemplos de futuro de subjuntivo: Quando você chegar, me liga; Se eu puder, vou com você; Assim que ele terminar o trabalho, podemos sair. Abajo, un hábito real en indicativo: Se chove, eu fico em casa."`
4. **XMP e metadados:** título, autor, `dc:language` (es), descrição curta, direitos (texto definido em EST-02), palavras-chave.
5. **Contraste:** rótulos cinza das figuras e cabeçalhos ≥ 4,5:1.
6. **Navegação (NAV-01):** link de cada `[Fn]` para o Anexo E; link "Soluciones" em cada exercício e "← volver al ejercicio" em cada solução; "capítulo N" → início do capítulo. Testar cada destino.
7. **Imagens novas (Seção P):** `alt` em espanhol para cada uma, descrevendo o que a imagem ensina (não «imagen de…»); ícones com `aria-hidden="true"` quando o texto ao lado já diz o mesmo; fundos e ornamentos marcados como artefato.
8. **Glifos:** ✓, ✗, 🔊, setas e símbolos fonéticos devem existir na fonte usada ou ser SVG (VIS-03). Teste T.13.
**Aceitação:** veraPDF sem erros PDF/UA bloqueantes (ou lista justificada das pendências); `pdfinfo` mostra `Tagged: yes`; amostra de 20 links internos testada; 100% das imagens com `alt`.

---

## SEÇÃO S — Créditos, transparência e pendências comerciais

### S.1 · PUB-01 · P0 — condição de publicação
`creditos.md` diz: «Esta versión del texto no ha sido revisada por hablantes nativos de portugués de Brasil ni por un revisor de español.» `research.md` mantém a lista "Pendiente de revisión nativa". Esta auditoria encontrou erros que uma revisão nativa pegaria (FON-01, GRAM-01, LEX-02, TRAD-01). **A IA executora não pode resolver esta pendência.** Ela deve: (1) atualizar a lista "Pendiente de revisión nativa" com todo exemplo novo ou alterado nesta edição (S.3); (2) produzir um pacote de revisão (S.4); (3) deixar os créditos como estão até que a revisão aconteça.

### S.2 · Promessa comercial
Manter: não promete fluência, nível, nem exame (p.3, p.5). Ajustar a tagline (CAP-01, J.4). Na descrição de loja (fora do PDF), descrever: público (falso principiante hispanofalante), abordagem contrastiva, plano de 30 dias e **áudio complementar na corgly.app**, com a forma de acesso exata (J.4.1). Não anunciar o áudio antes de ele estar publicado; não descrever o áudio além do que foi gravado.

### S.3 · Atualizar `research.md` → "Pendiente de revisión nativa"
Acrescentar, por capítulo, cada frase PT nova ou alterada (Seções D, G, H, K, L, M, P) e cada glosa ES nova, no formato já usado no arquivo (`ejemplo | PB: qué revisar; ES: qué revisar`).

### S.4 · Pacote de revisão para humanos
Gerar `revision-nativa.csv` com colunas: `id, capitulo, pagina, portugues, glosa_es, que_revisar, decision (vacía), comentario (vacío)` contendo **todas** as frases portuguesas do livro (não só as novas), priorizando no topo as marcadas VE neste prompt. O autor entrega a planilha a um revisor PT-BR e a um revisor de espanhol.

---

## SEÇÃO T — Testes de qualidade (executar após todas as alterações)

### T.1 · Regressão de conteúdo (grep; cada um deve retornar 0)
```bash
grep -rn '\[papew\]\|\[sow\]\|\[mew\]' *.md
grep -rn 'la \*n\* se pronuncia\|la n se pronuncia' *.md
grep -rn 'no se dice \*O banco é perto\*' *.md
grep -rn 'casi siempre con el verbo \*ter\*' *.md
grep -rn 'translinguaje\|de a un rasgo\|Tres acuerdos\|al-CO-ol' *.md
grep -rn 'Fica reto' *.md
grep -rn 'Capítulos 1, 3, 7 y 8' *.md
grep -rn 'api.openalex.org' anexos.md
grep -rn 'Nota del libro\.$' *.md          # caixas vazias
```

### T.2 · Transcrições
Script que extrai todo `[...]` com caracteres IPA dos .md, lista palavra + transcrição numa tabela e confirma: (a) vogal aberta/fechada coerente com o texto do cap. 1; (b) convenção de FON-07 aplicada; (c) nenhuma transcrição coincide com outra palavra sem aviso.

### T.3 · Citações
```python
cited = set(re.findall(r'\[F(\d+)\]', corpo_caps_0_9 + anexos_A_D + creditos))
listed = set(re.findall(r'\*\*F(\d+)\.\*\*', anexo_E))
assert cited == listed, (cited - listed, listed - cited)
```
Cada `[Fn]` do PDF é link que leva à entrada certa (testar 100%).

### T.4 · Dependências pedagógicas
- Para cada exercício, listar as formas/palavras exigidas e a primeira seção onde são ensinadas; falhar se a seção vier depois do exercício (cobre EXE-01, EXE-02, EXE-03).
- Plano: cada seção de conteúdo dos caps. 1–8 aparece em exatamente um campo "Lectura" (PLAN-02); todos os exercícios citados nos dias existem com o número citado.
- Diagnóstico: nenhum item de B igual a A ou a um cartão dos Dias 8/11 ou da lista de cartões do cap. 4 (AVA-01).

### T.5 · Correspondência Markdown ↔ PDF
Repetir a verificação desta auditoria: extrair o texto do PDF (`pdftotext`), normalizar e confirmar que os primeiros 50 caracteres de cada parágrafo de cada .md existem no PDF; nenhum parágrafo perdido.

### T.6 · Links externos
Testar todas as URLs do Anexo E e do Anexo C (código HTTP, redirecionamento final, título da página bate com a entrada). Registrar data. Links quebrados: substituir por DOI/arquivo oficial ou remover com nota.

### T.7 · Inspeção visual (obrigatória, não por amostragem)
- Rasterizar todas as páginas a 60 dpi em folhas de contato de 8 páginas e inspecionar todas.
- Rasterizar cada página com figura a 110 dpi e conferir: texto ≥ 8 pt, nenhum tachado indevido, nenhuma sobreposição, legenda coerente com o corpo.
- Script de ocupação: para cada página, medir a altura onde termina o conteúdo; listar páginas internas que terminam antes de 40% (LAY-01).
- Capa a 120×180 px e 200×300 px.

### T.8 · Técnico
`pdfinfo` (`Tagged: yes`, título, autor), `pdffonts` (todas embutidas), veraPDF PDF/UA-1, tamanho do arquivo (meta ≤ 30 MB com o programa visual; registrar o peso antes e depois), `pdfimages -list` (capa ≥ 1600 px de largura se for a mesma imagem da loja).

### T.10 · Áudio complementar (corgly.app)
```python
refs = re.findall(r'\{\{audio:(\d+\.\d+)\}\}', todo_o_livro)   # ids citados no livro
pistas = ler_csv('guion-audio.csv')                           # ids e textos gravados
assert set(refs) <= set(pistas.ids), set(refs) - set(pistas.ids)
for r in refs: assert texto_do_exemplo(r) == pistas[r].texto_pt   # mesmo texto
assert '[[AUDIO-PENDIENTE' not in pdf_text
```
- Abrir na corgly.app uma amostra de ≥ 20 faixas (todas as dos caps. 1–2) e confirmar que o identificador, o texto e a ordem anunciada nas soluções batem com o que se ouve.
- Testar o link/QR dos créditos e do cap. 0 no PDF final, deslogado e logado conforme a forma de acesso definida.
- `grep -n 'una serie o de un podcast\|Pide a una persona nativa que las grabe\|Este PDF no trae audio' *.md` → 0.

### T.11 · Densidade visual
Script que percorre o PDF e marca, por página, se há imagem (`pdfimages -list`) ou desenho vetorial de figura (SVG embutido), e calcula por capítulo: nº de elementos visuais, páginas por elemento, e a maior sequência sem visual. **Critério:** maior sequência ≤ 3 páginas nos caps. 0–9 (excluindo "Soluciones"); toda abertura de capítulo com cena; relatório comparando com os números de VIS-00 (antes: 29 páginas sem imagem; 1 figura a cada 14,5 p).

### T.12 · Imagens
- `imagens-log.csv` completo para 100% das imagens geradas; `inventario-imagens.csv` para 100% das imagens do banco usadas.
- Folha de contato de **todas** as imagens do livro lado a lado, por registro (R1, R2, R3): inspeção de unidade de estilo e de personagens (O.2).
- OCR (ex.: `tesseract`) sobre cada imagem gerada **antes** da sobreposição de texto: nenhum caractere legível detectado.
- Verificação do sentido: para cada falso amigo ilustrado, a imagem corresponde à coluna "Significa" do Anexo A, nunca à coluna "No significa".
- Rótulos sobrepostos: texto idêntico ao Markdown (o `render_figures.py` deve comparar e falhar em divergência).

### T.13 · Glifos e fontes
Gerar uma página de teste com todos os símbolos usados (IPA do livro, ✓ ✗, setas, ícones) e rodar `pdffonts`: nenhuma fonte inesperada de substituição; inspeção visual a 200 dpi sem "tofu" (□).

### T.9 · Leitura cruzada final
Releia por inteiro, nesta ordem, buscando contradições criadas pelas mudanças: cap. 0 (mapa e diagnóstico) ↔ Anexo B ↔ cap. 1 (pistas) ↔ cap. 2 (*z*, *ll*) ↔ cap. 7 (*ficar*) ↔ Anexo D ↔ plano (Dias 1–7, 20, 21, 29, 30) ↔ créditos.

---

## SEÇÃO U — Critérios de publicação

A edição só pode ser declarada pronta quando:
1. Todos os P0 e P1 estão corrigidos e verificados pelos testes da Seção T.
2. A revisão nativa PT-BR e a revisão de espanhol foram feitas por pessoas, com o `revision-nativa.csv` preenchido, e as decisões foram aplicadas. Até lá, o relatório final diz "pendiente" — nunca "aprobado".
3. Nenhuma figura contém erro linguístico ou texto < 8 pt; todas têm `alt`.
4. O Anexo E tem só fontes citadas, com títulos corretos e links que funcionam.
5. O PDF é marcado (tagged), com metadados completos, e passou na inspeção visual de todas as páginas.
6. O áudio complementar está publicado na corgly.app, acessível da forma descrita nos créditos, e passou no teste T.10; o roteiro gravado passou pela revisão nativa.
7. As pendências que dependem do autor (texto sobre a corgly.app e licença do material visual, declaração de IA nas imagens, fonte "Libro Sans", copyright, créditos de locução) estão resolvidas ou explicitamente aceitas por ele.
8. Programa visual: guia de estilo, elenco e ícones aprovados; aberturas dos caps. 0–9 publicadas; IMG01–IMG12 corrigidas; imagens de vocabulário/falsos amigos (V3-04, V3-03, V3-05), pares mínimos ilustrados (V1-04, V2-03, V2-07), diálogos em tiras (V3-06, V8-05) e diagramas fonéticos (V1-02, V2-02) incluídos; T.11 e T.12 aprovados.
9. Itens restantes do plano visual (P.3) incluídos ou justificados um a um (orçamento de páginas); nenhuma entrada do manifesto em `pending`; entradas `blocked` justificadas; folhas de personagem aprovadas pelo autor antes das cenas (W.2); revisão cruzada do Grok registrada (W.7).
10. P2 resolvidos ou justificados um a um no relatório; P3 opcionais.

---

## SEÇÃO V — Entregáveis

1. Markdown corrigidos (`00-…` a `09-…`, `anexos.md`, `creditos.md`) e `research.md`, `outline.md`, `images-plan.md` atualizados.
2. Figuras novas IMG01–IMG12 (fonte SVG/HTML + exportação usada no PDF) e capa revisada.
3. Template/CSS com as regras de quebra, componentes e `lang`.
4. PDF da nova edição.
5. `revision-nativa.csv` (S.4) e `notas-revision.csv` (EST-01).
6. `guion-audio.csv` (J.4.2): roteiro de gravação para a corgly.app, revisado, com identificadores iguais aos marcadores `{{audio:…}}` do livro, e a lista de perguntas de J.4.1 respondidas pelo autor (ou marcadas como pendentes).
7. Sistema visual: `layout/estilo-visual.md`, `layout/elenco.md` (com as folhas de personagem aprovadas), ícones SVG, CSS dos componentes (O.4).
8. `layout/inventario-imagens.csv` (P.1), `layout/imagens-log.csv` (P.2) e todas as imagens novas (originais + finais), com `images-plan.md` reescrito como contrato (P.6).
9. Anexo F «Para imprimir» (J.5).
10. `layout/imagegen-manifest.yaml` com o status final de cada entrada e `layout/build_manifest.py` (gerador do manifesto; acompanha este prompt).
11. **Relatório final** (`relatorio-correcoes.md`) com uma linha por ID deste prompt: estado (corrigido / adiado com justificativa / dependente do autor), arquivos alterados, como foi verificado, e o resultado de cada teste da Seção T. Mencione explicitamente o que **não** foi possível verificar.

---

## SEÇÃO W — Geração das imagens com o imagegen do Codex CLI

### W.1 · Pré-requisitos
1. P.1 concluído: `layout/inventario-imagens.csv` existe e indica, para cada objeto R2, se há imagem utilizável no banco `../corgly-desktop/public/`.
2. O imagegen está disponível na sessão do Codex CLI. Se não estiver, **pare e informe**; não troque silenciosamente por outra ferramenta.
3. Pastas: `assets/img/generated/` (R1), `assets/img/objetos/` (R2), `assets/img/originals/` (originais intocados), `layout/imagegen-manifest.yaml` (Apêndice 1, salvo como arquivo), `layout/imagens-log.csv`.
4. Copie a imagem atual da capa para `assets/img/img00-portada-original.png` (referência de estilo R1) antes de substituí-la.

### W.2 · Ordem de geração
1. Folhas de personagem `CAST-*` → **mostre ao autor e espere aprovação** antes de qualquer cena com pessoas. Registre a versão aprovada; ela passa a ser referência de todas as cenas.
2. Objetos R2: para cada `OBJ-*` com `bank_first: true`, procure no inventário pelas `bank_keywords`. Se existir imagem com o **mesmo significado** e estilo compatível, copie-a para o `file` da entrada, marque `status: from_bank` e **não gere**. Só gere se não houver. As 7 entradas com `prompt: null` são do banco: nunca gerar.
3. Aberturas (`V*-01`, `V7-02`), depois cenas e retratos, depois quadros de tira (gere os quadros da mesma tira em sequência, usando o primeiro quadro aprovado como referência dos seguintes).
4. Capa `IMG00` por último.
5. QA de cada imagem (P.7 + W.6) logo após gerar; revisão cruzada com o Grok (W.7) por lote.

### W.3 · Texto canônico dos prompts (já embutido em cada entrada do manifesto)
- **Estilo R1:** `Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d), terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas where text labels will be added later. Same painterly style as the book cover reference.`
- **Estilo R2:** `Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered, three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms, matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua, pão).`
- **Sem texto:** `Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.`
- **Evitar:** `Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.`
- **Elenco:**
  - Lucía: `Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm expression`
  - Thiago: `Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue polo shirt, grey trousers, relaxed friendly smile`
  - Dona Cida: `Dona Cida, a Brazilian woman about 65 years old, light-brown skin, short grey hair, glasses on a chain, sage-green apron over a white blouse, kind and practical`
  - Seu Jorge: `Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap, striped short-sleeved button shirt, calm and polite`
Se precisar mudar o estilo, mude aqui e regenere o manifesto inteiro com o mesmo texto (o arquivo `build_manifest.py` que acompanha este prompt faz isso); nunca edite à mão uma entrada isolada sem registrar.

### W.4 · Prompt de execução para colar no Codex CLI
```text
Você vai gerar as imagens do ebook "Portugués de Brasil para hispanohablantes" usando a sua ferramenta imagegen.

Arquivos: layout/imagegen-manifest.yaml (lista de imagens, prompts prontos, tamanhos, fundo, arquivo de saída),
layout/inventario-imagens.csv (banco Corgly), layout/imagens-log.csv (registro), layout/elenco.md, layout/estilo-visual.md.

Regras:
1. Processe as entradas do manifesto na ordem da Seção W.2 do prompt mestre. Pule as que tiverem status diferente de "pending".
2. Para entradas com bank_first: true, procure primeiro no inventário pelas bank_keywords. Se houver imagem do banco com o
   mesmo significado (ex.: cachorro adulto, não filhote), copie para o caminho "file", marque status: from_bank e não gere.
   Entradas com prompt: null nunca são geradas.
3. Para gerar: chame o imagegen com o texto do campo "prompt" exatamente como está, no tamanho do campo "size".
   Se "background" for "transparent", peça fundo transparente. Se a ferramenta aceitar imagens de referência, envie as
   de style_refs do registro (R1 ou R2) e, para cenas com "characters", as folhas de personagem aprovadas
   (assets/img/generated/cast-<nome>-sheet.png).
4. Salve o arquivo bruto em assets/img/originals/<id>-v<n>.png e a versão aprovada no caminho "file".
5. Depois de cada imagem, faça o controle de qualidade: (a) olhe a imagem; (b) rode OCR e rejeite se houver qualquer letra
   ou número legível; (c) confira mãos, rostos, objetos duplicados e coerência com as folhas de personagem; (d) confira que
   a imagem mostra o sentido português indicado em alt_es; (e) para R2, confira que o fundo é de fato transparente.
   Se falhar, ajuste o prompt só acrescentando uma frase de correção no fim (ex.: "The sign must be completely blank."),
   gere de novo e registre. No máximo 3 tentativas; depois marque status: blocked com o motivo.
6. Registre cada tentativa em layout/imagens-log.csv: id, ferramenta, modelo, data, prompt final, referências, arquivo
   original, arquivo final, resultado do QA, aprovado (sí/no), motivo.
7. Atualize status no manifesto: generated, from_bank, approved ou blocked.
8. Não coloque texto em nenhuma imagem. O texto de overlay_html será composto depois pelo render_figures.py.
9. Pare depois das folhas de personagem e me mostre as quatro para aprovação antes de continuar.
10. Ao final, gere folhas de contato por registro (R1, R2) e um resumo: quantas imagens geradas, quantas do banco,
    quantas bloqueadas e por quê.
```

### W.5 · Pós-processamento
- **R2:** garantir canal alfa real; se a ferramenta devolver fundo opaco, remover fundo com uma ferramenta de recorte (ex.: `rembg`) e revisar bordas; recortar ao objeto e reenquadrar em quadrado com 8% de margem; exportar PNG otimizado.
- **R1:** exportar JPEG q85 (perfil sRGB); não aplicar filtros que mudem a paleta.
- **Capa:** gerar em 1024×1536 e ampliar 2× com um upscaler (ex.: Real-ESRGAN) para ≥ 2048×3072; conferir a 100% que não surgiram artefatos; compor título e textos em HTML/SVG por cima.
- **Composição:** o `render_figures.py` aplica `overlay_html` (rótulos, balões, setas) com as fontes do livro e os tokens de cor (O.1), e grava a figura final; nunca "queime" texto com o modelo de imagem.
- **Alt:** usar `alt_es` do manifesto (ajustar se o QA mudar a imagem).

### W.6 · Critérios de rejeição imediata
Qualquer letra ou pseudo-letra; logotipo; mãos com dedos a mais/a menos; rosto deformado; personagem diferente da folha (cabelo, idade, pele, roupa-base); objeto que mostra o sentido espanhol do falso amigo (ex.: filhote para *cachorro*, escritório para *oficina*); estereótipos; marca d'água; fundo não transparente em R2.

### W.7 · Prompt de revisão cruzada para o Grok (QA, sem gerar)
```text
Você é revisor de arte de um livro didático de português do Brasil para hispanofalantes.
Para cada imagem do lote (com id, arquivo e alt_es do manifesto), responda numa tabela:
id | mostra o sentido português indicado? | há texto/letras? | defeitos anatômicos ou de objeto? |
personagem igual à folha (se houver)? | estilo igual ao registro (R1 pictórico / R2 3D suave)? |
problema cultural ou estereótipo? | veredito (aprovar / regenerar / ajustar) | motivo em 1 linha.
Não invente o que não vê; se não tiver certeza, diga "dúvida" e explique.
```
Discordâncias entre o QA do Codex e o do Grok vão para o relatório; na dúvida, regenere.

---

## Ordem de execução recomendada

1. Ler todos os arquivos; reproduzir as evidências dos P0 (abrir p.9, p.40/50 e créditos) antes de mudar qualquer coisa.
2. P0: IMG-01, FON-01; preparar S.3/S.4 (PUB-01).
3. P1 de conteúdo: GRAM-01, FON-02, FON-03, FON-04, LEX-01, LEX-02, LEX-03, TRAD-01, PRAG-01.
4. Traduções e espanhol (Seções E, F — aplicar a tabela F.2 inteira).
5. Estrutura: EST-01 (marca "Nota del libro"), DES-01 (formas erradas).
6. Exercícios e lacunas: EXE-01, EXE-02, EXE-03 (tabela de pretérito), EXE-04; J.3.
6b. Áudio: obter as respostas de J.4.1; escrever `guion-audio.csv` (J.4.2) com os textos já corrigidos e enviá-lo à revisão nativa antes da gravação; inserir os marcadores 🔊 e reescrever os exercícios de percepção (J.4.3).
7. Avaliação: AVA-01.
8. Plano: PLAN-01 a PLAN-04.
9. Bibliografia: REF-01, REF-02, REF-03 (com verificação externa real).
10. Programa visual (executar a Seção W para tudo o que é gerado), nesta ordem: (a) inventário do banco Corgly (P.1); (b) guia de estilo, ícones e componentes (O.1, O.3, O.4); (c) folhas de personagem (O.2) — gerar, revisar, aprovar antes de qualquer cena; (d) diagramas SVG (R3), incluindo as correções IMG01–IMG12 (P.5); (e) objetos R2 do banco e os que faltarem; (f) cenas R1 e tiras; (g) QA de cada imagem (P.7) com revisão cruzada Codex↔Grok; (h) capa (CAP-01) por último, com o elenco aprovado.
11. Diagramação, componentes e acessibilidade (Seções O, Q, R).
12. Créditos (EST-02) e documentos internos (EST-03).
13. Gerar o PDF; executar toda a Seção T; corrigir o que falhar; repetir T.7 e T.9.
14. Escrever o relatório final (V.11).

Regras durante a execução: nada de mudanças silenciosas que alterem o sentido pedagógico; nada removido sem justificativa no relatório; nada declarado "concluído" sem ter sido verificado na versão gerada.

---

## APÊNDICE 1 — Manifesto do imagegen (`layout/imagegen-manifest.yaml`)

Salve o bloco abaixo como `layout/imagegen-manifest.yaml` (o arquivo idêntico e o gerador `build_manifest.py` acompanham este prompt). Cada entrada tem: `id` (liga ao plano P.3; objetos usam `OBJ-*` e são combinados nos componentes C de P.3), `file` (saída), `register`, `size`, `background`, `bank_first`/`bank_keywords` (procurar no banco Corgly antes de gerar), `characters`, `alt_es` (texto alternativo em espanhol), `overlay_html` (texto que o `render_figures.py` sobrepõe — **nunca** vai para o modelo de imagem), `prompt` (texto completo para o imagegen) e `status`.

```yaml
# imagegen-manifest.yaml — gerado a partir do prompt mestre v3. Status inicial: pending.
# R1 = cenas (sem fundo transparente); R2 = objetos (fundo transparente; procurar primeiro no banco Corgly).
version: 3
style_refs:
  R1: [assets/img/img00-portada-original.png, assets/img/generated/cast-lucia-sheet.png, assets/img/generated/cast-thiago-sheet.png]
  R2: [../corgly-desktop/public/presunto.png, ../corgly-desktop/public/borracha.png, ../corgly-desktop/public/cadeira.png]
images:
  - id: CAST-lucia
    file: assets/img/generated/cast-lucia-sheet.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia]
    alt_es: "Hoja de personaje: Lucía."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Character reference
      sheet of Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in a low bun, small
      gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm expression. Three
      full-body views side by side on a plain warm cream background: front view, three-quarter view, side view,
      neutral standing pose, same outfit in all three. Below them, three small head close-ups: neutral, smiling,
      puzzled. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos,
      brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid:
      extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: CAST-thiago
    file: assets/img/generated/cast-thiago-sheet.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [thiago]
    alt_es: "Hoja de personaje: Thiago."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Character reference
      sheet of Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue polo
      shirt, grey trousers, relaxed friendly smile. Three full-body views side by side on a plain warm cream
      background: front view, three-quarter view, side view, neutral standing pose, same outfit in all three. Below
      them, three small head close-ups: neutral, smiling, puzzled. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: CAST-dona-cida
    file: assets/img/generated/cast-dona-cida-sheet.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [cida]
    alt_es: "Hoja de personaje: Dona Cida."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Character reference
      sheet of Dona Cida, a Brazilian woman about 65 years old, light-brown skin, short grey hair, glasses on a
      chain, sage-green apron over a white blouse, kind and practical. Three full-body views side by side on a plain
      warm cream background: front view, three-quarter view, side view, neutral standing pose, same outfit in all
      three. Below them, three small head close-ups: neutral, smiling, puzzled. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: CAST-seu-jorge
    file: assets/img/generated/cast-seu-jorge-sheet.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [jorge]
    alt_es: "Hoja de personaje: Seu Jorge."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Character reference
      sheet of Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap, striped
      short-sleeved button shirt, calm and polite. Three full-body views side by side on a plain warm cream
      background: front view, three-quarter view, side view, neutral standing pose, same outfit in all three. Below
      them, three small head close-ups: neutral, smiling, puzzled. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: IMG00
    file: assets/img/generated/img00-portada.png
    register: R1
    size: 1024x1536
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Lucía y Thiago conversan en un café de Brasil; ella señala una palabra en su cuaderno."
    overlay_html: "Título, subtítulo, par «información → informação», «PADARIA» en el toldo, «avó / avô» en el cuaderno (todo en HTML/SVG)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Book cover illustration, vertical. Inside a small Brazilian
      café at the end of the afternoon, seen from inside, Lucía and Thiago sit at a small round marble table by a
      large open window. Lucía, smiling, points with a pencil to a word she has just written in an open notebook
      (the notebook page is blank, the word will be added later); Thiago leans in, amused, as if he has just said
      it. Two small coffee cups on saucers, clean, no marks. Through the window, a quiet residential street with low
      pastel buildings, small balconies, a tree, and a bakery awning with a blank sign. Leave the top 38% of the
      image as calm, dark petrol-blue wall and window frame so the title can be placed there. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V0-01
    file: assets/img/generated/v0-01-apertura.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía pasea por una calle comercial de Brasil y reconoce los letreros de las tiendas."
    overlay_html: "informação (información) · farmácia (farmacia) · padaria (panadería) · hoje (?)"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía walks along a small commercial street in a Brazilian neighbourhood in the morning and looks
      with pleased recognition at the shop fronts: a pharmacy with a green cross, a bakery with bread in the window,
      a small newsstand. Each shop has a blank sign board above it. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V1-01
    file: assets/img/generated/v1-01-apertura-avo-avo.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía saluda a una abuela y a un abuelo en un almuerzo familiar."
    overlay_html: "avó (abuela) sobre la abuela · avô (abuelo) sobre el abuelo"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. A warm family lunch at a simple Brazilian apartment table. Lucía greets an elderly grandmother on
      the left (about 80, white hair in a short perm, floral blouse) and an elderly grandfather on the right (about
      82, white moustache, beige cardigan). Plates of rice and beans on the table. Clear empty space above each
      grandparent's head. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen
      text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be
      blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V2-01
    file: assets/img/generated/v2-01-apertura-padaria.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [cida, lucia]
    alt_es: "Dona Cida le da una bolsa de pan a Lucía en una panadería."
    overlay_html: "Bocadillo de Dona Cida: Bom dia! · rótulo: pão (pan)"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Dona Cida, a Brazilian woman about 65 years old, light-brown skin, short grey hair,
      glasses on a chain, sage-green apron over a white blouse, kind and practical; Lucía, a Latin American woman
      about 32 years old, light-tan skin, dark brown hair in a low bun, small gold hoop earrings, cream short-
      sleeved button shirt, olive-green trousers, curious warm expression. Morning in a small neighbourhood bakery
      (padaria). Dona Cida, behind a glass display counter full of round French bread rolls (pão francês), hands a
      paper bag of bread to Lucía, who smiles. Warm light, wooden shelves, blank price tags. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-01
    file: assets/img/generated/v3-01-apertura-lanchonete.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Lucía pide un sándwich en una lanchonete; Thiago sonríe a su lado."
    overlay_html: "Bocadillo de Lucía: Tem sanduíche de presunto?"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Lunchtime at a simple Brazilian snack bar (lanchonete) with
      a counter and stools. Lucía orders at the counter; Thiago, next to her, smiles amused. On the counter: a ham
      and cheese sandwich on a plate and a plain glass of water. Blank menu board on the wall. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V4-01
    file: assets/img/generated/v4-01-apertura-janela.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía mira la calle desde una ventana abierta; a su lado hay una silla."
    overlay_html: "janela (ventana) · cadeira (silla) · rua (calle)"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Inside a simple apartment: Lucía leans on an open wooden window and looks down at a quiet tree-
      lined residential street; next to her stands a wooden chair. The window, the chair and the street are clearly
      visible and separated. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text,
      screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must
      be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V5-01
    file: assets/img/generated/v5-01-apertura-aeroporto.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía llega al aeropuerto con su maleta y habla por teléfono."
    overlay_html: "Bocadillo (voz de Thiago al teléfono): Quando você chegar, me liga."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Arrivals hall of a medium-size Brazilian airport. Lucía, pulling a suitcase, talks on her mobile
      phone and smiles, as if promising to call. Blank information boards in the background. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V6-01
    file: assets/img/generated/v6-01-apertura-cafe.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [thiago, cida]
    alt_es: "Thiago pide un café en la barra; Dona Cida se lo sirve."
    overlay_html: "Bocadillo de Thiago: Me dá um café?"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair,
      light-blue polo shirt, grey trousers, relaxed friendly smile; Dona Cida, a Brazilian woman about 65 years old,
      light-brown skin, short grey hair, glasses on a chain, sage-green apron over a white blouse, kind and
      practical. Bakery counter in the morning. Thiago, leaning on the counter, asks for a coffee with a friendly
      gesture; Dona Cida pours a small black coffee (cafezinho) into a small cup on a saucer. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V7-01
    file: assets/img/generated/v7-01-apertura-trampas.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía duda en la puerta de la panadería antes de hablar."
    overlay_html: "✗ Vou a comprar pão (terracota) · ✓ Vou comprar pão (teal)"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía stands at the open door of a neighbourhood bakery, one hand on her chin, hesitating as if
      checking a sentence in her head before speaking. Morning street behind her. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V7-02
    file: assets/img/generated/v7-02-apertura-verbos.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Lucía consulta un mapa y Thiago le señala dónde queda el banco."
    overlay_html: "O banco fica perto. · O banco é perto. · Estou perdida!"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Street corner in a Brazilian neighbourhood. Lucía holds a
      simple folded paper map (blank, no text), thinking; Thiago points to a bank building further down the street.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-01
    file: assets/img/generated/v8-01-apertura-ponto.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia, jorge]
    alt_es: "Lucía le pregunta algo con respeto a Seu Jorge en una parada de autobús."
    overlay_html: "Bocadillo de Lucía: O senhor sabe onde fica a estação?"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap,
      striped short-sleeved button shirt, calm and polite. A city bus stop with a simple shelter. Seu Jorge sits on
      the bench; Lucía, standing, asks him something politely, slightly bowing her head. A city bus approaches in
      the distance with a blank destination sign. Absolutely no text anywhere: no letters, words, numbers, signage
      text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook,
      calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated
      objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba,
      football, favela, beach clichés), flags.
    status: pending
  - id: V9-01
    file: assets/img/generated/v9-01-apertura-plan.png
    register: R1
    size: 1536x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía estudia en su escritorio con cuaderno, tarjetas y auriculares."
    overlay_html: "(sin texto; la cuadrícula del calendario puede llevar marcas ✓ en SVG)"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía studies at a small home desk in the evening: an open notebook, a small stack of paper
      flashcards, headphones, a cup of coffee, a desk lamp; on the wall a calendar with an empty grid of squares.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V0-03
    file: assets/img/generated/v0-03-noche-ciudad.png
    register: R1
    size: 1536x1024
    background: opaque
    alt_es: "Una calle de ciudad de noche: la luna entre los edificios y gente comiendo en un restaurante."
    overlay_html: "Solo en Soluciones: prédios · lua · ruas · comida"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. A quiet Brazilian
      city street at night: the moon appears between apartment buildings, warm street lights, a small restaurant
      with a few people eating at outdoor tables, nobody looking at the viewer. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V0-04a
    file: assets/img/generated/v0-04-lucia-nao-entendi.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía no entendió."
    overlay_html: "Frase correspondiente en el bocadillo (HTML)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Head-and-shoulders portrait of Lucía on a plain warm cream background, puzzled, eyebrows raised,
      one hand slightly open. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text,
      screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must
      be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V0-04b
    file: assets/img/generated/v0-04-lucia-repetir.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía pide que le repitan."
    overlay_html: "Frase correspondiente en el bocadillo (HTML)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Head-and-shoulders portrait of Lucía on a plain warm cream background, politely asking to repeat,
      one hand cupped behind her ear. Absolutely no text anywhere: no letters, words, numbers, signage text, menu
      text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label
      must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick
      marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach
      clichés), flags.
    status: pending
  - id: V0-04c
    file: assets/img/generated/v0-04-lucia-devagar.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía pide que hablen más despacio."
    overlay_html: "Frase correspondiente en el bocadillo (HTML)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Head-and-shoulders portrait of Lucía on a plain warm cream background, asking to speak more
      slowly, both palms down making a calm-down gesture. Absolutely no text anywhere: no letters, words, numbers,
      signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V0-04d
    file: assets/img/generated/v0-04-lucia-banheiro.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía busca el baño."
    overlay_html: "Frase correspondiente en el bocadillo (HTML)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Head-and-shoulders portrait of Lucía on a plain warm cream background, looking around for
      something, slightly urgent but polite. Absolutely no text anywhere: no letters, words, numbers, signage text,
      menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or
      label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects,
      lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela,
      beach clichés), flags.
    status: pending
  - id: V0-04e
    file: assets/img/generated/v0-04-lucia-ajuda.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía pide ayuda."
    overlay_html: "Frase correspondiente en el bocadillo (HTML)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Head-and-shoulders portrait of Lucía on a plain warm cream background, asking for help, open
      hands, hopeful. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V0-04f
    file: assets/img/generated/v0-04-lucia-obrigada.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía da las gracias."
    overlay_html: "Frase correspondiente en el bocadillo (HTML)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Head-and-shoulders portrait of Lucía on a plain warm cream background, thanking someone, hand on
      chest, warm smile. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen
      text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be
      blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V1-04a
    file: assets/img/generated/v1-04-avo.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Una abuela: avó."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Head-and-shoulders
      portrait of an elderly Brazilian grandmother (about 80, white hair in a short perm, floral blouse), same
      person as in the chapter 1 opener, plain cream background. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V1-04b
    file: assets/img/generated/v1-04-avo-circunflejo.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Un abuelo: avô."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Head-and-shoulders
      portrait of an elderly Brazilian grandfather (about 82, white moustache, beige cardigan), same person as in
      the chapter 1 opener, plain cream background. Absolutely no text anywhere: no letters, words, numbers, signage
      text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook,
      calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated
      objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba,
      football, favela, beach clichés), flags.
    status: pending
  - id: V1-04c
    file: assets/img/generated/v1-04-olho-verbo.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía mira por la ventana: olho (yo miro)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía looks attentively out of an open window at the street view, clearly in the act of looking;
      simple background. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen
      text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be
      blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V2-06
    file: assets/img/generated/v2-06-garganta.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía se toca la garganta para sentir la vibración de la z."
    overlay_html: "Ondas de vibración en SVG; casa [ˈkaza]"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía, eyes closed and concentrating, lightly touches the front of her throat with her fingertips
      while pronouncing a word, plain cream background. Leave empty space beside her mouth for small vibration marks
      added later. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V2-09-tia
    file: assets/img/generated/v2-09-tia.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Una tía: tia."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Head-and-shoulders
      portrait of a Brazilian woman about 45, friendly aunt, short curly hair, colourful blouse, plain warm cream
      background. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V2-09-filho
    file: assets/img/generated/v2-09-filho.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Un niño: filho (hijo)."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Head-and-shoulders
      portrait of a Brazilian boy about 8 years old, smiling, school T-shirt without logos, plain warm cream
      background. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V2-09-mulher
    file: assets/img/generated/v2-09-mulher.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Una mujer de rojo: mulher."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Head-and-shoulders
      portrait of a Brazilian adult woman about 40, red dress, confident smile, plain warm cream background.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-04-gravida
    file: assets/img/generated/v3-04-gravida.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Una mujer embarazada: grávida."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. A smiling pregnant
      woman about 30, one hand on her belly, simple dress, plain or very simple background. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-04-ruivo
    file: assets/img/generated/v3-04-ruivo.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Un hombre pelirrojo: ruivo."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. A man about 30 with
      clearly red hair and a short red beard, green T-shirt, plain or very simple background. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-04-pegar-escola
    file: assets/img/generated/v3-04-pegar-escola.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Un padre recoge a su hija en la escuela: pegar."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. A father picking up
      his young daughter at a school gate, holding her hand, she carries a backpack, plain or very simple
      background. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-04-acordar
    file: assets/img/generated/v3-04-acordar.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Una persona se despierta: acordar."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. A person waking up in
      bed, stretching, an alarm clock ringing on the bedside table, morning light, plain or very simple background.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-04-brincar
    file: assets/img/generated/v3-04-brincar.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Dos niños juegan: brincar."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Two children playing
      with a ball in a small backyard with a tree, plain or very simple background. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-06-lanchonete-1
    file: assets/img/generated/v3-06-lanchonete-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía pregunta en la barra."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Comic panel 1 of 3, same setting and same characters in every panel. Lucía at the counter of a
      lanchonete asks something; a young attendant (about 25, cap, apron) listens. Leave empty space at the top of
      the panel for speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu
      text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label
      must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick
      marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach
      clichés), flags.
    status: pending
  - id: V3-06-lanchonete-2
    file: assets/img/generated/v3-06-lanchonete-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "El dependiente ofrece queso."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Comic panel 2 of 3, same setting and same characters in every panel. The attendant gestures
      towards a block of cheese, offering it; Lucía nods. Leave empty space at the top of the panel for speech
      bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos,
      brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid:
      extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-06-lanchonete-3
    file: assets/img/generated/v3-06-lanchonete-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Le sirven el sándwich y el agua."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Comic panel 3 of 3, same setting and same characters in every panel. The attendant places a ham
      and cheese sandwich and a glass of water in front of Lucía. Leave empty space at the top of the panel for
      speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-06-papelaria-1
    file: assets/img/generated/v3-06-papelaria-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía pregunta en la papelería."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Comic panel 1 of 3, same setting and same characters in every panel. Lucía at the counter of a
      small stationery shop asks the clerk (woman about 50, cardigan) for something. Leave empty space at the top of
      the panel for speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu
      text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label
      must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick
      marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach
      clichés), flags.
    status: pending
  - id: V3-06-papelaria-2
    file: assets/img/generated/v3-06-papelaria-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "La dependienta asiente."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Comic panel 2 of 3, same setting and same characters in every panel. The clerk nods and reaches
      into a drawer. Leave empty space at the top of the panel for speech bubbles. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-06-papelaria-3
    file: assets/img/generated/v3-06-papelaria-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Le entrega una goma de borrar."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Comic panel 3 of 3, same setting and same characters in every panel. The clerk hands Lucía a small
      pink eraser. Leave empty space at the top of the panel for speech bubbles. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-06-oficina-1
    file: assets/img/generated/v3-06-oficina-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, jorge]
    alt_es: "Lucía llega al taller."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap,
      striped short-sleeved button shirt, calm and polite. Comic panel 1 of 3, same setting and same characters in
      every panel. At a small car repair workshop, Seu Jorge (with a work apron over his usual striped shirt) stands
      next to a small car with the hood open; Lucía arrives. Leave empty space at the top of the panel for speech
      bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos,
      brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid:
      extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V3-06-oficina-2
    file: assets/img/generated/v3-06-oficina-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, jorge]
    alt_es: "Lucía pregunta si va a tardar."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap,
      striped short-sleeved button shirt, calm and polite. Comic panel 2 of 3, same setting and same characters in
      every panel. Lucía asks a question with a worried face; Seu Jorge listens, wrench in hand. Leave empty space
      at the top of the panel for speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage
      text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook,
      calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated
      objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba,
      football, favela, beach clichés), flags.
    status: pending
  - id: V3-06-oficina-3
    file: assets/img/generated/v3-06-oficina-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, jorge]
    alt_es: "Seu Jorge levanta un dedo: un día."
    overlay_html: "Bocadillos con el diálogo del capítulo 3."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap,
      striped short-sleeved button shirt, calm and polite. Comic panel 3 of 3, same setting and same characters in
      every panel. Seu Jorge raises one finger and smiles reassuringly. Leave empty space at the top of the panel
      for speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen
      text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be
      blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V4-04a
    file: assets/img/generated/v4-04-cade.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [thiago]
    alt_es: "Thiago busca algo en su mochila: Cadê meu celular?"
    overlay_html: "Cadê meu celular?"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair,
      light-blue polo shirt, grey trousers, relaxed friendly smile. Thiago searches anxiously inside his backpack on
      a table, looking for something he expected to find. Absolutely no text anywhere: no letters, words, numbers,
      signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V4-04b
    file: assets/img/generated/v4-04-onde-fica.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía busca un lugar en el mapa: Onde fica o banco?"
    overlay_html: "Onde fica o banco?"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía on a street looks at a map on her mobile phone (blank screen) to find a place. Absolutely no
      text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or
      watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused
      fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V4-06a
    file: assets/img/generated/v4-06-a-gente.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Un grupo de amigos se señala a sí mismo: a gente (nosotros)."
    overlay_html: "a gente = nosotros"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Lucía, Thiago and two friends at a café table, all pointing
      to themselves with a laugh, a small group that means 'us'. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V4-06b
    file: assets/img/generated/v4-06-as-pessoas.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Mucha gente en una plaza: as pessoas (la gente)."
    overlay_html: "as pessoas = la gente"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. A diverse crowd of
      people walking through a city square, seen from a slight distance, nobody in particular. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V5-03a
    file: assets/img/generated/v5-03-habito.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Hábito: cuando llueve, Lucía se queda en casa."
    overlay_html: "Se chove, eu fico em casa."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Rainy day: Lucía at home on the sofa with a cup of tea and a blanket, rain on the window; a wall
      calendar with several days marked with small blank rain-drop stickers (no numbers). Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V5-03b
    file: assets/img/generated/v5-03-amanha.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Plan: si mañana llueve, Lucía se quedará en casa."
    overlay_html: "Se chover amanhã, eu fico em casa."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía watches a weather forecast on TV; the screen shows only a simple grey rain-cloud symbol (no
      text, no numbers); she looks thoughtful, planning tomorrow. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V5-06-1
    file: assets/img/generated/v5-06-malas-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Lucía pide ayuda con las maletas."
    overlay_html: "Diálogo A/B del capítulo 5 con Lucía y Thiago."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 1 of 4, same setting and characters in every
      panel. Lucía at an apartment door with two suitcases asks Thiago for help. Leave empty space at the top for
      speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V5-06-2
    file: assets/img/generated/v5-06-malas-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Thiago lleva las maletas."
    overlay_html: "Diálogo A/B del capítulo 5 con Lucía y Thiago."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 2 of 4, same setting and characters in every
      panel. Thiago carries both suitcases up the stairs, smiling. Leave empty space at the top for speech bubbles.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V5-06-3
    file: assets/img/generated/v5-06-malas-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Terminan y proponen ir a almorzar."
    overlay_html: "Diálogo A/B del capítulo 5 con Lucía y Thiago."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 3 of 4, same setting and characters in every
      panel. Both finish, Thiago points towards the street, suggesting lunch. Leave empty space at the top for
      speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V5-06-4
    file: assets/img/generated/v5-06-malas-4.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Caminan hacia el centro."
    overlay_html: "Diálogo A/B del capítulo 5 con Lucía y Thiago."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 4 of 4, same setting and characters in every
      panel. Lucía and Thiago walk towards the busy city centre. Leave empty space at the top for speech bubbles.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V6-03-1
    file: assets/img/generated/v6-03-pao-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [thiago, lucia]
    alt_es: "Thiago pregunta si compró el pan."
    overlay_html: "Você comprou o pão?"
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair,
      light-blue polo shirt, grey trousers, relaxed friendly smile; Lucía, a Latin American woman about 32 years
      old, light-tan skin, dark brown hair in a low bun, small gold hoop earrings, cream short-sleeved button shirt,
      olive-green trousers, curious warm expression. Comic panel 1 of 2: in a home kitchen, Thiago asks Lucía a
      question while setting the table. Absolutely no text anywhere: no letters, words, numbers, signage text, menu
      text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label
      must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick
      marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach
      clichés), flags.
    status: pending
  - id: V6-03-2
    file: assets/img/generated/v6-03-pao-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [thiago, lucia]
    alt_es: "Lucía muestra la bolsa de pan."
    overlay_html: "Comprei."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair,
      light-blue polo shirt, grey trousers, relaxed friendly smile; Lucía, a Latin American woman about 32 years
      old, light-tan skin, dark brown hair in a low bun, small gold hoop earrings, cream short-sleeved button shirt,
      olive-green trousers, curious warm expression. Comic panel 2 of 2, same kitchen: Lucía smiles and holds up a
      paper bag full of bread rolls. Absolutely no text anywhere: no letters, words, numbers, signage text, menu
      text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label
      must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick
      marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach
      clichés), flags.
    status: pending
  - id: V6-05
    file: assets/img/generated/v6-05-presente.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [thiago, lucia]
    alt_es: "Thiago le da un regalo a Lucía."
    overlay_html: "Comprei um presente pra você."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair,
      light-blue polo shirt, grey trousers, relaxed friendly smile; Lucía, a Latin American woman about 32 years
      old, light-tan skin, dark brown hair in a low bun, small gold hoop earrings, cream short-sleeved button shirt,
      olive-green trousers, curious warm expression. Thiago hands a small wrapped gift box (plain paper, ribbon) to
      Lucía, who looks pleasantly surprised. Absolutely no text anywhere: no letters, words, numbers, signage text,
      menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or
      label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects,
      lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela,
      beach clichés), flags.
    status: pending
  - id: V7-06a
    file: assets/img/generated/v7-06-mercado.png
    register: R1
    size: 1024x1024
    background: opaque
    alt_es: "Hay un mercado cerca: Tem um mercado perto."
    overlay_html: "Tem um mercado perto."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. A residential street
      with a small neighbourhood grocery market (blank sign), fruit boxes at the entrance. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V7-06b
    file: assets/img/generated/v7-06-carro.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia]
    alt_es: "Lucía tiene un carro: Eu tenho um carro."
    overlay_html: "Eu tenho um carro."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression. Lucía proudly holds up a car key next to her small compact car parked on a street. Absolutely no
      text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or
      watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused
      fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V7-08
    file: assets/img/generated/v7-08-assistir.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Lucía y Thiago ven una película: assistir."
    overlay_html: "Assisti o filme."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Lucía and Thiago watch a film on a sofa with a bowl of
      popcorn; the TV screen shows only a soft abstract landscape. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-ayuda-1
    file: assets/img/generated/v8-05-ayuda-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, jorge]
    alt_es: "Lucía pregunta por la estación."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap,
      striped short-sleeved button shirt, calm and polite. Comic panel 1 of 3, same setting and characters in every
      panel. On a city sidewalk Lucía approaches Seu Jorge and asks for directions politely. Leave empty space at
      the top for speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text,
      screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must
      be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V8-05-ayuda-2
    file: assets/img/generated/v8-05-ayuda-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, jorge]
    alt_es: "Seu Jorge señala el camino."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap,
      striped short-sleeved button shirt, calm and polite. Comic panel 2 of 3, same setting and characters in every
      panel. Seu Jorge points straight ahead and then to the right with his arm. Leave empty space at the top for
      speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text,
      logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank.
      Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-ayuda-3
    file: assets/img/generated/v8-05-ayuda-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, jorge]
    alt_es: "Lucía da las gracias."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Seu Jorge, a Brazilian man about 70 years old, dark-brown skin, short white hair, flat cap,
      striped short-sleeved button shirt, calm and polite. Comic panel 3 of 3, same setting and characters in every
      panel. Lucía thanks him with a smile, Seu Jorge tips his cap. Leave empty space at the top for speech bubbles.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-comida-1
    file: assets/img/generated/v8-05-comida-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, cida]
    alt_es: "Lucía pide un sándwich y agua."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Dona Cida, a Brazilian woman about 65 years old, light-brown skin, short grey hair, glasses on a
      chain, sage-green apron over a white blouse, kind and practical. Comic panel 1 of 3, same setting and
      characters in every panel. At the bakery counter Lucía orders; Dona Cida listens. Leave empty space at the top
      for speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen
      text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be
      blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V8-05-comida-2
    file: assets/img/generated/v8-05-comida-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, cida]
    alt_es: "Dona Cida ofrece queso."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Dona Cida, a Brazilian woman about 65 years old, light-brown skin, short grey hair, glasses on a
      chain, sage-green apron over a white blouse, kind and practical. Comic panel 2 of 3, same setting and
      characters in every panel. Dona Cida shows a block of cheese, asking. Leave empty space at the top for speech
      bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos,
      brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid:
      extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-comida-3
    file: assets/img/generated/v8-05-comida-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, cida]
    alt_es: "Lucía paga y recibe la comida."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Dona Cida, a Brazilian woman about 65 years old, light-brown skin, short grey hair, glasses on a
      chain, sage-green apron over a white blouse, kind and practical. Comic panel 3 of 3, same setting and
      characters in every panel. Lucía pays with a card at a small machine (blank screen); Dona Cida hands over the
      food. Leave empty space at the top for speech bubbles. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-colega-1
    file: assets/img/generated/v8-05-colega-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Lucía y Thiago se saludan."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 1 of 3, same setting and characters in every
      panel. In a bright office, Lucía and Thiago greet each other. Leave empty space at the top for speech bubbles.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-colega-2
    file: assets/img/generated/v8-05-colega-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Thiago propone una hora."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 2 of 3, same setting and characters in every
      panel. Thiago suggests a time, showing a wall clock (no numbers). Leave empty space at the top for speech
      bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos,
      brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid:
      extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-colega-3
    file: assets/img/generated/v8-05-colega-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Se despiden hasta mañana."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 3 of 3, same setting and characters in every
      panel. Both wave goodbye at the end of the day. Leave empty space at the top for speech bubbles. Absolutely no
      text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or
      watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused
      fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-negativa-1
    file: assets/img/generated/v8-05-negativa-1.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Thiago invita a Lucía a una fiesta."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 1 of 3, same setting and characters in every
      panel. Thiago, enthusiastic, invites Lucía to a party, holding his phone (blank screen). Leave empty space at
      the top for speech bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text,
      screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must
      be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on
      cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés),
      flags.
    status: pending
  - id: V8-05-negativa-2
    file: assets/img/generated/v8-05-negativa-2.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Lucía dice que no puede."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 2 of 3, same setting and characters in every
      panel. Lucía apologises with a kind face, hand on chest. Leave empty space at the top for speech bubbles.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: V8-05-negativa-3
    file: assets/img/generated/v8-05-negativa-3.png
    register: R1
    size: 1024x1024
    background: opaque
    characters: [lucia, thiago]
    alt_es: "Quedan para otra vez."
    overlay_html: "Bocadillos con el intercambio correspondiente del capítulo 8."
    prompt: >-
      Editorial digital gouache illustration for an adult language-learning book. Soft visible brushwork, gentle
      paper grain, warm late-afternoon light, muted desaturated palette: deep petrol blue (#192d34), teal (#17645d),
      terracotta (#994938), warm cream (#f6f3ed), sage green and soft ochre. Everyday urban Brazil, realistic adult
      proportions, natural relaxed poses, calm friendly mood. Simple uncluttered background with clear empty areas
      where text labels will be added later. Same painterly style as the book cover reference. Characters (keep
      exactly this appearance): Lucía, a Latin American woman about 32 years old, light-tan skin, dark brown hair in
      a low bun, small gold hoop earrings, cream short-sleeved button shirt, olive-green trousers, curious warm
      expression; Thiago, a Brazilian man about 33 years old, medium-brown skin, short dark wavy hair, light-blue
      polo shirt, grey trousers, relaxed friendly smile. Comic panel 3 of 3, same setting and characters in every
      panel. Both smile; Thiago gives a thumbs-up, no hard feelings. Leave empty space at the top for speech
      bubbles. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos,
      brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid:
      extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-copo-agua
    file: assets/img/objetos/copo-agua.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [copo, agua, água]
    alt_es: "Un vaso de agua (sede: sed; copo: vaso)."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a plain clear drinking glass full of water. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-predio-escritorio
    file: assets/img/objetos/predio-escritorio.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [predio, prédio, escritorio]
    alt_es: "Un edificio de oficinas (sede de empresa)."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a small modern office building with a few floors. Absolutely no text anywhere: no letters,
      words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu
      board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or
      eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-olho
    file: assets/img/objetos/olho.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [olho]
    alt_es: "Un ojo: olho."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a single friendly stylised human eye, like a soft toy, with eyelashes. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-carro-novo
    file: assets/img/objetos/carro-novo.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [carro]
    alt_es: "Un carro nuevo: novo."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a small shiny brand-new compact car. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-casa-nova
    file: assets/img/objetos/casa-nova.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [casa]
    alt_es: "Una casa nueva: nova."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a small new house with a fresh coat of paint. Absolutely no text anywhere: no letters,
      words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu
      board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or
      eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-porco
    file: assets/img/objetos/porco.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [porco]
    alt_es: "Un cerdo: porco."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: one pink pig standing. Absolutely no text anywhere: no letters, words, numbers, signage
      text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook,
      calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated
      objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba,
      football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-porcos
    file: assets/img/objetos/porcos.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [porcos, porco]
    alt_es: "Tres cerdos: porcos."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: three pink pigs standing together. Absolutely no text anywhere: no letters, words, numbers,
      signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-novelo-la
    file: assets/img/objetos/novelo-la.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [la, lã, novelo]
    alt_es: "Un ovillo de lana: lã."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a ball of soft wool yarn with knitting needles. Absolutely no text anywhere: no letters,
      words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu
      board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or
      eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-mao-apontando
    file: assets/img/objetos/mao-apontando.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [mao, mão, apontar]
    alt_es: "Una mano que señala lejos: lá."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a hand pointing far away into the distance. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-etiqueta-preco
    file: assets/img/objetos/etiqueta-preco.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [preco, preço, etiqueta]
    alt_es: "Una etiqueta de precio: caro."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a blank price tag hanging on a string. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-doce
    file: assets/img/objetos/doce.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [doce, bala]
    alt_es: "Un caramelo: doce."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a single wrapped soft caramel candy. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-relogio-12
    file: assets/img/objetos/relogio-12.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [relogio, relógio]
    alt_es: "Un reloj que marca las doce: doze."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a round wall clock with a plain face and no numbers, both hands pointing straight up.
      Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand
      marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or
      fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-banho
    file: assets/img/objetos/banho.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [banho, banheira]
    alt_es: "Una bañera: banho."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a small bathtub with soap bubbles and a rubber duck. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-pneu
    file: assets/img/objetos/pneu.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [pneu]
    alt_es: "Un neumático: pneu."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a single car tyre. Absolutely no text anywhere: no letters, words, numbers, signage text,
      menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or
      label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects,
      lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela,
      beach clichés), flags.
    status: pending
  - id: OBJ-cidade
    file: assets/img/objetos/cidade.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [cidade]
    alt_es: "Una ciudad: cidade."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a small cluster of city buildings on a round base. Absolutely no text anywhere: no letters,
      words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu
      board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or
      eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-calendario-hoje
    file: assets/img/objetos/calendario-hoje.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [calendario, calendário, hoje]
    alt_es: "Un calendario: hoje."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a tear-off daily calendar with a blank page. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-chuva
    file: assets/img/objetos/chuva.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [chuva]
    alt_es: "Una nube con lluvia: chuva."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a soft grey rain cloud with falling drops. Absolutely no text anywhere: no letters, words,
      numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-xicara
    file: assets/img/objetos/xicara.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [xicara, xícara]
    alt_es: "Una taza de café: xícara."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a coffee cup with saucer, filled with black coffee. Absolutely no text anywhere: no letters,
      words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu
      board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or
      eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-taca
    file: assets/img/objetos/taca.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [taca, taça]
    alt_es: "Una copa de vino: taça."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a stemmed wine glass with red wine. Absolutely no text anywhere: no letters, words, numbers,
      signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-polvo
    file: assets/img/objetos/polvo.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [polvo]
    alt_es: "Un pulpo: polvo."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a friendly purple octopus. Absolutely no text anywhere: no letters, words, numbers, signage
      text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook,
      calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated
      objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba,
      football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-cachorro-adulto
    file: assets/img/objetos/cachorro-adulto.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [cachorro, cao, cão]
    alt_es: "Un perro adulto: cachorro."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: an adult medium-sized mixed-breed dog sitting, caramel fur, clearly an adult and not a
      puppy. Absolutely no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos,
      brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid:
      extra or fused fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups,
      photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-rato
    file: assets/img/objetos/rato.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [rato]
    alt_es: "Un ratón (el animal): rato."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a small grey mouse (the animal) sitting on its hind legs. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-oficina
    file: assets/img/objetos/oficina.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [oficina]
    alt_es: "Un taller mecánico: oficina."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a small car on a hydraulic lift with a red toolbox and a wrench beside it. Absolutely no
      text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or
      watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused
      fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-leite
    file: assets/img/objetos/leite.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [leite]
    alt_es: "Leche: o leite."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a glass of milk next to a plain unlabelled milk carton. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-mala
    file: assets/img/objetos/mala.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [mala, viagem]
    alt_es: "Una maleta: a viagem."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a travel suitcase with wheels. Absolutely no text anywhere: no letters, words, numbers,
      signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board,
      notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes,
      duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival,
      samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-arvore
    file: assets/img/objetos/arvore.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [arvore, árvore]
    alt_es: "Un árbol: a árvore."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a round leafy tree. Absolutely no text anywhere: no letters, words, numbers, signage text,
      menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or
      label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects,
      lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela,
      beach clichés), flags.
    status: pending
  - id: OBJ-nariz
    file: assets/img/objetos/nariz.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [nariz]
    alt_es: "Una cara de perfil con la nariz destacada: o nariz."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a cute stylised face in profile with the nose gently highlighted in terracotta. Absolutely
      no text anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or
      watermarks. Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused
      fingers, distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh
      shadows, stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-sal
    file: assets/img/objetos/sal.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [sal]
    alt_es: "Un salero: o sal."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a glass salt shaker. Absolutely no text anywhere: no letters, words, numbers, signage text,
      menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or
      label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects,
      lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela,
      beach clichés), flags.
    status: pending
  - id: OBJ-chave
    file: assets/img/objetos/chave.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [chave]
    alt_es: "Una llave: chave."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a single house key. Absolutely no text anywhere: no letters, words, numbers, signage text,
      menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu board, notebook, calendar or
      label must be blank. Avoid: extra or fused fingers, distorted hands, faces or eyes, duplicated objects,
      lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil (carnival, samba, football, favela,
      beach clichés), flags.
    status: pending
  - id: OBJ-cafezinho
    file: assets/img/objetos/cafezinho.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [cafezinho, cafe, café]
    alt_es: "Un cafecito: cafezinho."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a tiny espresso cup on a saucer with a small spoon. Absolutely no text anywhere: no letters,
      words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign, screen, menu
      board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands, faces or
      eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-despertador
    file: assets/img/objetos/despertador.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [despertador]
    alt_es: "Un despertador: acordar."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a classic twin-bell alarm clock with no numbers on the face. Absolutely no text anywhere: no
      letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks. Any sign,
      screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers, distorted hands,
      faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows, stereotypes of Brazil
      (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-tv
    file: assets/img/objetos/tv.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [tv, televisao, televisão]
    alt_es: "Un televisor: assistir."
    prompt: >-
      Soft 3D render of a single isolated object for a picture dictionary in a language-learning book. Centered,
      three-quarter view, the object fills about 70% of the frame, transparent background, soft diffused studio
      light from the upper left, only a very soft contact shadow directly under the object, rounded friendly forms,
      matte clay-like materials, gentle warm pastel colors in harmony with teal (#17645d), terracotta (#994938) and
      cream (#f6f3ed). Same visual style as the Corgly reference objects (presunto, borracha, janela, cadeira, rua,
      pão). The object: a flat television on a low stand showing a soft abstract landscape. Absolutely no text
      anywhere: no letters, words, numbers, signage text, menu text, screen text, logos, brand marks or watermarks.
      Any sign, screen, menu board, notebook, calendar or label must be blank. Avoid: extra or fused fingers,
      distorted hands, faces or eyes, duplicated objects, lipstick marks on cups, photorealism, harsh shadows,
      stereotypes of Brazil (carnival, samba, football, favela, beach clichés), flags.
    status: pending
  - id: OBJ-presunto
    file: assets/img/objetos/presunto.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [presunto, presunto]
    alt_es: "Objeto del banco Corgly: presunto."
    prompt: null   # reutilizar do banco
    status: pending
  - id: OBJ-borracha
    file: assets/img/objetos/borracha.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [borracha, borracha]
    alt_es: "Objeto del banco Corgly: borracha."
    prompt: null   # reutilizar do banco
    status: pending
  - id: OBJ-janela
    file: assets/img/objetos/janela.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [janela, janela]
    alt_es: "Objeto del banco Corgly: janela."
    prompt: null   # reutilizar do banco
    status: pending
  - id: OBJ-cadeira
    file: assets/img/objetos/cadeira.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [cadeira, cadeira]
    alt_es: "Objeto del banco Corgly: cadeira."
    prompt: null   # reutilizar do banco
    status: pending
  - id: OBJ-rua
    file: assets/img/objetos/rua.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [rua, rua]
    alt_es: "Objeto del banco Corgly: rua."
    prompt: null   # reutilizar do banco
    status: pending
  - id: OBJ-pao
    file: assets/img/objetos/pao.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [pao, pão]
    alt_es: "Objeto del banco Corgly: pao."
    prompt: null   # reutilizar do banco
    status: pending
  - id: OBJ-ponte
    file: assets/img/objetos/ponte.png
    register: R2
    size: 1024x1024
    background: transparent
    bank_first: true
    bank_keywords: [ponte, ponte]
    alt_es: "Objeto del banco Corgly: ponte."
    prompt: null   # reutilizar do banco
    status: pending
```

