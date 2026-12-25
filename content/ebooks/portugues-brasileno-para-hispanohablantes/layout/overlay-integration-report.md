# Integração das imagens R1/R2 — edição 1.4

## Resultado

- As 111 entradas do manifesto estavam disponíveis: 72 `approved` e 39 `from_bank`. Fontes pendentes: **0**.
- Foram geradas **75 saídas finais**: 69 R1 (incluindo as duas versões de V0-03) e 6 objetos R2 novos.
- **27 objetos R2 existentes foram preservados**; 6 entradas R2 ficaram sem uso por não acrescentarem função didática clara; 4 folhas CAST ficaram apenas como referência de elenco.
- As dez aberturas antigas foram preservadas em `_originals/v0-01-grok.jpg` … `_originals/v9-01-grok.jpg`. A capa anterior está em `_originals/img00-portada-grok.png`.
- Todas as fontes foram arquivadas intactas e deduplicadas por SHA-256 em `_originals/`, sem alterar `assets/img/originals/`, `layout/imagegen-manifest.yaml` nem `layout/imagens-log.csv`.
- Não houve build do livro: `compose_pages.py` e `render_pdf.py` **não foram executados**.

## Arquivos criados ou alterados

- Novo: `layout/compose_overlays.py`.
- Integração visual: `layout/ebook.css`, `layout/elenco.md`, `manuscript/images-plan.md`.
- Manuscrito alterado somente na estrutura das figuras: capítulos 00 a 08 (`manuscript/00-…md` a `manuscript/08-…md`). O capítulo 09 não foi alterado.
- Saídas novas ou substituídas em `illustrations/`, listadas abaixo; backups e originais em `_originals/`.
- Este relatório: `layout/overlay-integration-report.md`.

## Decisões de integração

- As tiras V3-06, V5-06, V6-03 e V8-05 usam as cenas R1, mas o diálogo, os falantes e as glosas continuam em HTML a 8 pt. O texto não foi queimado nos quadros pequenos.
- V0-03 produz `v0-03.jpg` sem rótulos para o exercício e `v0-03-solucion.jpg` com rótulos para Soluciones.
- V1-06 e V2-05 são componentes do plano, não ids próprios no YAML: o primeiro usa os quatro objetos de metafonia; o segundo usa o carro existente e a etiqueta nova.
- IMG00 mantém título, subtítulo e par contrastivo em HTML; não foram duplicados na imagem.
- Em V8-05, o diálogo original de ajuda continua com Thiago, preservando o texto do capítulo. Os quadros com Seu Jorge foram aplicados na variante com *o senhor*, já prevista no próprio texto.
- Não existe `OBJ-largo` no manifesto. *Largo* continua com `illustrations/objetos/rua.png`; nenhuma substituta foi inventada.
- Os balões de V0-04, V4-04b, V5-03a/b, V7-06b e V7-08 foram reposicionados após inspeção real para não cobrir rostos ou objetos essenciais.

## Mapa R1 — ids e arquivos finais

Os caminhos são relativos à raiz do ebook.

