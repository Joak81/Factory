---
missao: 2026-07-05-lancamento-produto-exemplo
de: meta-ads
para: ceo
tarefa: Especificação da campanha Meta de teste (300 €) para o Método Foco Total — estrutura, públicos, copy, criativos, medição e calendário de otimização
estado: concluido
data: 2026-07-05T23:16:44Z
requer: [workspace/missoes/2026-07-05-lancamento-produto-exemplo/03-atomicat-para-meta-ads--pagina-e-funil.md]
proximo_passo: Aprovar (ou ajustar) o orçamento de 300 € / 30 €·dia e as pendências da secção 9; só depois da tua aprovação explícita a campanha é montada no Gestor de Anúncios (Fase 2), em conjunto com a construção das páginas (entrega 03) e do produto Hotmart (entrega 01).
---

# Campanha Meta de Teste — Método Foco Total (300 €)

> **Nota de método:** o `playbooks/meta-ads.md` está por preencher (missão, contas/ativos, critérios e limites) — esta entrega usa o melhor julgamento profissional do especialista. **MISSÃO DE TESTE: nada foi criado na Meta**; nesta fase não tenho acesso à Meta Marketing API. Isto é uma especificação pronta a executar no Gestor de Anúncios. **A execução — e qualquer gasto — exige a tua aprovação explícita.**

## 1. Parâmetros gerais

| Parâmetro | Valor |
|---|---|
| Objetivo | **Vendas** (OUTCOME_SALES), otimização para **Compra** (Purchase) |
| Orçamento | **300 € total — 30 €/dia × 10 dias** (ABO: orçamento ao nível do conjunto, para controlar o teste; sem CBO/Advantage budget nesta fase) |
| Destino | VSL Atomicat (URLs placeholder da entrega 03: `/foco-total-a` e `/foco-total-b`) |
| Posicionamentos | Advantage+ (automáticos); esperar ~90% mobile — criativos 9:16 e 4:5 primeiro |
| Atribuição | 7 dias clique / 1 dia visualização |
| Contingência de otimização | Com CTA visível só aos 09:20 da VSL, o volume de `InitiateCheckout`/`Purchase` será baixo no arranque (entrega 03, secção F). Se ao **dia 4** houver <5 compras acumuladas, mudar a otimização dos conjuntos para **InitiateCheckout** (não usar ViewContent — dispara no load e não qualifica). |

**Racional do objetivo:** mesmo com pouco sinal, Vendas/Purchase entrega tráfego mais qualificado do que Tráfego/ViewContent; a leitura da qualidade nos primeiros dias faz-se pela retenção do vídeo (Vturb) e pelo custo por InitiateCheckout, não pelo ROAS.

## 2. Estrutura

```
Campanha: [TESTE] MFT-VSL-Vendas (Vendas · ABO · pixel único)
├── Conjunto 1: BR-Amplo-GanchoA  → /foco-total-a   11 €/dia
├── Conjunto 2: BR-Amplo-GanchoB  → /foco-total-b   11 €/dia
└── Conjunto 3: PT-Amplo-GanchoA  → /foco-total-a    8 €/dia
Cada conjunto: 3 anúncios (Copy A/B/C × criativos da secção 5)
```

O teste A/B do gancho (entrega 02/03) faz-se nos conjuntos 1 vs 2 (mesmo público BR, URLs A/B, 50/50). O BR leva mais orçamento por ter CPMs mais baixos e mais volume (aprendizagem mais rápida); PT corre só o gancho A e herda o vencedor na fase de escala.

## 3. Públicos (segmentação)

| Conjunto | Geo | Idade | Segmentação |
|---|---|---|---|
| 1 e 2 (BR) | Brasil | 25-55 | **Advantage+ / amplo** com sinal de interesses: empreendedorismo, marketing digital, negócios online, Hotmart, produtividade. Idioma: português. |
| 3 (PT) | Portugal | 25-55 | Igual ao BR; se o público estimado ficar <500k, alargar a amplo puro (só geo+idade+idioma). |

