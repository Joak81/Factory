---
missao: 2026-07-05-lancamento-produto-exemplo
de: atomicat
para: meta-ads
tarefa: Especificação da página de VSL e do funil na Atomicat (Método Foco Total) + verificação de ligação ao MCP
estado: concluido
data: 2026-07-05T23:14:20Z
requer: [workspace/missoes/2026-07-05-lancamento-produto-exemplo/01-hotmart-para-atomicat--estrutura-da-oferta.md, workspace/missoes/2026-07-05-lancamento-produto-exemplo/02-vturb-para-atomicat--roteiro-vsl.md]
proximo_passo: Especificar a campanha Meta de 300 € com base nas secções C (variantes A/B) e F (URLs, pixel, eventos e UTMs) desta entrega; usar os URLs placeholder até o CEO autorizar a construção e a publicação das páginas reais.
---

# Página de VSL + Funil na Atomicat — Método Foco Total

> **Nota de método:** o `playbooks/atomicat.md` está por preencher — esta entrega usa o melhor julgamento profissional do especialista. **MISSÃO DE TESTE: nada foi criado, alterado ou publicado na Atomicat**; a parte A foi apenas leitura e o resto é especificação para execução mediante autorização do CEO.

## A. Verificação de ligação ao MCP (só leitura) — OK

Chamada única a `atomicat_account_summary` em 2026-07-05T23:14:20Z, com sucesso (`success: true`):

- **1 site**: "teste153349" (id `hgnjyLK144LA6btqmahd`), domínio primário `www.mindopen.life`.
- **22 páginas** (13 publicadas — páginas de produção de outros produtos; **não tocar** nesta missão).
- **0 funis, 0 projetos, 0 vídeos, 0 quizzes, 0 leads** na conta.

Conclusão: o MCP da Atomicat está ligado e operacional. Implicações: (1) não existe ainda projeto/funil para este produto — tudo será criado de raiz na fase 2; (2) o site existente tem páginas ativas de outros produtos, pelo que recomendo **site/projeto dedicado** para o Método Foco Total (ver C).

## B. Estrutura da página de VSL

Página única, mobile-first, sem menu de navegação nem links externos (só CTA → checkout). Idioma "você" neutro PT/BR (entrega 02). Regra central da 02: **todo o conteúdo de oferta fica escondido até aos 09:20 do vídeo** — só S1 (e o rodapé legal) são visíveis desde o início.

| # | Secção | Conteúdo | Visibilidade |
|---|---|---|---|
| S1 | **Hero** | Headline curta ("O método de 3 passos para recuperar 4 horas produtivas por dia") + player Vturb 16:9 (embed HTML) + faixa de prova social leve (ex.: "Junte-se a centenas de empreendedores PT e BR") | Sempre |
| S2 | **Promessa + bullets** | Promessa central e 4-5 bullets da entrega 01 (secção 5) | Delay 09:20 |
| S3 | **Como funciona** | Os 3 pilares (Blindagem, Prioridade Única, Ritmo) em 3 cartões, coerentes com o mecanismo da VSL | Delay 09:20 |
| S4 | **Prova social** | 2-3 depoimentos placeholder (mín. 1 PT + 1 BR), coerentes com os mini-casos da secção 4 da VSL; sem claims de faturamento (compliance Meta) | Delay 09:20 |
| S5 | **Oferta + CTA** | Entregáveis (4-5 itens), ancoragem ("podia custar 197 €") → **47 € / R$ 197**, referência ao bónus "Kit de Templates de Foco"; botão CTA "Quero o Método Foco Total" → checkout Hotmart | Delay 09:20 |
| S6 | **Garantia** | Selo + texto: 15 dias incondicional, reembolso a 1 clique na Hotmart | Delay 09:20 |
| S7 | **FAQ** | 5 perguntas = as 5 objeções da entrega 01 (tempo, "já tentei tudo", "funciona para mim?", garantia, "porquê tão barato?") | Delay 09:20 |
| S8 | **CTA final** | Repetição do preço + botão CTA; rodapé legal (privacidade, termos, disclaimer de resultados — obrigatório para anúncios Meta) — rodapé sempre visível | Delay 09:20 (exceto rodapé) |

**Mecanismo do delay:** as secções S2-S8 vivem num contentor com classe CSS identificável (ex.: `.oferta-delay`), revelado pelo recurso de **delay sincronizado com o vídeo da Vturb** (aparece quando o espectador atinge 09:20; persiste depois de exibido, incl. resume playback). **Não** usar o delay por tempo de página da Atomicat (`update_page_delay`) como mecanismo principal — só como fallback (~560 s) se a sincronização Vturb não estiver disponível.

**Player Vturb:** autoplay em mute com overlay, smart progress, sem seek, legendas embutidas — tudo conforme a tabela de especificação da entrega 02; o embed real é fornecido pelo vturb na fase 2.

## C. Funil

