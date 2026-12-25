# Auditoria final (v3) — *Brazilian Portuguese for English Speakers* (PDF de 175 páginas)

Versão auditada: PDF de 175 p., WeasyPrint 69.0, 140 × 210 mm, 9,0 MB, gerado em 22/10/2026. Comparada frase a frase com a versão anterior (148 p.). Data: 23/10/2026.

## O que foi feito, e os limites

**Examinado:**
- As 175 páginas, renderizadas a 90 dpi; as páginas com figuras e cartões também a 150 dpi.
- As 69 imagens embutidas (capa, 12 cenas e 56 ícones/cartões).
- Diff de texto v2 → v3.
- Árvore de tags e textos alternativos; idioma dos trechos; links (142 externos e 282 internos).
- Corpo mínimo das fontes; páginas vazias; ordem dos códigos de áudio; lista de fontes.

**Não examinado:**
- **A pasta `../corgly-desktop/public/`.** Esta sessão não está ligada ao seu computador.
- **Fontes externas.** Os textos originais não foram abertos de novo nesta rodada.
- **Áudio.** Ainda não está publicado.

---

## Diagnóstico executivo

### O salto desta versão

A v3 é, de longe, a melhor versão. Corrigido e funcionando:
- **Zero vazamentos de notas de processo e zero placeholders visíveis.** Exceção: a declaração honesta de que não houve revisão (p11).
- **Metadados completos:** título, autor, assunto, palavras-chave e en-US.
- **PDF marcado,** com 69/69 figuras com texto alternativo, H1–H3, tabelas e listas.
- **Fontes:** Wikipedia removida; numeração contínua [1]–[76] com links internos.
- **Visual:**
  - 10 aberturas ilustradas com personagens consistentes (Daniel e Marina);
  - cartões de pares mínimos e de falsos amigos com objetos;
  - grade de gênero e de ser/estar/ficar;
  - padaria em quadrinhos;
  - chat × e-mail;
  - fluxograma de recusa;
  - escada de polidez;
  - blocos de acento;
  - linha do tempo da revisão;
  - roteiro "What to do next";
  - cartão destacável de survival phrases.
- **Hierarquia tipográfica:** o português em azul-negrito e a tradução em romano.
- **Áudio:** chips de faixa em ordem e sem lacunas.
- **Conteúdo:** *bem* [bẽj̃] BẼY; respellings de átonas uniformizados; Listening checks com faixas T.

O livro deixou de ser maçante. **Cerca de 50 das 175 páginas têm elemento visual.** No miolo dos capítulos, quase não há sequência de mais de 3–4 páginas só de texto.

### O que ainda impede o lançamento (P0)

1. **Não houve revisão humana.** O próprio livro diz isso na p11. Continua sendo condição para vender.
2. **O áudio não está acessível pelo PDF.**
   - Nenhum dos chips "corgly.app" é um link: há 0 URIs para corgly.
   - A p162 diz ao leitor: "The page address is not in this PDF until the tracks are published."
   - Lançar assim vende uma promessa que o leitor não consegue usar.

### O que deve ser corrigido antes (P1)

- **Texto falso gerado por IA na abertura do cap. 2 (p27).** As capas de livros na vitrine trazem "BILAND", "PLANTNIA", "EAB TICTICE", "ILLINO", "MALLENDA BECA". Além disso, a placa da porta está em branco, e "PUXE pull" ficou solto abaixo da imagem, em vez de aparecer sobre a placa. O alt text diz que a palavra está composta na placa, mas não está.
- **Ícones que ensinam o significado errado:**
  - *costume* (p38) mostra uma **fantasia de bobo da corte**, que é exatamente o falso amigo que o cartão manda evitar;
  - *é rapidinho* (p120) mostra uma **tempestade com raios**;
  - *Ela é médica* (p80) mostra um **médico homem**;
  - *sede* "thirst" (p54) mostra uma **xícara de café**;
  - *mau* (p54) mostra uma luva cinza;
  - *Estou cansado* (p80) mostra uma pessoa coçando a cabeça.
