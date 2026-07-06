# Roadmap da Fábrica

## Fase 1 — Fundação (implementada)

- Constituição da empresa (`CLAUDE.md`) com o modelo COO + 4 especialistas
- 4 subagentes em `.claude/agents/` (atomicat com acesso real via MCP; hotmart, meta-ads e vturb como consultores)
- Convenção de handoff por ficheiros em `workspace/missoes/` (`docs/convencoes.md`)
- Visibilidade: hooks → `.company/log/atividade.jsonl` + painel `/dashboard`
- Painel gerado deterministicamente por `scripts/gerar-painel.py` (whitelist dos 4 especialistas; eventos de subagentes internos ignorados)
- **Centro de comando** no painel: formulários «Dar ordem» e «Afinar agente» → copiar → colar na conversa
- Skills de operação: `/dashboard`, `/reuniao`, `/lancamento`, `/relatorio`, `/afinar`
- Playbooks por agente (o CEO preenche as funções específicas, à mão ou via `/afinar`)

## Fase 2 — Integrações reais e automação (por construir)

**Meta Ads — o caminho mais curto.** Já existe um conector "Meta Ads" associado à conta claude.ai do CEO, apenas por autorizar. Assim que o CEO o autorizar nas definições de conectores do claude.ai, atualizar o frontmatter de `.claude/agents/meta-ads.md` para incluir as ferramentas `mcp__Meta_Ads__*` e promover o agente de consultor a executor (com regra: gastar orçamento exige aprovação do CEO).

**Hotmart.** A Hotmart tem API oficial (credenciais de developer: client id/secret + basic token). Construir um MCP server simples (ou usar um existente) com: vendas, assinaturas, comissões de afiliados, reembolsos. Guardar credenciais fora do repositório (variáveis de ambiente do ambiente remoto).

**Vturb.** Verificar disponibilidade de API/exportação de métricas do player (retenção, plays, pitch clicks). Se não houver API, o agente continua consultor e as métricas entram por ficheiros exportados para `workspace/`.

**Rotinas agendadas.** Criar uma rotina (trigger cron) diária/semanal que abre uma sessão nova, corre `/reuniao` ou `/relatorio` + `/dashboard` e notifica o CEO (push/email). Exemplo: todos os dias às 9h, resumo do dia anterior.

**Log mais rico.** Ativar hook `PostToolUse` com matcher `Write` para registar no log cada entrega criada (caminho do ficheiro), enriquecendo o painel.

## Fase 3 — Dashboard dedicado (opcional)

Aplicação própria com o Claude Agent SDK (TypeScript): dashboard web em tempo real (WebSocket) com o estado de cada agente, fila de missões e aprovações assíncronas do CEO a partir do telemóvel. O centro de comando (copiar-colar) da Fase 1 é o degrau intermédio; a Fase 3 substitui-o por ações diretas — botões que disparam mesmo os agentes (via API de triggers do Claude Code) sem passar pela conversa. Só se justifica quando o volume de missões ultrapassar o que o painel + sessões do Claude Code resolvem bem.
