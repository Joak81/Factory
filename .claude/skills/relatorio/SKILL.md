---
name: relatorio
description: Relatório executivo para o CEO - compila entregas, decisões e atividade de uma missão ou de um período. Usa quando o CEO pede um relatório, balanço ou fecho de missão.
---

# /relatorio [missão|período] — Relatório Executivo

Compila um relatório executivo sobre uma missão específica ou um período (ex.: "esta semana").

## Passos

1. **Define o âmbito**: o argumento é um slug de missão em `workspace/missoes/` ou um período. Sem argumento → a missão em curso mais recente.

2. **Recolhe:**
   - `missao.md` (ordem original, checklist) e todas as entregas da(s) missão(ões), com os seus estados.
   - Eventos do log no intervalo (quem trabalhou, quando).
   - Se a missão envolveu a atomicat com ações reais: IDs/URLs criados (das entregas).

3. **Escreve o relatório** em `workspace/missoes/<missao>/relatorio-final.md` com cabeçalho de handoff (`de: coo`, `para: ceo`, `tarefa: Relatório executivo`, `estado: concluido`) e corpo:
   - **Resumo** (3-5 linhas): o que foi pedido, o que foi entregue.
   - **Entregas**: tabela ficheiro → agente → estado → destaque de 1 linha.
   - **Decisões pendentes do CEO**: lista objetiva (aprovar preço, publicar página, ativar campanha…).
   - **Riscos/bloqueios** e **próximos passos** recomendados.

4. **Fecho de missão** (se aplicável): se tudo estiver entregue e o CEO confirmar, atualiza `missao.md` para `estado: concluida`.

5. **Apresenta o resumo ao CEO** na conversa (não o obrigues a abrir o ficheiro), faz commit (relatório + log) e sugere `/dashboard`.
