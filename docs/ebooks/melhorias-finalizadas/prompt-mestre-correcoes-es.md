# PROMPT MESTRE DE CORREÇÃO — *Portugués de Brasil para hispanohablantes: lo que ya sabes y lo que cambia*

> Este prompt foi produzido a partir de uma auditoria completa da edição de 179 páginas (PDF gerado com WeasyPrint 69.0) e de todos os arquivos de produção anexados. Ele é autossuficiente: use-o junto com os arquivos do projeto. Cada problema traz localização, evidência, gravidade, correção, arquivos afetados e critério de aceitação. Os números de página referem-se ao PDF auditado (a numeração impressa coincide com a do arquivo).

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
6. as pendências que dependem de pessoas (revisão nativa, licenças, decisões de produto) fiquem registradas, nunca declaradas como resolvidas.

### A.3 Restrições invioláveis
- Não invente fontes, estudos, números, DOIs, links, recursos de áudio, ISBN, datas ou revisões humanas. Os DOIs citados neste prompt como "candidatos" devem ser resolvidos e conferidos antes de entrar no livro.
- Não declare que houve revisão nativa, científica ou de espanhol. A página de créditos deve continuar dizendo a verdade.
- Não altere trechos corretos só para "melhorar o estilo". Toda mudança precisa estar ligada a um ID deste prompt.
- Mantenha: tuteo neutro latino-americano no texto explicativo; variante ensinada = português do Brasil; meta = inteligibilidade, não sotaque nativo; tom honesto sobre limites (sem promessa de fluência em 30 dias).
- Não transforme o livro contrastivo em gramática genérica. Acréscimos só os classificados aqui como Essencial ou Importante.
- Não aumente o número de páginas sem necessidade demonstrada; várias correções de diagramação devem, ao contrário, reduzir páginas quase vazias.
- Toda frase nova em português do Brasil escrita por você entra na lista "Pendiente de revisión nativa" de `research.md` (ver S.3).

### A.4 Limitações desta auditoria (registradas, não inventadas)
- As páginas web das fontes **não puderam ser abertas** durante a auditoria (acesso à web bloqueado). Nenhuma afirmação deste prompt sobre o *conteúdo* das fontes foi verificada externamente; o que se verificou foi a correspondência entre o texto do livro e o resumo "Sustenta:" de cada fonte em `research.md`, e a coerência interna. A verificação externa é tarefa obrigatória sua (Seção N).
- O template HTML/CSS e o script `layout/render_figures.py` citados em `images-plan.md` **não foram anexados**. As correções de diagramação e de figuras estão descritas em termos de resultado e de regras CSS; localize os arquivos reais antes de editar.
- Os links externos não puderam ser testados (ver T.6).
- As afirmações linguísticas que sustentam os P0 e P1 (GRAM-01, FON-01 a FON-05, LEX-01 a LEX-03, TRAD-01, PRAG-01, ESP-01b/e, REF-02c) passaram por uma segunda conferência independente, também feita por IA. Ela **não substitui** a revisão nativa (S.1).
- **Decisão do autor registrada após a auditoria:** a nova edição **terá áudio complementar**, disponível na plataforma **corgly.app**. Isso define a opção de J.4 e muda créditos, exercícios de percepção, plano, Anexo C e capa (ver COM-01). O endereço exato de cada faixa, a forma de acesso (aberto, login, código do comprador) e a lista de faixas gravadas **não** foram informados: peça-os ao autor e não invente URLs, números de faixa nem conteúdo de gravações.
- Os dois PDFs anexados são idênticos (mesmo MD5 `02284d72e4f4dcb8a0c1d399aba85b4d`); não há versão anterior para comparar.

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

Verificação feita: o texto do PDF corresponde parágrafo a parágrafo aos Markdown (as únicas diferenças são de formatação: caixas "En una frase", tabelas e links do Anexo E). Portanto, **corrija sempre no Markdown e regenere o PDF**; nunca edite o PDF diretamente.

---

## SEÇÃO C — Diagnóstico consolidado da versão atual

