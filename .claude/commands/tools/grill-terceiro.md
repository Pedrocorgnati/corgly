---
description: "Destrava decisoes que dependem de outra pessoa; redige o envio com padrao e prazo por pergunta e, na volta (--receber), mapeia a resposta para a arvore. Nunca envia nada sozinho (casca do SystemForge)"
argument-hint: "<artefato grill ou lista de perguntas .md> [--para <papel>] [--prazo AAAA-MM-DD] [--canal whatsapp|email] [--receber <arquivo|texto|sem-resposta>]"
model: opus
---
<!-- llm-starter-pack:shim v1.3.0 command=tools:grill-terceiro -->

# /tools:grill-terceiro (casca do pacote LLM inicial)

Este arquivo nao contem a logica do comando. Ele e gerado por `/home/pedro/Repositórios/systemForge/ai-forge/scripts/install-llm-starter-pack.py` a partir de `/home/pedro/Repositórios/systemForge/ai-forge/templates/LLM-STARTER-PACK_TEMPLATE.md`. Nao edite aqui: para mudar o comportamento edite `/home/pedro/Repositórios/systemForge/.claude/commands/tools/grill-terceiro.md`; para mudar esta casca edite `/home/pedro/Repositórios/systemForge/ai-forge/templates/LLM-STARTER-PACK_TEMPLATE.md` e rode o instalador com `--all`.

## Passo 1 — Resolver as raizes

```bash
sf_root="${SYSTEMFORGE_ROOT:-/home/pedro/Repositórios/systemForge}"
canonical="$sf_root/.claude/commands/tools/grill-terceiro.md"
if [ ! -f "$canonical" ]; then
  echo "BLOCKED: canonico ausente em $canonical"
  exit 1
fi
target_repo=""
d="$PWD"
while [ "$d" != "/" ]; do
  if /usr/bin/grep -Fq "llm-starter-pack:shim" "$d/.claude/commands/tools/grill-terceiro.md" 2>/dev/null; then
    target_repo="$d"
    break
  fi
  d="$(dirname "$d")"
done
if [ -z "$target_repo" ]; then
  target_repo="$PWD"
  echo "WARN: casca nao localizada acima de $PWD; usando o cwd"
fi
if [ "$target_repo" = "$sf_root" ]; then
  echo "INFO: chamado no proprio SystemForge; o canonico atua no root"
  target_repo=""
fi
echo "target_repo=$target_repo"
echo "sf_root=$sf_root"
echo "canonical=$canonical"
```

Se `target_repo` ficar vazio, o chamador esta no proprio SystemForge e o canonico segue sem `--target-repo`.

## Passo 2 — Executar o canonico

Leia `$canonical` por inteiro (Read com o path absoluto impresso no Passo 1) e execute-o como se o operador tivesse digitado `/tools:grill-terceiro $ARGUMENTS --target-repo <target_repo>`. Se `$ARGUMENTS` ja contem `--target-repo`, nao acrescente outro: o explicito vence.

Regras do Modo repo-alvo que passam a valer:

- Toda atuacao (leitura de task, escrita, git, testes, saidas e artefatos) acontece somente dentro de `<target_repo>`.
- O SystemForge (`sf_root`) e fonte somente-leitura de ferramentas: helpers `_lib`, personas `ai-forge/MCP/agents`, templates, scaffolds, blueprints e rules, por path absoluto `$sf_root/...`.
- Path relativo de ferramenta (`.claude/commands/_lib/`, `ai-forge/`) resolve contra `sf_root`; path de artefato da task resolve contra o repo-alvo.
- `--target-repo` explicito em `$ARGUMENTS` vence o resolvido pela casca.
- Nunca escrever no `sf_root`, exceto telemetria e run-dir que o proprio canonico declara.

O contrato completo esta na secao `Modo repo-alvo (--target-repo)` do canonico.

Argumentos recebidos: $ARGUMENTS