```
Anúncio Meta → [Atomicat] /foco-total (VSL, S1-S8)
            → [Hotmart] checkout (47 € / R$ 197 + order bump 17 € / R$ 47)
            → [Hotmart] upsell 1-click (97 € / R$ 397) — "página de obrigado = upsell" (entrega 01)
            → [Atomicat] /foco-total/obrigado (confirmação + instruções de acesso ao Hotmart Club)
```

- **Na Atomicat:** 2 páginas — VSL e obrigado/acesso — ligadas num funil próprio (`create_funnel` "Método Foco Total — VSL"). O checkout e o upsell 1-click são alojados na Hotmart (entrega 01); construir a página de upsell na Atomicat fica como opção de fase 2, a decidir pelo CEO.
- **Site/projeto:** criar projeto "Método Foco Total" e, idealmente, site dedicado (subdomínio próprio, ex.: `focototal.<domínio-a-definir>`), para não misturar com as 13 páginas publicadas de produção do site existente. Decisão de domínio pendente do CEO.
- **Variante A/B do gancho (entrega 02):** duplicar a página VSL → `/foco-total-a` e `/foco-total-b` (mesma página, vídeo com gancho A vs. B). O meta-ads divide o tráfego ao nível do ad set.

## D. Template / abordagem de builder recomendada

- **Abordagem:** página de builder nova (`create_builder_page`), partindo de um template de VSL do catálogo (`list_builder_templates` → `clone_template`) se existir um adequado; caso contrário, montar as 8 secções de raiz com `insert_section` + catálogo de componentes (`get_builder_catalog`). Não clonar páginas existentes do site de produção.
- **Estilo:** definir estilos globais uma vez (`update_page_global_styles`): fundo escuro ou neutro na dobra do vídeo (foco no player), 1 cor de destaque única para CTAs, tipografia de sistema/leve — página tem de carregar rápido em 4G (tráfego Meta é ~90% mobile).
- **Definições:** `update_page_seo` (título, descrição, og:image para partilhas) e `update_page_settings` (lang pt, scripts de tracking — ver F).

## E. Plano de construção passo-a-passo (fase 2 — só com autorização do CEO)

1. `create_project` "Método Foco Total" + decisão de domínio/site com o CEO (`create_site` se dedicado).
2. `list_builder_templates` → escolher template de VSL → `clone_template` ou `create_builder_page`.
3. Montar S1-S8 (secção B) com `insert_section`/`insert_nodes`; contentor `.oferta-delay` para S2-S8.
4. Inserir embed do player Vturb (fornecido pelo vturb) em S1 e configurar o delay sincronizado aos 09:20.
5. `update_page_global_styles`, `update_page_seo`, `update_page_settings` (pixel Meta + lang).
6. Criar página `/foco-total/obrigado` (simples: confirmação + acesso Hotmart Club).
7. `create_funnel` ligando VSL → checkout Hotmart (URL real da entrega 01, quando existir) → obrigado.
8. `duplicate_page` para a variante B do gancho; trocar o vídeo.
9. `preview_page` de tudo → enviar previews ao CEO para aprovação.
10. **Só após autorização explícita do CEO:** `publish_page`. (Backup antes de qualquer edição futura a páginas publicadas.)
11. Entregar ao meta-ads os URLs finais, IDs (projeto, funil, páginas) e confirmação dos eventos de tracking.

## F. O que o meta-ads precisa de saber já

- **URLs placeholder** (até à fase 2): `https://<dominio-a-definir>/foco-total-a`, `.../foco-total-b`, `.../foco-total/obrigado`. Checkout: URL Hotmart placeholder da entrega 01.
- **Pixel e eventos:** pixel Meta no head da página VSL (via `update_page_settings`). Eventos: `PageView` + `ViewContent` no load da VSL; `InitiateCheckout` no clique do CTA (S5/S8); `Purchase` **não** dispara na Atomicat — vem da integração Hotmart↔Meta (server-side), a configurar pelo hotmart na fase 2.
- **UTMs:** a página deve propagar os parâmetros de query (utm_* / src / sck) para o link de checkout Hotmart — prever isso nos botões CTA. Convenção sugerida: `utm_source=meta&utm_campaign=<campanha>&utm_content=<criativo>`.
- **Implicação do delay de CTA:** `InitiateCheckout` só é possível a partir dos ~09:20 de vídeo — esperar poucos eventos de checkout por visita e otimizar entregas iniciais para `ViewContent`/retenção, não para compra, nos primeiros dias.
- **Teste A/B:** 2 URLs (gancho A: curiosidade/mecanismo — melhor hipótese para tráfego frio; gancho B: promessa/prova) com divisão 50/50 ao nível do ad set; métrica de decisão: retenção aos 30 s / 02:30 + CPA.
- **Compliance:** página sem claims de rendimento verificáveis, disclaimer de resultados no rodapé, garantia 15 dias visível — alinhado com as políticas de anúncios Meta.

## Pendências (para o COO/CEO)

1. Autorizar a fase 2 (construção real) e decidir o domínio/site dedicado.
2. URLs reais de checkout/upsell Hotmart (dependem da criação do produto — entrega 01).
3. Embed real do player Vturb + vídeos gravados (gancho A e B) — entrega 02.