### C.1 Parecer
**Aprovável após correções, condicionado.** A arquitetura pedagógica é boa (abordagem contrastiva coerente, honestidade sobre limites, rotina de recuperação ao fim de cada capítulo, soluções separadas, plano diário com critério de conclusão, bookmarks e índice com links funcionando). Mas há erros que ensinam algo incorreto (P0), exercícios que exigem conteúdo ainda não ensinado, uma figura de abertura que risca as formas corretas, bibliografia pouco utilizável, PDF sem marcação de acessibilidade e ausência de áudio na edição auditada, num livro em que dois capítulos são de pronúncia (o autor decidiu publicar áudio complementar na corgly.app; o livro ainda precisa ser integrado a ele). **Não comercializar** antes de: (1) resolver todos os P0 e P1; (2) concluir a revisão nativa PT-BR e a revisão de espanhol registradas em `research.md`; (3) ter o áudio complementar publicado na corgly.app e citado corretamente no livro; (4) passar nos testes da Seção T.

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
| 20 | Ilustrações | 5 | Objetos 3D úteis; três estilos misturados; sobreposição em IMG07 |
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
- **Arquivos impactados:** `07-trampas-pequenas.md`; `anexos.md` (Anexo D, linha *ser, estar, ficar* — manter *O banco fica perto* sem dizer que *é* é errado); `09-plan-de-30-dias.md` Dia 20 ("Producción: *O banco fica perto*" pode ficar) e Dia 30 (modelo *O mercado fica perto* + aceitar *é perto*).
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
3. **Marcador no texto:** junto a cada exemplo gravado, `🔊 1.03` (ou o identificador real), como link clicável para a faixa se o autor fornecer URL por faixa; senão, para a página geral do áudio. Não pôr 🔊 em exemplo sem faixa gravada.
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

## SEÇÃO O — Capa e identidade visual

### CAP-01 · P2 · MR — capa (p.1; imagem embutida 832×1248 px, 151 ppi)
**Observado:** título em EB Garamond bem legível; sobretítulo "DESDE TU ESPAÑOL" em dourado espaçado; subtítulo e tagline em sans pequena; ilustração pictórica (dois adultos numa mesa, letreiro "PADARIA", caderno em branco); autor em sans negrito. Em miniatura de 120 px, a tagline vira uma mancha ilegível; nada na imagem comunica a passagem espanhol→português (a cena seria igual num livro de português para anglófonos); a xícara do homem tem uma marca vermelha de batom (artefato de geração, visível ao ampliar); a resolução é baixa para lojas que pedem capas de ~1600×2560 px (confirme o requisito da plataforma escolhida).
**Direção (o que mudar):**
1. **Remover a tagline** «Lo que ya se parece, el sonido que cambia la palabra y el portugués que de verdad se habla.» da capa (fica para a descrição da loja): é ilegível em miniatura. A promessa de som fica coberta pelo áudio da corgly.app; se quiser sinalizá-lo na capa, use o selo «Con audio en corgly.app» descrito em J.4.3 (só depois de o áudio estar publicado).
2. **Assinatura contrastiva:** acrescentar, entre o subtítulo e a ilustração, um par tipográfico grande, o mesmo sistema visual das figuras internas: `información → informação` (espanhol em cinza-quente, português em teal, a parte que muda sublinhada **abaixo da linha de base**). Altura de x ≥ 4% da altura da capa. Sem bandeiras (bandeira = país, não língua).
3. **Hierarquia:** sobretítulo (dourado, 1) → título (branco, serif, 2 linhas) → subtítulo (branco 85%, sans) → par contrastivo → ilustração → autor. Margens laterais iguais (≥ 8% da largura).
4. **Ilustração:** gerar/reexportar a ≥ 1600×2400 px; corrigir o artefato da xícara; manter caderno em branco e "PADARIA" (marcador de Brasil sem estereótipo). Se a cena for refeita, manter o estilo pictórico atual (é coerente com o público adulto).
5. **Teste de miniatura:** exportar a capa a 120×180 px e 200×300 px; título e par contrastivo devem continuar legíveis.
**Preservar:** paleta (azul-petróleo escuro, dourado, teal), título em serif, nome do autor.