- **Seis "ícones" que são só monogramas provisórios:** êx, sê, rec, esq, edu e "a" (para *a cama*), nas p38 e p88. O "sê" ainda parece um respelling, quando a sílaba tônica de *sensível* é SÍ.
- **Último quadro da padaria (p105) incoerente:**
  - o cenário muda para uma cozinha doméstica, sem atendente;
  - quem aponta é Daniel, mas a fala é do atendente;
  - o pão é uma bola redonda com manteiga derretendo, não um pão francês na chapa;
  - o alt text descreve outra cena ("The attendant points…").
- **A abertura do cap. 6 (p97) repete o quadro 1 da padaria (p104).** É a mesma imagem duas vezes.
- **Aberturas dos caps. 8 e 9 (p129 e p141) em outro estilo.** São fotorrealistas, em retrato e de baixa resolução (832 × 1248, ~203 ppi). As demais são guache, em paisagem 4:3. Como são mais altas, empurram o chip de áudio para a página seguinte.
- **Páginas quase vazias por transbordo:**
  - p46, p130 e p142 têm só o chip de áudio (3% de uso);
  - p96, p138 e p175 têm 1–2 linhas;
  - p111 traz o Listening check sozinho.
- **"Só para eu me organizar: é um sim, ou ainda não dá?"** continua em 8 lugares (p117, 118, 124, 127, 146, 149, 153, 164). É decalque de "is it a yes?". A versão natural é *Só pra eu me organizar: vai dar ou não vai dar?* A p117 usa "para" e a p118 "pra", para a mesma frase.
- **Figura chat × e-mail (p106) com erro lógico.** O e-mail é endereçado "To: João" e pergunta "onde está o João?". Além disso, as palavras portuguesas foram hifenizadas dentro dos balões (es-pera, espe-rar, espera-mos).
- **O Listening check do cap. 6 (p111) entrega a resposta no enunciado:** "You hear: Um pão de queijo e um café com leite, por favor."
- **A âncora "law" para ó reaparece.** Na p49 ("the vowel of 'law' held still") e na p101 (olha: "the open o of 'law'"), contradizendo as p18, 55 e 70 ("English 'law' is a risky model").
- **Objetivos do cap. 3 (p45) com faixa errada:** "tracks A3.01–A3.T1"; o certo é A3.01–A3.24, teste A3.T1.
- **Nenhum trecho em português tem marcação de idioma.** O único /Lang do arquivo é o en-US do documento, então o leitor de tela lê *você*, *cadê* e *pão* com fonética inglesa.

### P2/P3

- **Citações e chips:**
  - as citações agora são números soltos ("Latin 4."), mas o texto da p7 ainda diz "A code in square brackets, such as 1";
  - os chips de áudio ficam entre a palavra e a vírgula, criando um espaço antes da pontuação (p48, 50, 51, 64–69, 134, 159–160).
- **Ícones do banco:**
  - com fundo cinza quadrado não removido (p35, p53, p63);
  - o carro dessaturado (p63);
  - o mesmo calendário em três cartões (pretender, eventualmente, data);
  - a mesma porta em três (puxar, bato, porta ficou aberta).
- **Grades com sobras:** linha vazia no fim da grade de pares (p53) e moldura vazia no pé da p35.
- **Legenda duplicada na p80** ("Permanent versus temporary does not decide…" duas vezes).
- **Teste do papel (p49):** a tira está na horizontal no quadro 1 e na vertical no quadro 3.
- **Abertura do cap. 1:** Daniel aparece três vezes, e o casal ao fundo parece Daniel e Marina.
- **Capa:** a marca de batom na xícara do homem continua (é a mesma arte, com upscale).
- **Fontes:** 62 das 76 referências sem autor e/ou ano.
- **Cobertura de áudio fraca onde o áudio mais importa:**
  - cap. 6: só tá e sei lá na tabela de formas e nos marcadores;
  - cap. 7: diminutivos e as "três versões" sem faixa, exceto A7.05.
- **Inglês americano a polir:** "Shall we…", "I'd really like to, but today won't work", "Can you answer me today?", "It's quick", "Pick the next item because you missed it".
- **Nomes de personagens sem apresentação:** "Daniel" aparece nos textos alternativos, mas o livro nunca o apresenta.

### Rubrica (1 a 5)

