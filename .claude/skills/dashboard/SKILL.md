---
name: dashboard
description: Regenera o painel da empresa (painel.html) a partir do log de atividade, das missões e dos playbooks, e publica-o para o CEO. Usa quando o CEO pede o painel, o estado dos agentes ou "como está a empresa".
---

# /dashboard — Painel da Empresa

Gera o painel visual do estado da Fábrica e publica-o ao CEO.

## Passos

1. Corre `python3 "$CLAUDE_PROJECT_DIR"/scripts/gerar-painel.py`. O script lê o log, as missões e os playbooks, escreve `.company/painel.html` e regista sozinho o evento `painel_gerado` no log.
2. Se o script falhar, mostra o erro ao CEO e corrige o **script** — nunca escrevas o HTML à mão: o painel é determinístico por desenho.
3. Publica `.company/painel.html` como Artifact (mesmo URL de sempre, se já existir nesta conta), usando como resumo a frase que o script imprime no stdout.

## O que o painel mostra

- **Equipa**: 5 cartões (COO + 4 especialistas) com estado (a trabalhar / disponível / inativo), última tarefa, última entrega e o chip «caderno N/5» (preenchimento do playbook).
- **Centro de comando**: formulários «Dar ordem» e «Afinar agente» que geram o texto para o CEO copiar e colar na conversa.
- **Missões** (estado + progresso), **handoffs pendentes** e **atividade recente** (últimos 20 eventos).

## Notas

- Se o log não existir ainda, o painel gera na mesma com todos os agentes "inativo".
- O gerador só conta como especialistas os 4 agentes da empresa — eventos de subagentes internos do Claude Code são ignorados.