### DES-02 · P2 · IC — semântica dos componentes
Hoje o amarelo serve a exercícios **e** a "Nota del libro"; "Nota regional" às vezes é texto corrido, às vezes caixa cinza («Nota del libro, para España», p.39, 99, 116). Defina e aplique um sistema de componentes (uma classe CSS por tipo):
| Componente | Aparência |
|---|---|
| Exercício (cabeçalho) | barra amarela (atual) |
| Soluções | título amarelo grande (atual) |
| Consejo (ex-"Nota del libro") | caixa com filete teal à esquerda, fundo neutro |
| Nota regional | rótulo «Nota regional · España» em versalete + texto, sem caixa amarela |
| Forma a evitar | `✗` + terracota (J.1) |
| Lo que ya sabes / Lo que cambia | atual (teal-claro / rosa-claro) |
**Aceitação:** cada cor tem um só significado; tabela de componentes no relatório final.

### DES-03 · P2 · RR — espanhol citado com estilo de português
O livro diz (p.6): «La frase en portugués va en cursiva», mas palavras **espanholas** citadas também saem em itálico teal (ex.: p.8 *llamar*; p.34 *ocho*, *auto*, *ll*, *y*). O leitor perde o código de cores PT/ES.
**Correção:** itálico teal **só** para português. Formas espanholas citadas: redonda entre «…». Implemente marcando o português com `lang="pt-BR"` (ver A11Y-01) e estilizando por idioma. Revise as ocorrências caso a caso (são muitas nos caps. 0, 2 e no Anexo B).

---

## SEÇÃO P — Ilustrações e diagramas

**Regras gerais para todas as figuras (IMG01–IMG12):**
- Texto das figuras como **texto real** (SVG com texto ou HTML/CSS), não rasterizado. Só os objetos 3D ficam em bitmap.
- Corpo mínimo de **8 pt na página** (hoje os rótulos internos medem cerca de 5–6 pt: ex. "se lee sin esfuerzo", "no es el jamón curado", "Seguir después es opcional").
- `alt` curto em cada `<img>`/`<svg>` + legenda que diga o essencial (a informação não pode existir só na imagem).
- Não repetir a mesma frase três vezes (texto do corpo + rodapé interno + legenda), como acontece hoje em IMG01.
- Estilo: diagramas planos (atuais) + objetos 3D apenas quando o objeto é o significado da palavra (IMG06, IMG07, IMG10). Não acrescentar ilustrações decorativas.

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

### Q.2 · Hifenização
Palavras portuguesas são hifenizadas com regras do espanhol: p.63 «O ca‐rro ficou na oficina» (em português, *car-ro*). Ao marcar `lang="pt-BR"` (A11Y-01), o WeasyPrint aplica o dicionário português; se não houver dicionário pt-BR instalado, use `hyphens: manual` nos trechos em português. **Aceitação:** nenhuma divisão *ca-rro*, *pá-ssaro* em palavras portuguesas.

### Q.3 · Legendas
As legendas HTML sob as figuras (sans cinza ~8 pt) repetem o texto do corpo. Mantenha legendas de 1 frase, ≥ 8,5 pt, contraste ≥ 4,5:1.

### Q.4 · Leitura em celular
O PDF A5 de página fixa exige zoom em telas pequenas. MR (P3): gerar também uma edição EPUB reflowable a partir dos mesmos Markdown, com as figuras em SVG; não é obrigatório para esta edição.

### Q.5 · P3 — refinamentos
- Marcação de letras citadas inconsistente (p.34: «una t que suena como ch» em redonda; noutras páginas em itálico): padronizar letras citadas em itálico.
- Índice (p.4): acrescentar subentradas Anexo A–E (e F, se criado).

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
**Aceitação:** veraPDF sem erros PDF/UA bloqueantes (ou lista justificada das pendências); `pdfinfo` mostra `Tagged: yes`; amostra de 20 links internos testada.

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
`pdfinfo` (`Tagged: yes`, título, autor), `pdffonts` (todas embutidas), veraPDF PDF/UA-1, tamanho do arquivo (meta < 15 MB), `pdfimages -list` (capa ≥ 1600 px de largura se for a mesma imagem da loja).

