# Convenções de Handoff

Como os agentes passam trabalho uns aos outros. Toda a troca de trabalho entre agentes é feita por ficheiros Markdown dentro da pasta da missão, mediada pelo COO.

## Pasta da missão

Cada missão vive em `workspace/missoes/<AAAA-MM-DD>-<slug>/` (ex.: `2026-07-05-lancamento-produto-x/`). Dentro dela:

- `missao.md` — mantido pelo COO. Frontmatter: `estado: em-curso | concluida | cancelada`. Contém a ordem original do CEO, a decomposição em tarefas (responsável + dependências) e a checklist de progresso.
- Entregas dos especialistas — ficheiros numerados (ver abaixo).
- `relatorio-final.md` — opcional, gerado por `/relatorio` no fecho da missão.

## Ficheiros de entrega

Nome: `NN-<de>-para-<para>--<slug>.md` — ex.: `01-hotmart-para-atomicat--estrutura-da-oferta.md`. `NN` é a ordem de criação dentro da missão (01, 02, …).

Cabeçalho YAML obrigatório em toda a entrega:

```yaml
---
missao: 2026-07-05-lancamento-produto-x
de: hotmart                # agente que produziu esta entrega
para: atomicat             # próximo agente, ou "ceo" se for entrega final
tarefa: Estrutura da oferta e do checkout
estado: concluido          # rascunho | concluido | bloqueado
data: 2026-07-05T15:04:00Z # ISO 8601 UTC — momento da CONCLUSÃO da entrega
requer: []                 # caminhos das entregas de que esta depende
proximo_passo: Construir a página de vendas com base nesta estrutura
---
```

## Regras

- `estado: bloqueado` exige uma secção `## Bloqueio` no corpo, a explicar o que falta e de quem. O COO resolve o bloqueio (nova delegação) ou escala ao CEO.
- Os especialistas só escrevem dentro da pasta da missão que lhes foi atribuída.
- Quando um agente cria algo real numa plataforma (ex.: atomicat), a entrega inclui os IDs e URLs (projeto, funil, página, preview) para rastreabilidade.
- `para: ceo` marca uma entrega final — o COO usa-a na síntese ao CEO.
- Um handoff está **pendente** quando existe uma entrega `concluido` cujo `para:` ainda não produziu a entrega seguinte — o `/dashboard` mostra estes casos.