- Amplo-com-sinal em vez de interesses fechados: com 300 € não há orçamento para testar públicos E ganchos E criativos — fixamos o público (amplo, que a Meta hoje resolve bem) e testamos gancho + criativo.
- **Exclusões:** compradores (público personalizado do evento Purchase, 180 dias) em todos os conjuntos, assim que existir.
- **Retargeting:** fora deste teste (sem audiências acumuladas ainda). Preparar públicos personalizados desde o dia 1 para a fase 2: visitantes VSL 7/14 dias, ViewContent sem InitiateCheckout, envolvimento IG/FB 30 dias.
- Sem segmentações que violem políticas Meta (nada de atributos sensíveis; anúncios sem claims de rendimento).

## 4. Copy dos anúncios — 3 variações

CTA do botão em todas: **"Saiba mais"** (menos fricção do que "Comprar" para tráfego frio a caminho de uma VSL). Idioma "você" neutro PT/BR (entrega 02). Sem promessas de faturamento — compliance Meta.

**Copy A — Curiosidade/mecanismo (alinha com gancho A):**
- *Texto principal:* "Se você trabalha 10 horas por dia e sente que não sai do lugar, o problema não é disciplina. Existe um erro silencioso que 9 em cada 10 empreendedores digitais cometem antes das 10 da manhã — e cada interrupção custa ~23 minutos de foco. Neste vídeo gratuito, mostro o método de 3 passos para recuperar até 4 horas produtivas por dia. Sem apps novas, sem acordar às 5h."
- *Título:* "O erro que rouba 4 horas do seu dia" · *Descrição:* "Método de 3 passos — vídeo gratuito"

**Copy B — Promessa direta (alinha com gancho B):**
- *Texto principal:* "Trabalhar mais horas não é a resposta. O Método Foco Total mostra como fazer o trabalho que realmente importa em blocos de foco profundo — com um protocolo diário de 10 minutos. Resultados visíveis na primeira semana, com menos de 20 minutos de planeamento por dia. Assista ao vídeo e veja os 3 pilares: Blindagem, Prioridade Única e Ritmo."
- *Título:* "Recupere 4 horas produtivas por dia" · *Descrição:* "Assista ao vídeo gratuito"

**Copy C — Identificação/dor (modo apaga-fogos):**
- *Texto principal:* "47 separadores abertos. Mensagens de clientes às 23h. Domingo a 'pôr a vida em dia'. Se este é o seu normal, você não precisa de mais uma lista de tarefas — precisa de um sistema que proteja a sua atenção. É isso que o Método Foco Total ensina a empreendedores digitais em Portugal e no Brasil. Veja o vídeo e descubra por onde começar hoje."
- *Título:* "Ocupado o dia todo, produtivo nunca?" · *Descrição:* "O sistema anti-caos para quem vende online"

## 5. Briefs de criativos (3)

| # | Formato | Brief |
|---|---|---|
| C1 | **Vídeo UGC/talking-head, 20-30s**, 9:16 (+ corte 4:5) | Apresentador fala à câmara, estilo cru (telemóvel). Hook nos 3 primeiros segundos = 1.ª frase da Copy A. Estrutura: erro silencioso → "23 minutos por interrupção" → "método de 3 passos, vídeo no link". Legendas embutidas (som desligado). Sem música alta, sem promessas de dinheiro. |
| C2 | **Imagem estática**, 4:5 e 1:1 | Screen-life/desktop caótico (dezenas de separadores, notificações) com faixa de texto grande: "Trabalhou o dia todo. Saiu do lugar?" + selo pequeno "Método de 3 passos — vídeo gratuito". Texto <20% da área. Estilo nativo de feed, não "banner". |
| C3 | **Vídeo B-roll com voz-off/legenda, 15-20s**, 9:16 | Montagem: relógio a correr, notificações a chegar, café frio → corte para pessoa a fechar o portátil calmamente + bloco de foco no calendário. Texto no ecrã segue a Copy C. Fecho: "Método Foco Total — assista ao vídeo". |

Distribuição: cada conjunto recebe 3 anúncios — C1+CopyA, C2+CopyC, C3+CopyB (criativo e copy do mesmo ângulo juntos, para leitura limpa do ângulo vencedor). Produção dos criativos: a atribuir pelo COO (não existe agente de criativos definido — assinalo como pendência).

## 6. Medição (pixel, CAPI, eventos, UTMs)

