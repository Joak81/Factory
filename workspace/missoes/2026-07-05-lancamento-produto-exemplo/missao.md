---
missao: 2026-07-05-lancamento-produto-exemplo
estado: concluida
ordenado-por: ceo
data: 2026-07-05T23:10:00Z
concluida-em: 2026-07-05T23:20:00Z
nota: MISSÃO DE TESTE do sistema — produto fictício; nenhuma ação real nas plataformas. Fica como exemplo vivo do fluxo de handoffs.
---

# Missão: Lançamento do "Método Foco Total" (teste do sistema)

## Ordem do CEO

Testar o pipeline completo da empresa com um produto de exemplo: **"Método Foco Total"** — curso digital de produtividade para empreendedores digitais lusófonos. Preço-alvo: 47 €. Orçamento de teste de campanha: 300 €. **Nada é criado nem publicado de verdade nas plataformas** — a atomicat apenas verifica a ligação (leitura) e especifica.

## Decomposição

| # | Tarefa | Responsável | Depende de | Entrega |
|---|---|---|---|---|
| 1 | Estrutura da oferta (preço, bump, upsell, checkout) | hotmart | — | `01-hotmart-para-atomicat--estrutura-da-oferta.md` |
| 2 | Roteiro da VSL | vturb | — | `02-vturb-para-atomicat--roteiro-vsl.md` |
| 3 | Especificação da página de vendas + funil | atomicat | 1, 2 | `03-atomicat-para-meta-ads--pagina-e-funil.md` |
| 4 | Especificação da campanha Meta (300 €) | meta-ads | 3 | `04-meta-ads-para-ceo--campanha.md` |

## Checklist

- [x] 1 — Oferta (hotmart) — `01-hotmart-para-atomicat--estrutura-da-oferta.md`
- [x] 2 — Roteiro VSL (vturb) — `02-vturb-para-atomicat--roteiro-vsl.md`
- [x] 3 — Página e funil (atomicat) — `03-atomicat-para-meta-ads--pagina-e-funil.md` (MCP verificado em leitura: OK)
- [x] 4 — Campanha (meta-ads) — `04-meta-ads-para-ceo--campanha.md`
- [x] Síntese ao CEO

## Síntese (COO)

Pipeline completo executado com sucesso: Vaga 1 em paralelo (hotmart + vturb), Vaga 2 (atomicat, com verificação real da ligação MCP — só leitura), Vaga 3 (meta-ads). As 4 entregas têm cabeçalhos de handoff válidos (auditoria adversarial: aprovada). Sendo um produto fictício, as decisões pendentes (preços, orçamento, publicação) não se aplicam — a missão fica como exemplo vivo do fluxo da empresa.