### T.10 · Áudio complementar (corgly.app)
```python
refs = re.findall(r'🔊\s*(\d+\.\d+)', todo_o_livro)          # ids citados no livro
pistas = ler_csv('guion-audio.csv')                           # ids e textos gravados
assert set(refs) <= set(pistas.ids), set(refs) - set(pistas.ids)
for r in refs: assert texto_do_exemplo(r) == pistas[r].texto_pt   # mesmo texto
assert '[[AUDIO-PENDIENTE' not in pdf_text
```
- Abrir na corgly.app uma amostra de ≥ 20 faixas (todas as dos caps. 1–2) e confirmar que o identificador, o texto e a ordem anunciada nas soluções batem com o que se ouve.
- Testar o link/QR dos créditos e do cap. 0 no PDF final, deslogado e logado conforme a forma de acesso definida.
- `grep -n 'una serie o de un podcast\|Pide a una persona nativa que las grabe\|Este PDF no trae audio' *.md` → 0.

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
8. P2 resolvidos ou justificados um a um no relatório; P3 opcionais.

---

## SEÇÃO V — Entregáveis

1. Markdown corrigidos (`00-…` a `09-…`, `anexos.md`, `creditos.md`) e `research.md`, `outline.md`, `images-plan.md` atualizados.
2. Figuras novas IMG01–IMG12 (fonte SVG/HTML + exportação usada no PDF) e capa revisada.
3. Template/CSS com as regras de quebra, componentes e `lang`.
4. PDF da nova edição.
5. `revision-nativa.csv` (S.4) e `notas-revision.csv` (EST-01).
6. `guion-audio.csv` (J.4.2): roteiro de gravação para a corgly.app, revisado, com identificadores iguais aos marcadores 🔊 do livro, e a lista de perguntas de J.4.1 respondidas pelo autor (ou marcadas como pendentes).
7. **Relatório final** (`relatorio-correcoes.md`) com uma linha por ID deste prompt: estado (corrigido / adiado com justificativa / dependente do autor), arquivos alterados, como foi verificado, e o resultado de cada teste da Seção T. Mencione explicitamente o que **não** foi possível verificar.

---

## Ordem de execução recomendada

1. Ler todos os arquivos; reproduzir as evidências dos P0 (abrir p.9, p.40/50 e créditos) antes de mudar qualquer coisa.
2. P0: IMG-01, FON-01; preparar S.3/S.4 (PUB-01).
3. P1 de conteúdo: GRAM-01, FON-02, FON-03, FON-04, LEX-01, LEX-02, LEX-03, TRAD-01, PRAG-01.
4. Traduções e espanhol (Seções E, F).
5. Estrutura: EST-01 (marca "Nota del libro"), DES-01 (formas erradas).
6. Exercícios e lacunas: EXE-01, EXE-02, EXE-03 (tabela de pretérito), EXE-04; J.3.
6b. Áudio: obter as respostas de J.4.1; escrever `guion-audio.csv` (J.4.2) com os textos já corrigidos e enviá-lo à revisão nativa antes da gravação; inserir os marcadores 🔊 e reescrever os exercícios de percepção (J.4.3).
7. Avaliação: AVA-01.
8. Plano: PLAN-01 a PLAN-04.
9. Bibliografia: REF-01, REF-02, REF-03 (com verificação externa real).
10. Figuras (Seção P), depois capa (CAP-01).
11. Diagramação, componentes e acessibilidade (Seções O, Q, R).
12. Créditos (EST-02) e documentos internos (EST-03).
13. Gerar o PDF; executar toda a Seção T; corrigir o que falhar; repetir T.7 e T.9.
14. Escrever o relatório final (V.6).

Regras durante a execução: nada de mudanças silenciosas que alterem o sentido pedagógico; nada removido sem justificativa no relatório; nada declarado "concluído" sem ter sido verificado na versão gerada.
