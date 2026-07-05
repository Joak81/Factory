---
missao: 2026-07-05-lancamento-produto-exemplo
estado: em-curso
ordenado-por: ceo
data: 2026-07-05T23:10:00Z
nota: MISSÃO DE TESTE do sistema — produto fictício; nenhuma ação real nas plataformas.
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

- [ ] 1 — Oferta (hotmart)
- [ ] 2 — Roteiro VSL (vturb)
- [ ] 3 — Página e funil (atomicat)
- [ ] 4 — Campanha (meta-ads)
- [ ] Síntese ao CEO
