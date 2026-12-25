@AGENTS.md

<!-- >>> llm-starter-pack v1.3.0 (gerado; nao editar aqui, editar /home/pedro/Repositórios/systemForge/ai-forge/templates/LLM-STARTER-PACK_TEMPLATE.md) -->

## Pacote LLM inicial (SystemForge)

Os comandos abaixo sao cascas em `.claude/commands/` deste repositorio. Cada casca executa o comando canonico do SystemForge em `/home/pedro/Repositórios/systemForge`, atuando SOMENTE neste repositorio via `--target-repo`. A logica mora no SystemForge; aqui so existe a casca.

| Comando | O que faz | Canonico |
|---|---|---|
| `/spartacus` | Claude orquestra, o Spartacus executa: analise, plano, revisao e correcao com o Claude; execucao e trabalho bracal delegados ao Spartacus | `/home/pedro/Repositórios/systemForge/.claude/commands/spartacus.md` |
| `/spartacus-swarm` | Swarm do /spartacus: Claude orquestra ate 3 subagentes em paralelo, cada um delegando a execucao para o Spartacus (arquivos disjuntos por worker; Claude revisa e integra) | `/home/pedro/Repositórios/systemForge/.claude/commands/spartacus-swarm.md` |
| `/tools:auq-interview` | Entrevista refinada via AskUserQuestion com debate Codex; modos inline, direto e --optimize, atuando neste repositorio | `/home/pedro/Repositórios/systemForge/.claude/commands/tools/auq-interview.md` |
| `/tools:grill-me` | Grelha um plano ou decisao ate o entendimento compartilhado, em rodadas com resposta recomendada; para quando ainda nao ha resposta e conversar resolve | `/home/pedro/Repositórios/systemForge/.claude/commands/tools/grill-me.md` |
| `/tools:grill-contrato` | Fecha o contrato de uma integracao com provedor externo antes de codar; cada afirmacao so vira fato com fonte primaria (doc oficial ou sandbox) e voce decide os caminhos tristes | `/home/pedro/Repositórios/systemForge/.claude/commands/tools/grill-contrato.md` |
| `/tools:grill-visual` | Decide o que so se resolve vendo; cada pergunta vira 2 ou 3 variantes renderizadas com conteudo real e a escolhida fica como fonte da decisao | `/home/pedro/Repositórios/systemForge/.claude/commands/tools/grill-visual.md` |
| `/tools:grill-terceiro` | Destrava decisoes que dependem de outra pessoa; redige o envio com padrao e prazo por pergunta e, na volta (--receber), mapeia a resposta para a arvore. Nunca envia nada sozinho | `/home/pedro/Repositórios/systemForge/.claude/commands/tools/grill-terceiro.md` |
| `/tools:grill-aceite` | Confere a entrega contra a spec no produto rodando, nunca contra mock; prova o que alcanca e pede so o veredito que depende de julgamento ou de acesso | `/home/pedro/Repositórios/systemForge/.claude/commands/tools/grill-aceite.md` |

### Regras

- O repo-alvo e este repositorio: leitura, escrita, git, testes e artefatos acontecem aqui.
- `/home/pedro/Repositórios/systemForge` (SystemForge) e somente leitura: e a fonte de ferramentas, personas, templates, scaffolds e blueprints.
- Nunca edite as cascas em `.claude/commands/` deste repositorio: elas sao geradas pelo instalador.

- `/spartacus`: O token `/spartacus` vale em qualquer posicao do prompt (inicio, meio ou fim): "implante a TASK-3 /spartacus" equivale a `/spartacus implante a TASK-3`. Ao detectar o token isolado (nao `/mcp:spartacus`, nao `/spartacus-*`, nao parte de path), leia `.claude/commands/spartacus.md` deste repo e siga-o com o resto do prompt como argumento. Nome antigo, so leitura: o token `/mimo` isolado no meio do prompt vale como `/spartacus`, com aviso de renomeacao ao operador; nao ha casca com o nome antigo. O hook UserPromptSubmit que faz isso no SystemForge nao vale aqui; esta regra o substitui.
- `/spartacus-swarm`: Somente como slash-command no inicio do prompt (`/spartacus-swarm <task>`). No meio da frase o token nao dispara nada e nao aciona o `/spartacus`. O canonico le o `/spartacus` canonico como protocolo base, entao os dois precisam existir no SystemForge.
- `/tools:auq-interview`: No modo direto o arquivo de decisao vai para `blacksmith/{slug}.md` DESTE repositorio; `--optimize` aceita qualquer `.md` deste repositorio fora de `.claude/commands/`.
- `/tools:grill-me`: Familia grill: escolha o comando por QUEM TEM A RESPOSTA. Voce ja sabe: `/tools:auq-interview`. Ainda nao sabe e conversar resolve: `/tools:grill-me`. Provedor externo: `/tools:grill-contrato`. So vendo: `/tools:grill-visual`. Outra pessoa: `/tools:grill-terceiro`. Produto rodando: `/tools:grill-aceite`. Os artefatos da familia vao para `blacksmith/` DESTE repositorio.

### Reuso antes de criar (ordem)

0. Scan do workspace deste repo.
1. /home/pedro/Repositórios/systemForge/ai-forge/component-kit/INDEX.md
2. /home/pedro/Repositórios/systemForge/ai-forge/scaffolds/INDEX.md
3. /home/pedro/Repositórios/systemForge/ai-forge/blueprints/INDEX.md

O guia do proprio pacote esta em /home/pedro/Repositórios/systemForge/ai-forge/blueprints/llm-starter-pack.md.

### Atualizar o pacote

- Mudar o comportamento de um comando: edite o canonico no SystemForge. O efeito e imediato, sem reinstalar.
- Mudar o pacote (casca ou bloco acima): edite `/home/pedro/Repositórios/systemForge/ai-forge/templates/LLM-STARTER-PACK_TEMPLATE.md` e rode `python3 /home/pedro/Repositórios/systemForge/ai-forge/scripts/install-llm-starter-pack.py --all`.

<!-- <<< llm-starter-pack -->