| Id | Arquivo final em `illustrations/` | Uso |
|---|---|---|
| IMG00 | `img00-portada.png` | Capa; textos principais em HTML |
| V0-01 | `v0-01.jpg` | Abertura 0 |
| V1-01 | `v1-01.jpg` | Abertura 1 |
| V2-01 | `v2-01.jpg` | Abertura 2 |
| V3-01 | `v3-01.jpg` | Abertura 3 |
| V4-01 | `v4-01.jpg` | Abertura 4 |
| V5-01 | `v5-01.jpg` | Abertura 5 |
| V6-01 | `v6-01.jpg` | Abertura 6 |
| V7-01 | `v7-01.jpg` | Abertura 7 |
| V7-02 | `v7-02.jpg` | Meia-abertura da Parte 2 do capítulo 7 |
| V8-01 | `v8-01.jpg` | Abertura 8 |
| V9-01 | `v9-01.jpg` | Abertura 9, sem texto |
| V0-03 | `v0-03.jpg`; `v0-03-solucion.jpg` | Exercício e solução da leitura noturna |
| V0-04a | `v0-04-nao-entendi.jpg` | Frases de sobrevivência |
| V0-04b | `v0-04-repetir.jpg` | Frases de sobrevivência |
| V0-04c | `v0-04-devagar.jpg` | Frases de sobrevivência |
| V0-04d | `v0-04-banheiro.jpg` | Frases de sobrevivência |
| V0-04e | `v0-04-ajuda.jpg` | Frases de sobrevivência |
| V0-04f | `v0-04-obrigada.jpg` | Frases de sobrevivência |
| V1-04a | `v1-04-avo.jpg` | Par avó/avô |
| V1-04b | `v1-04-avo-circunflejo.jpg` | Par avó/avô |
| V1-04c | `v1-04-olho-verbo.jpg` | olho como «yo miro» |
| V2-06 | `v2-06-garganta.jpg` | Vibración de casa [ˈkaza] |
| V2-09-tia | `v2-09-tia.jpg` | t/d antes de i |
| V2-09-filho | `v2-09-filho.jpg` | nh/lh |
| V2-09-mulher | `v2-09-mulher.jpg` | nh/lh |
| V3-04-gravida | `v3-04-gravida.jpg` | Falso amigo grávida |
| V3-04-ruivo | `v3-04-ruivo.jpg` | Falso amigo ruivo |
| V3-04-pegar-escola | `v3-04-pegar-escola.jpg` | pegar, também ir a buscar |
| V3-04-acordar | `v3-04-acordar.jpg` | acordar |
| V3-04-brincar | `v3-04-brincar.jpg` | brincar |
| V3-06-lanchonete-1 | `v3-06-lanchonete-1.jpg` | Tira lanchonete, quadro 1 |
| V3-06-lanchonete-2 | `v3-06-lanchonete-2.jpg` | Tira lanchonete, quadro 2 |
| V3-06-lanchonete-3 | `v3-06-lanchonete-3.jpg` | Tira lanchonete, quadro 3 |
| V3-06-papelaria-1 | `v3-06-papelaria-1.jpg` | Tira papelaria, quadro 1 |
| V3-06-papelaria-2 | `v3-06-papelaria-2.jpg` | Tira papelaria, quadro 2 |
| V3-06-papelaria-3 | `v3-06-papelaria-3.jpg` | Tira papelaria, quadro 3 |
| V3-06-oficina-1 | `v3-06-oficina-1.jpg` | Tira oficina, quadro 1 |
| V3-06-oficina-2 | `v3-06-oficina-2.jpg` | Tira oficina, quadro 2 |
| V3-06-oficina-3 | `v3-06-oficina-3.jpg` | Tira oficina, quadro 3 |
| V4-04a | `v4-04-cade.jpg` | Cadê |
| V4-04b | `v4-04-onde-fica.jpg` | Onde fica |
| V4-06a | `v4-06-a-gente.jpg` | a gente = nosotros |
| V4-06b | `v4-06-as-pessoas.jpg` | as pessoas = la gente |
| V5-03a | `v5-03-habito.jpg` | Hábito em indicativo |
| V5-03b | `v5-03-amanha.jpg` | Condição futura |
| V5-06-1 | `v5-06-malas-1.jpg` | Tira das malas, quadro 1 |
| V5-06-2 | `v5-06-malas-2.jpg` | Tira das malas, quadro 2 |
| V5-06-3 | `v5-06-malas-3.jpg` | Tira das malas, quadro 3 |
| V5-06-4 | `v5-06-malas-4.jpg` | Tira das malas, quadro 4 |
| V6-03-1 | `v6-03-pao-1.jpg` | Objeto nulo, quadro 1 |
| V6-03-2 | `v6-03-pao-2.jpg` | Objeto nulo, quadro 2 |
| V6-05 | `v6-05-presente.jpg` | pra você |
| V7-06a | `v7-06-mercado.jpg` | tem = hay |
| V7-06b | `v7-06-carro.jpg` | eu tenho = posesión |
| V7-08 | `v7-08-assistir.jpg` | assistir = ver |
| V8-05-ayuda-1 | `v8-05-ayuda-1.jpg` | Variante com Seu Jorge, quadro 1 |
| V8-05-ayuda-2 | `v8-05-ayuda-2.jpg` | Variante com Seu Jorge, quadro 2 |
| V8-05-ayuda-3 | `v8-05-ayuda-3.jpg` | Variante com Seu Jorge, quadro 3 |
| V8-05-comida-1 | `v8-05-comida-1.jpg` | Comprar comida, quadro 1 |
| V8-05-comida-2 | `v8-05-comida-2.jpg` | Comprar comida, quadro 2 |
| V8-05-comida-3 | `v8-05-comida-3.jpg` | Comprar comida, quadro 3 |
| V8-05-colega-1 | `v8-05-colega-1.jpg` | Colega, quadro 1 |
| V8-05-colega-2 | `v8-05-colega-2.jpg` | Colega, quadro 2 |
| V8-05-colega-3 | `v8-05-colega-3.jpg` | Colega, quadro 3 |
| V8-05-negativa-1 | `v8-05-negativa-1.jpg` | Negativa, quadro 1 |
| V8-05-negativa-2 | `v8-05-negativa-2.jpg` | Negativa, quadro 2 |
| V8-05-negativa-3 | `v8-05-negativa-3.jpg` | Negativa, quadro 3 |

### Folhas CAST — sem figura própria no livro

| Id | Destino |
|---|---|
| CAST-lucia | Somente referência de elenco; original arquivado por hash |
| CAST-thiago | Somente referência de elenco; original arquivado por hash |
| CAST-dona-cida | Somente referência de elenco; original arquivado por hash |
| CAST-seu-jorge | Somente referência de elenco; original arquivado por hash |

