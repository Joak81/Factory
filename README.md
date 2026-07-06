# Fábrica — a tua empresa de agentes IA

Uma "empresa" composta por agentes de IA que corre dentro do Claude Code. Tu és o **CEO**: dás objetivos e aprovas decisões. A sessão principal do Claude Code é o teu **COO**: recebe as ordens, divide o trabalho pelos especialistas, acompanha o progresso e reporta-te os resultados.

## A equipa

| Agente | Especialidade | Fase 1 |
|---|---|---|
| **atomicat** | Páginas, funis e quizzes na Atomicat | ✅ Ações reais (MCP oficial ligado) |
| **hotmart** | Produto, oferta, checkout, afiliados, vendas | Consultor (especificações e planos) |
| **meta-ads** | Campanhas Facebook/Instagram | Consultor (specs de campanha) |
| **vturb** | VSLs, roteiros, player de vídeo | Consultor (roteiros e configuração) |

As funções detalhadas de cada agente estão em `playbooks/<nome>.md` — **preenche-as tu**, nas secções marcadas com `<!-- PREENCHER -->`. Os agentes leem o seu caderno antes de cada tarefa.

## Como dar ordens

Escreve em linguagem natural na sessão do Claude Code (web, telemóvel ou terminal), como falarias com um diretor de operações:

> "Quero lançar o Produto X: oferta, página, VSL e campanha. Orçamento de teste: 500 €."

O COO cria a missão em `workspace/missoes/`, delega nos especialistas (em paralelo quando possível) e devolve-te um resumo executivo com as entregas.

Também podes pedir trabalho a um agente específico:

> "@hotmart desenha a estrutura da oferta do Produto X com um order bump."

## Centro de comando

O painel (`/dashboard`) inclui um **centro de comando** com dois formulários:

- **Dar ordem** — escolhe o tipo (missão livre, lançamento, reunião, relatório), preenche os campos e o painel gera o texto da ordem.
- **Afinar agente** — escolhe o agente e a secção do caderno, escreve a instrução e o painel gera o comando `/afinar` correspondente. Vês também que secções do caderno de cada agente já estão preenchidas (chip «caderno N/5»).

Em ambos: carrega em **«Copiar»** e cola o texto nesta conversa — o COO arranca de imediato. (O painel é um Artifact só de leitura, por segurança não consegue falar diretamente com os agentes; a conversa é o canal de comando.)

## Comandos

| Comando | O que faz |
|---|---|
| `/dashboard` | Regenera e mostra o painel: estado de cada agente, missões, atividade recente |
| `/reuniao` | Briefing do dia: o que se passou, pendentes, prioridades |
| `/lancamento <produto>` | Pipeline completo de lançamento (oferta → VSL → página → campanha) |
| `/relatorio [missão]` | Relatório executivo de uma missão ou período |
| `/afinar <agente>` | Regista as tuas instruções no caderno de funções do agente (sem instrução: entrevista guiada) |

## Visibilidade

- **Ao vivo**: durante uma missão vês na própria sessão os subagentes a trabalhar (progresso nativo do Claude Code).
- **Painel**: `/dashboard` corre `scripts/gerar-painel.py`, que gera `.company/painel.html` com o estado de cada agente (a trabalhar / disponível / inativo), últimas entregas, chip «caderno N/5», centro de comando, missões e feed de atividade.
- **Registo**: cada arranque/fim de agente fica em `.company/log/atividade.jsonl` (versionado em git — o histórico sobrevive entre sessões).

## Como está montado

```
CLAUDE.md            → constituição da empresa (papéis, fluxo de missão, regras)
.claude/agents/      → os 4 especialistas (subagentes)
.claude/skills/      → os comandos da empresa
.claude/settings.json→ hooks que registam a atividade dos agentes
scripts/             → registo de atividade (hooks) e gerador do painel
docs/convencoes.md   → como os agentes passam trabalho entre si (handoffs)
docs/roadmap.md      → Fase 2 (APIs reais, rotinas agendadas) e Fase 3
playbooks/           → cadernos de funções (tu preenches, ou via /afinar)
workspace/missoes/   → uma pasta por missão, com as entregas dos agentes
.company/            → log de atividade + painel gerado
```

## Próximos passos (Fase 2 — ver docs/roadmap.md)

1. **Meta Ads real**: autoriza o conector "Meta Ads" nas definições de conectores do claude.ai — o agente meta-ads passa de consultor a executor.
2. **Hotmart real**: API oficial da Hotmart via MCP (precisa de credenciais de developer).
3. **Rotinas**: relatório diário automático com notificação.
