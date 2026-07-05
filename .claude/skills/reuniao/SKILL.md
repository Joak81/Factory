---
name: reuniao
description: Reunião diária da empresa - resume a atividade recente, o estado das missões e os handoffs pendentes, e pergunta ao CEO as prioridades do dia. Usa quando o CEO pede um briefing, standup ou "o que se passou".
---

# /reuniao — Briefing do Dia

Reunião rápida entre o CEO e o COO sobre o estado da empresa.

## Passos

1. **Delimita o período**: encontra a última linha `"evento":"reuniao"` em `.company/log/atividade.jsonl`; tudo o que veio depois é "desde a última reunião". Se não houver, usa os últimos 7 dias.

2. **Compila o briefing** (curto, executivo, pt-PT):
   - **O que se passou**: agentes que trabalharam e o que entregaram (frontmatter das entregas novas em `workspace/missoes/*/`).
   - **Missões em curso**: cada `missao.md` com `estado: em-curso` — progresso da checklist.
   - **Bloqueios**: entregas com `estado: bloqueado` — o que falta e de quem.
   - **Handoffs pendentes**: entregas `concluido` cujo destinatário ainda não pegou no trabalho.

3. **Regista a reunião** no log: `"$CLAUDE_PROJECT_DIR"/scripts/log-evento.sh reuniao </dev/null`.

4. **Pergunta as prioridades**: termina com no máximo 3 perguntas objetivas ao CEO (ex.: "Desbloqueio a entrega X com a decisão A ou B?", "Qual é a prioridade de hoje: missão Y ou missão Z?"). Usa AskUserQuestion quando as opções forem claras.

## Notas

- Se não houver atividade nem missões, di-lo em 2 linhas e pergunta ao CEO o que quer arrancar.
- Não lances agentes durante a reunião — é um momento de decisão, não de execução.