- **Pixel:** ID por definir (playbook "Contas e ativos" vazio — pendência). Instalado no head das páginas Atomicat via `update_page_settings` (entrega 03, secção F). **Domínio verificado** no Business Manager antes de lançar.
- **CAPI:** `Purchase` chega **server-side pela integração nativa Hotmart↔Meta** (configura o agente hotmart na fase 2), com deduplicação por `event_id`. Sem CAPI próprio nesta fase — a integração Hotmart cobre o evento crítico.
- **Eventos:** `PageView` + `ViewContent` (load da VSL) · `InitiateCheckout` (clique CTA, só possível ≥09:20) · `Purchase` (Hotmart, server-side). Complemento fora do pixel: retenção Vturb aos 00:30 / 02:30 / 09:20 — é a métrica de decisão do teste de gancho.
- **UTMs (nos URLs de destino dos anúncios, com parâmetros dinâmicos):**
  `utm_source=meta&utm_medium=paid&utm_campaign={{campaign.name}}&utm_term={{adset.name}}&utm_content={{ad.name}}&sck={{ad.id}}`
  A página Atomicat propaga utm_*/sck para o checkout Hotmart (já previsto na entrega 03) — fecha o ciclo anúncio→venda nos relatórios Hotmart.
- **Nomenclatura:** `MFT-[GEO]-[Gancho]` nos conjuntos; `MFT-[Copy]-[Criativo]` nos anúncios (ex.: `MFT-A-C1`) — os UTMs herdam nomes legíveis.

## 7. KPIs-alvo do teste

| Métrica | Alvo | Nota |
|---|---|---|
| CTR (link) | ≥ 1,0% | <0,8% ao dia 3 = criativo cortado |
| CPM | BR ≤ ~10 € · PT ≤ ~15 € | referência; avaliar tendência, não valor absoluto |
| Retenção Vturb 00:30 | ≥ 50% dos plays | decide gancho A vs B |
| Custo por InitiateCheckout | ≤ 10 € | proxy de qualidade a meio do funil |
| CPA (Purchase) | ≤ 35 € | viável com ticket médio ≈ 60-65 € (entrega 01) |
| ROAS do teste | ≥ 1,0 (breakeven) | 300 € é orçamento de aprendizagem; decisão de escala com ROAS ≥ 1,5 |

## 8. Calendário de otimização (10 dias)

| Dia | Ação |
|---|---|
| D0 | Checklist pré-lançamento: pixel a disparar nos 3 eventos (Test Events), domínio verificado, UTMs a chegar ao checkout, integração Hotmart↔Meta ativa, páginas A/B publicadas. **Não lançar sem tudo verde.** |
| D1-D2 | Aprendizagem — **não mexer**. Verificar apenas entrega de eventos e comentários nos anúncios (moderar). |
| D3 | Corte de anúncios: CTR <0,8% ou CPM anómalo persistente. Nunca cortar mais de 1 anúncio por conjunto por dia. |
| D4 | Checkpoint de otimização: se <5 compras acumuladas, mudar conjuntos para InitiateCheckout (secção 1). |
| D5 | **Decisão do gancho** (conjuntos 1 vs 2): retenção 00:30/02:30 + custo por IC. Perdedor pausado; orçamento realocado ao vencedor (BR passa a 22 €/dia num conjunto). |
| D7 | Rever PT (conjunto 3): manter se custo por IC ≤ 1,5× o do BR; senão pausar e concentrar no BR até ao fim do teste. |
| D10 | Fim do teste. Relatório: gasto, CPM/CTR/retenção/IC/CPA/ROAS por conjunto e anúncio + recomendação go/no-go de escala ao CEO. |

Regras permanentes: alterações máx. 1×/dia e fora de madrugada; nunca editar conjunto vencedor em aprendizagem (duplicar para escalar); qualquer aumento além dos 300 € aprovados = nova aprovação do CEO.

## 9. Pendências (aprovação e inputs do CEO/COO)

1. **Aprovação do orçamento: 300 € total / 30 €·dia / 10 dias** — nada é executado sem isto.
2. Contas e ativos Meta: ad account, Business Manager, página de Facebook, conta Instagram, pixel ID, domínio a verificar (playbook vazio).
3. URLs reais: páginas Atomicat A/B + obrigado (entrega 03) e checkout Hotmart (entrega 01).
4. Produção dos 3 criativos (C1-C3) — atribuir responsável.
5. Confirmação da integração Hotmart↔Meta (evento Purchase server-side).
