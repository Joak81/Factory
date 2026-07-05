---
missao: 2026-07-05-lancamento-produto-exemplo
de: hotmart
para: atomicat
tarefa: Estrutura da oferta, checkout Hotmart e requisitos da página de vendas do "Método Foco Total"
estado: concluido
data: 2026-07-05T23:12:05Z
requer: []
proximo_passo: Especificar a página de vendas e o funil na Atomicat com base nesta estrutura (secções, ordem, CTAs para o checkout Hotmart), integrando o roteiro da VSL da entrega 02.
---

# Estrutura da Oferta — Método Foco Total

> **Nota de método:** o `playbooks/hotmart.md` está por preencher; esta entrega usa o melhor julgamento profissional do especialista. **Missão de teste — nada foi criado na Hotmart**; isto é a especificação para execução futura. Preços são propostas — exigem aprovação explícita do CEO antes de qualquer configuração real.

## 1. Produto principal e preço

- **Produto:** Método Foco Total — curso digital de produtividade para empreendedores digitais lusófonos (vídeo-aulas + materiais na área de membros Hotmart, Club).
- **Preço âncora (definido pelo CEO):** **47 €** (Portugal/EUR).
- **Preço Brasil (proposta):** **R$ 197** — não converter 47 € à taxa de câmbio (~R$ 290) porque perde o patamar psicológico; R$ 197 é o degrau padrão do mercado BR para cursos deste tipo e mantém margem para parcelamento.
- **Justificação dos 47 €:**
  - Patamar de compra por impulso em tráfego frio (decisão sem consulta ao cônjuge/sócio), compatível com o funil VSL → checkout previsto na missão.
  - Ancoragem na página: comparar com o custo de alternativas (mentoria 1:1 a 300+ €/mês, ferramentas soltas) e com o "custo de não focar" (horas perdidas/semana).
  - Deixa espaço claro para bump (~17 €) e upsell (~97 €) sem canibalizar o principal — alvo de ticket médio ≈ 60-65 € por comprador.

## 2. Order bump (no checkout)

- **Nome:** "Kit Foco Imediato" — pack de templates prontos a usar: planeador semanal, matriz de prioridades diária e script de bloqueio de distrações (Notion + PDF imprimível).
- **Preço:** **17 € / R$ 47**.
- **Racional:** complemento de consumo imediato ("usa hoje o que aprendes no curso"), não compete com o curso; ~36% do preço principal, dentro da faixa recomendada (20-40%). Alvo de take rate: 25-35%.
- **Copy do bump (1 caixa, checkbox):** título curto + 2 linhas de benefício + preço riscado (37 €) → 17 €.

## 3. Upsell (1-click, pós-compra)

- **Nome:** "Foco Total PRO — 4 Semanas de Implementação" — programa guiado de 4 semanas (planos de ação semanais + 4 sessões Q&A gravadas/ao vivo + comunidade).
- **Preço:** **97 € / R$ 397** (com downsell opcional em fase 2: mesma oferta sem sessões, 47 € — só especificar se o CEO aprovar).
- **Momento:** página de upsell imediatamente após a confirmação de pagamento, com 1-click purchase da Hotmart (sem reinserir dados). Alvo de take rate: 8-15%.
- **Ângulo:** "aprendeste o método; agora implementa-o com acompanhamento" — velocidade e accountability, não mais conteúdo.

## 4. Checkout Hotmart (especificação)

- **Campos:** nome completo, email (obrigatórios); telefone (recomendado ativar — necessário para recuperação de carrinho por WhatsApp no BR); NIF/CPF conforme país (a Hotmart trata os requisitos fiscais locais).
- **Moedas e pagamento:**
  - **EUR (PT):** cartão de crédito/débito, PayPal, MB Way/Multibanco. Sem parcelamento ou até 3x, a decidir.
  - **BRL (BR):** cartão até **12x** (juros para o comprador), **PIX** (destacar — conversão alta), boleto (aceitar, mas esperar conversão baixa).
  - Ativar deteção automática de país/moeda da Hotmart (preço por moeda definido manualmente: 47 € / R$ 197, não câmbio automático).
- **Garantia:** **15 dias incondicional** — cobre o mínimo legal (14 dias UE; CDC BR 7 dias) e é argumento de venda; selo de garantia visível no checkout e na página.
- **Elementos do checkout:** order bump ativo (secção 2); depoimento curto ou selo de prova social na coluna lateral; cronómetro de escassez só se houver prazo real (não inventar); exit-intent com recuperação por email ativada.
- **Pós-compra:** acesso imediato à área de membros (Hotmart Club); email de acesso automático; página de obrigado = página de upsell (secção 3).

## 5. O que a página de vendas deve comunicar (para a atomicat)

- **Promessa central:** "Recupera o controlo do teu dia em 14 dias: um método simples para empreendedores digitais fazerem o dobro do trabalho importante em metade do tempo — sem apps novas nem rotinas impossíveis."
- **Bullets de benefícios (usar 4-5):**
  1. O sistema de 3 blocos diários que elimina a sensação de "trabalhei o dia todo e não saí do lugar".
  2. Como proteger 2 horas de foco profundo por dia, mesmo com clientes, notificações e família à mistura.
  3. A matriz de decisão que diz exatamente o que fazer primeiro quando tudo parece urgente.
  4. O protocolo anti-distração para redes sociais e email sem cortar radicalmente (feito para quem trabalha online).
  5. Resultados visíveis na primeira semana, com menos de 20 minutos de planeamento por dia.
- **Objeções a responder (na página e/ou FAQ):**
  - "Não tenho tempo para mais um curso" → o método aplica-se em 20 min/dia; consumo do curso em <3 horas.
  - "Já tentei mil métodos de produtividade" → não é força de vontade nem app nova; é um sistema desenhado para o caos de quem trabalha online.
  - "Vai funcionar para o meu caso?" → construído para empreendedores digitais (PT e BR), com exemplos do dia-a-dia deles.
  - "E se não resultar?" → garantia incondicional de 15 dias, reembolso a 1 clique na Hotmart.
  - "Porquê tão barato?" → oferta de entrada de lançamento; ancorar contra mentorias e o custo das horas perdidas.
- **Ordem sugerida da página:** VSL (roteiro na entrega 02) → promessa → bullets → como funciona (3 passos) → prova social (placeholder na fase de teste) → oferta + preço ancorado → garantia → FAQ (objeções) → CTA final. CTA sempre para o checkout Hotmart (URL placeholder até existir produto real).

## Pendências para o CEO (aprovação de preço)

- Confirmar R$ 197 (BR), bump 17 €/R$ 47, upsell 97 €/R$ 397 e parcelamento EUR.