## Mapa R2 — ids e arquivos finais

| Id | Arquivo em `illustrations/` | Decisão |
|---|---|---|
| OBJ-copo-agua | `objetos/copo.png` | Conservado |
| OBJ-predio-escritorio | `objetos/predio.png` | Conservado |
| OBJ-olho | `objetos/olho.png` | Conservado |
| OBJ-carro-novo | `objetos/carro-novo.png` | Novo, V1-06 |
| OBJ-casa-nova | `objetos/casa-nova.png` | Novo, V1-06 |
| OBJ-porco | `objetos/porco.png` | Novo, V1-06 |
| OBJ-porcos | `objetos/porcos.png` | Novo, V1-06 |
| OBJ-novelo-la | `objetos/la.png` | Conservado |
| OBJ-mao-apontando | `objetos/mao-apontando.png` | Novo, V2-03 |
| OBJ-etiqueta-preco | `objetos/etiqueta-preco.png` | Novo, V2-05 |
| OBJ-doce | `objetos/doce.png` | Conservado |
| OBJ-relogio-12 | `objetos/relogio.png` | Conservado |
| OBJ-banho | `objetos/banho.png` | Conservado |
| OBJ-pneu | `objetos/pneu.png` | Conservado |
| OBJ-cidade | — | Sem uso: a seção trabalha o som, não o significado |
| OBJ-calendario-hoje | — | Sem uso: hoje já está em V0-01; outro calendário seria decorativo |
| OBJ-chuva | — | Sem uso: a chuva já cumpre essa função em V5-03a/b |
| OBJ-xicara | `objetos/xicara.png` | Conservado |
| OBJ-taca | `objetos/taca.png` | Conservado |
| OBJ-polvo | `objetos/polvo.png` | Conservado |
| OBJ-cachorro-adulto | `objetos/cachorro.png` | Conservado |
| OBJ-rato | `objetos/rato.png` | Conservado |
| OBJ-oficina | `objetos/oficina.png` | Conservado |
| OBJ-leite | `objetos/leite.png` | Conservado |
| OBJ-mala | `objetos/mala.png` | Conservado |
| OBJ-arvore | `objetos/arvore.png` | Conservado |
| OBJ-nariz | `objetos/nariz.png` | Conservado |
| OBJ-sal | — | Sem uso: V3-04-pegar-escola já ilustra pegar |
| OBJ-chave | — | Sem uso: V6-04 é um diagrama SVG fora deste manifesto |
| OBJ-cafezinho | `objetos/cafezinho.png` | Conservado |
| OBJ-despertador | — | Sem uso: já faz parte de V3-04-acordar |
| OBJ-tv | `objetos/televisao.png` | Conservado; V7-08 usa a cena R1, sem duplicar o objeto |
| OBJ-presunto | `objetos/presunto.png` | Conservado |
| OBJ-borracha | `objetos/borracha.png` | Conservado |
| OBJ-janela | `objetos/janela.png` | Conservado |
| OBJ-cadeira | `objetos/cadeira.png` | Conservado |
| OBJ-rua | `objetos/rua.png` | Conservado; também usada em largo |
| OBJ-pao | `objetos/pao.png` | Conservado |
| OBJ-ponte | `objetos/ponte.png` | Conservado |

## Verificação executada

- `python3 layout/compose_overlays.py --check`: `fuentes pendientes: 0; objetos conservados: 27; errores: 0`.
- `python3 layout/compose_overlays.py`: `salidas generadas: 75; fuentes pendientes: 0; objetos conservados: 27; errores: 0`.
- Segunda execução completa: mesmas 75 saídas, sem novos originais nem backups duplicados; hashes de `_originals/`, do manifesto e do log permaneceram iguais.
- As 75 saídas foram abertas e validadas com Pillow (formato e integridade). Os R2 novos têm RGBA e transparência real.
- As 93 referências de imagem no manuscrito foram convertidas em memória: todos os arquivos existem e todos os `<img>` têm `alt` não vazio.
- As 28 saídas com overlay passaram pela verificação de overflow. O corpo mínimo é calculado a partir de 8 pt na largura impressa de cada componente.
- Todas as saídas foram incluídas em folhas de contato em `/tmp`; os casos de oclusão encontrados foram corrigidos e reinspecionados em resolução real.
- O teste dummy em `/tmp` cobriu `--check` sem escrita, JPEG q85, PNG alfa, backup único, ausência de placeholder e deduplicação na segunda execução.

## Pendências e próximos passos

- **Nenhuma imagem ou saída ficou pendente.**
- O build final continua deliberadamente pendente para o autor: `python3 layout/compose_pages.py` e `python3 layout/render_pdf.py`, seguidos da inspeção visual do PDF. Esses comandos não foram executados nesta integração.
- A revisão de conteúdo/anatomia das fontes aprovadas pelo Codex não foi refeita como etapa independente; a inspeção desta tarefa cobriu integração, legibilidade dos overlays, caminhos e oclusões.
