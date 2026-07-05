---
name: dashboard
description: Regenera o painel da empresa (painel.html) a partir do log de atividade e do estado do workspace, e publica-o para o CEO. Usa quando o CEO pede o painel, o estado dos agentes ou "como está a empresa".
---

# /dashboard — Painel da Empresa

Gera o painel visual do estado da Fábrica e publica-o ao CEO.

## Passos

1. **Lê os dados:**
   - `.company/log/atividade.jsonl` — últimos ~200 eventos (usa `tail -n 200`).
   - Frontmatter de todos os `.md` em `workspace/missoes/*/` (missões e entregas).

2. **Calcula o estado de cada agente** (atomicat, hotmart, meta-ads, vturb):
   - Último evento no log é `agente_iniciado` sem `agente_terminado` posterior → **a trabalhar** (verde pulsante).
   - Último evento é `agente_terminado` → **disponível** (azul), com "última atividade" = timestamp.
   - Sem eventos no log → **inativo** (cinzento).
   - O COO (sessão principal) aparece sempre como **ativo** quando o painel é gerado.

3. **Escreve `.company/painel.html`** — HTML completamente autónomo:
   - CSS inline, **dados embebidos na geração, zero pedidos externos** (sem fetch, sem CDNs).
   - Tema claro e escuro (`prefers-color-scheme`).
   - Rótulos em pt-PT.

4. **Conteúdo do painel:**
   - Cabeçalho: "Fábrica — Painel da Empresa" + data/hora de geração (UTC).
   - **5 cartões** (COO + 4 especialistas): ponto de estado colorido, nome, especialidade, última tarefa (da entrega mais recente com `de: <agente>`), última entrega (nome do ficheiro + estado), timestamp da última atividade.
   - **Missões**: tabela com slug, estado, entregas concluídas/total.
   - **Handoffs pendentes**: entregas `estado: concluido` cujo `para:` ainda não produziu a entrega seguinte (destinatário ≠ ceo).
   - **Feed de atividade**: últimos 20 eventos do log, mais recente primeiro ("15:04 — atomicat terminou trabalho").

5. **Publica** o ficheiro ao CEO como Artifact (ou envia o ficheiro renderizado), com uma frase de resumo (ex.: "2 agentes trabalharam hoje; 1 handoff pendente").

## Notas

- Se o log não existir ainda, gera o painel na mesma com todos os agentes "inativo" e diz ao CEO que o registo começa na próxima sessão.
- Regista a geração no log: `"$CLAUDE_PROJECT_DIR"/scripts/log-evento.sh painel_gerado </dev/null`.
