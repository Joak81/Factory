---
name: lancamento
description: Pipeline de lançamento de um produto digital - oferta (hotmart) → roteiro de VSL (vturb) → página e funil (atomicat) → campanha (meta-ads). Usa quando o CEO quer lançar ou relançar um produto.
---

# /lancamento <produto> — Pipeline de Lançamento

Executa o pipeline completo de lançamento de um produto digital, coordenando os 4 especialistas.

## Antes de arrancar

Se faltar informação essencial, pergunta ao CEO ANTES de delegar (máximo 3 perguntas): o que é o produto e para quem, preço-alvo (ou pedir proposta à hotmart), orçamento de tráfego, prazos.

## Passos

1. **Cria a missão**: `workspace/missoes/<AAAA-MM-DD>-lancamento-<slug>/missao.md` com frontmatter `estado: em-curso`, a ordem do CEO e a decomposição:

   | # | Tarefa | Responsável | Depende de |
   |---|---|---|---|
   | 1 | Estrutura da oferta (preço, bump, upsell, checkout) | hotmart | — |
   | 2 | Roteiro da VSL | vturb | — |
   | 3 | Página de vendas + funil na Atomicat | atomicat | 1, 2 |
   | 4 | Especificação da campanha Meta | meta-ads | 3 |

2. **Vaga 1 — em paralelo**: delega em **hotmart** (entrega `01-hotmart-para-atomicat--estrutura-da-oferta.md`) e **vturb** (entrega `02-vturb-para-atomicat--roteiro-vsl.md`). No prompt de cada um: pasta da missão, contexto do produto, ficheiro de saída esperado, destinatário.

3. **Vaga 2**: delega em **atomicat** com as duas entregas anteriores como entrada (entrega `03-atomicat-para-meta-ads--pagina-e-funil.md`). Lembra-o: criar em rascunho/preview — **publicar só com autorização do CEO**.

4. **Vaga 3**: delega em **meta-ads** com a entrega da atomicat como entrada (entrega `04-meta-ads-para-ceo--campanha.md`), incluindo o orçamento definido pelo CEO.

5. **Sintetiza ao CEO**: resumo executivo com as 4 entregas, decisões pendentes (preço? publicar página? ativar campanha?) e uma **checklist de go-live**. Atualiza `missao.md`, faz commit (missão + log) e sugere `/dashboard`.

## Regras

- Verifica o cabeçalho de handoff de cada entrega antes de avançar para a vaga seguinte; `estado: bloqueado` → resolve ou escala ao CEO.
- Nada é publicado nem nenhum orçamento é gasto sem aprovação explícita do CEO.
