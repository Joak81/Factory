---
name: afinar
description: Afina o caderno de funções (playbook) de um especialista - regista instruções, regras e dados dados pelo CEO. Usa quando o CEO quer ajustar como um agente trabalha, ou quando cola uma ordem "/afinar" vinda do painel.
---

# /afinar — Afinar um agente

Sintaxe: `/afinar <agente>: [<secção>] <instrução>` (modo direto) · `/afinar <agente>` (modo entrevista).
Agentes válidos: atomicat, hotmart, meta-ads, vturb. Agente em falta ou inválido → pergunta com AskUserQuestion (4 opções).

## Modo direto (com instrução)

1. Lê `playbooks/<agente>.md`.
2. Determina a secção de destino:
   - `[secção]` presente → faz match (ignorando acentos e maiúsculas) com os headings `## ` reais do ficheiro. `[regra avulsa]` → secção `## Regras avulsas` no fim do caderno (cria-a se não existir).
   - Sem `[secção]` → classifica a instrução: dados concretos (IDs, contas, links, produtos) → secção de contas/ativos; "nunca…", "só com aprovação…" → Limites e aprovações; "toda a entrega deve…" → Critérios de qualidade; tarefas recorrentes → Responsabilidades; propósito geral → Missão. Em dúvida, pergunta com AskUserQuestion.
3. Edita o caderno: secção só com placeholder → substitui o comentário `<!-- PREENCHER … -->` pelo conteúdo; secção já com conteúdo → acrescenta um bullet no fim. Reescreve a instrução do CEO de forma clara e curta, **sem inventar factos** — IDs, preços e links só os que o CEO deu.
4. Mostra ao CEO um antes/depois curto (secção tocada + linhas alteradas, máx. ~6 linhas).

## Modo entrevista (sem instrução)

1. Lê o caderno e apresenta o estado (N/5 secções preenchidas).
2. Secção a secção, usa AskUserQuestion para recolher o conteúdo; salta as já preenchidas (a menos que o CEO queira alterá-las). O CEO pode responder "salta" ou parar a meio — grava o que já foi respondido antes de terminar.
3. Escreve as respostas nas secções e mostra o resumo antes/depois.

## Sempre, no fim

- Regista o evento: `"$CLAUDE_PROJECT_DIR"/scripts/log-evento.sh afinacao </dev/null`
- Commit: `playbooks/<agente>.md` + `.company/log/atividade.jsonl`, mensagem `Afinação <agente>: <resumo curto>`.
- Se o estado do caderno mudou, sugere `/dashboard` (o chip «caderno N/5» atualiza).

## Limites

- As afinações vão **só** para `playbooks/`. Se a instrução implicar mudar a identidade, as ferramentas ou o modelo do agente (`.claude/agents/<agente>.md`), NÃO edites: explica ao CEO a diferença (caderno = o que o agente faz; definição = o que o agente é/pode usar) e pede confirmação explícita antes de tocar nesse ficheiro.
- Mantém a estrutura de secções existente; nunca apagues conteúdo anterior sem o CEO pedir.