| Dimensão | v1 | v2 | v3 |
|---|---|---|---|
| Português brasileiro | 3,5 | 4 | 4 (falta a revisão nativa; um decalque recorrente) |
| Fonética, IPA e respelling | 3 | 3,5 | 4 |
| Traduções | 3 | 4 | 4 |
| Inglês editorial | 2,5 | 3 | 3,5 |
| Pedagogia | 3,5 | 4 | 4,5 |
| Evidência e referências | 2,5 | 2,5 | 3 |
| Visual e diagramação | 3,5 | 3 | 4 |
| Técnica e acessibilidade | 2 | 2 | 4 |
| Prontidão comercial | 2 | 2,5 | 3 (os dois P0 são externos ao texto) |

---

## Matriz (v3)

| ID | Prior. | Pág. | Problema | Correção resumida |
|---|---|---|---|---|
| F-01 | P0 | p11 | Sem revisão humana | Revisão nativa + fonética + inglês; depois, trocar o texto da p11 |
| F-02 | P0 | chips, p10, p162 | Áudio sem URL nem links | URL real; chips clicáveis; reescrever a p162 |
| F-03 | P1 | p27 | Pseudo-texto nas capas de livros; PUXE fora da placa | Regenerar sem texto; compor PUXE sobre a placa |
| F-04 | P1 | p38 | Ícone de *costume* = fantasia (o significado errado) | Ícone de hábito/rotina |
| F-05 | P1 | p120 | *é rapidinho* = tempestade | Cronômetro com traços de movimento |
| F-06 | P1 | p80 | *Ela é médica* = médico homem | Médica |
| F-07 | P1 | p54 | *sede* thirst = café; *mau* = luva | Copo d'água; polegar para baixo |
| F-08 | P1 | p38, p88 | 6 monogramas provisórios | Ícones reais |
| F-09 | P1 | p105 | Quadro 4 incoerente; alt divergente | Regenerar no mesmo cenário |
| F-10 | P1 | p97 | Abertura = quadro 1 repetido | Nova abertura (fachada da padaria) |
| F-11 | P1 | p129, p141 | Estilo foto, retrato, 203 ppi | Regenerar em guache, paisagem |
| F-12 | P1 | p46, 130, 142, 96, 138, 175, 111 | Páginas quase vazias | Ajustes de layout (§6 do prompt) |
| F-13 | P1 | 8 ocorrências | "é um sim, ou ainda não dá?" | "vai dar ou não vai dar?" |
| F-14 | P1 | p106 | E-mail para João perguntando por João; hifenização nos balões | Reescrever a figura |
| F-15 | P1 | p111 | Listening check com a resposta no enunciado | Remover |
| F-16 | P1 | p49, p101 | Âncora "law" | Reescrever |
| F-17 | P1 | p45 | "A3.01–A3.T1" | "A3.01–A3.24 · test A3.T1" |
| F-18 | P1 | livro inteiro | Sem `lang="pt-BR"` nos trechos em português | Marcar spans |
| F-19 | P2 | p7 | "square brackets, such as 1" | Citação sobrescrita e texto novo |
| F-20 | P2 | vários | Chip antes da pontuação | Chip depois da pontuação |
| F-21 | P2 | p35, 53, 63 | Fundos quadrados nos ícones; ícones repetidos | Remover fundo; diferenciar |
| F-22 | P2 | p53, p35 | Linha e moldura vazias | Ajustar a grade |
| F-23 | P2 | p80 | Legenda duplicada | Uma legenda só |
| F-24 | P2 | p49 | Tira de papel inconsistente | Refazer o SVG |
| F-25 | P2 | p13 | Daniel três vezes | Regenerar (opcional) |
| F-26 | P2 | p1 | Marca de batom na xícara | Retocar |
| F-27 | P2 | Sources | 62 refs sem autor/ano | Completar (lista no prompt) |
| F-28 | P2 | caps. 6–7 | Pouco áudio no registro falado | Ampliar faixas |
| F-29 | P3 | caps. 6, 7, apêndice | Inglês pouco idiomático | Tabela de polimento |
| F-30 | P3 | alt texts | "Daniel" nunca apresentado | Uma linha em "How to use" |

O prompt final está em `06-prompt-final.md`.
