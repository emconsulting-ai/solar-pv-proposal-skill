---
name: "solar-pv-proposal"
description: "Gera proposta de usina fotovoltaica (própria vs energia por assinatura) para clientes empresariais em PPT (.pptx), a partir do briefing e das premissas padrão, marcando [CONFIRMAR] nos números a validar."
---

# Proposta de usina fotovoltaica: própria vs energia por assinatura (PPT)

Use quando receber um briefing de cliente, as premissas padrão da sua empresa e o modelo de proposta, e for pedido para montar a proposta de usina fotovoltaica com a energia por assinatura como alternativa, entregue como apresentação .pptx.

## Entradas
1. Briefing do cliente: consumo (kWh/mês), contrato (cativo, demanda contratada), tarifa média, telhado, dores, prazo de decisão.
2. Premissas padrão da empresa (exemplo em `references/premissas_exemplo.json`): produtividade (kWh/kWp/dia), perdas, custo EPC (R$/Wp), reajuste anual, desconto da assinatura, prazo de obra, garantias, validade, itens obrigatórios.
3. Modelo de proposta: 8 seções (Resumo executivo, Diagnóstico, Solução técnica, Cenários comparados, Cronograma, Premissas e riscos, Escopo excluído, Próximos passos).

Leia os três antes de qualquer coisa. Se faltar algum, peça.

## Passo 1: perguntar antes de montar (no máximo 5, em uma única rodada)
Use AskUserQuestion com opções e uma recomendada:
- **Perdas:** aplicadas sobre a produtividade informada ou ela já é líquida? (Recomendado: aplicar sobre a produtividade.)
- **Meta de compensação:** 100% do consumo (recomendado), menos, ou maximizar o telhado.
- **Pico de demanda e queda de energia:** usina conectada não gera das 18h às 21h e desliga com a rede. Opções: adendo opcional de baterias (recomendado quando o briefing cita multa de ultrapassagem ou queda), só sinalizar como risco, ou baterias no cenário principal.
- **Economia da assinatura:** desconto só sobre a parcela de energia (recomendado) ou sobre a tarifa inteira.
- Quinta pergunta só se houver outra lacuna que mude o resultado.

## Passo 2: calcular (em código, não de cabeça)

Use `scripts/calc_solar.py` (gera o `calc.json`). As fórmulas:
- Geração líquida por kWp/mês = produtividade × (1 − perdas) × 30.
- kWp = consumo mensal ÷ geração líquida por kWp/mês, arredondado para cima.
- Geração estimada = kWp × geração líquida por kWp/mês.
- Investimento = kWp × 1000 × custo EPC (R$/Wp).
- Parcela compensável da tarifa: o briefing traz só a tarifa média; assuma 80% e marque [CONFIRMAR].
- Economia mensal da usina = geração × tarifa × parcela compensável.
- Economia mensal da assinatura = consumo × tarifa × parcela compensável × desconto.
- Payback simples = investimento ÷ (economia mensal × 12). Payback com reajuste: some a economia anual crescendo pelo reajuste até cobrir o investimento (interpole dentro do ano).
- Acumulado em 25 anos: some as economias anuais com o reajuste; diga que não inclui degradação, O&M nem troca de inversor.
- Área ocupada: módulos de referência de 550 Wp, ~2,6 m² cada, para checar se cabe no telhado.
- Nunca invente custo de bateria: "A cotar [CONFIRMAR]".
- Datas: calcule o prazo do cliente (data de emissão + prazo do briefing) e a validade (data de emissão + validade das premissas). Hoje vem da data da conversa.
- Salve os resultados em um calc.json para alimentar o deck.

## Passo 3: montar o PPT
Consulte a skill pptx (pptxgenjs) depois de ter os números. Arquivo: `Proposta_Usina_Fotovoltaica_<Cliente>.pptx`, 16:9 largo (13,33 × 7,5 pol).

**Estrutura (11 slides, uma mensagem por slide):** 1 Capa · 2 Resumo executivo · 3 Diagnóstico · 4 Solução técnica · 5 Cenários comparados (tabela) · 6 Economia acumulada (gráfico) · 7 Cronograma · 8 Premissas · 9 Riscos · 10 Escopo excluído · 11 Próximos passos. Premissas e riscos podem ir em um slide só se couber em 14 pt.

**Regras de conteúdo:**
- Título curto (34 pt) e, logo abaixo, uma frase-conclusão com o número (18 pt). Essa frase é a primeira frase da seção.
- Cenários comparados: tabela com Usina própria, Energia por assinatura e coluna "Opcional: baterias (BESS)". Linhas: investimento, economia mensal, payback, economia em 25 anos, reduz o pico, mantém operação em queda.
- Riscos mínimos: pico sem geração, queda de energia, regulatório (compensação no mercado cativo, tarifação do fio), laudo estrutural do telhado, prazo de homologação, condições da assinatura.
- Cronograma: use o prazo de obra das premissas; datas intermediárias [CONFIRMAR]; bloco com emissão, decisão desejada e validade.
- Próximos passos: validar [CONFIRMAR], reunir 12 faturas e curva de carga, visita técnica, apresentação à diretoria, decisão dentro da validade.
- Sempre incluir premissas, riscos, escopo excluído e próximos passos.

**Regra do [CONFIRMAR]:** marque em todo número que depende de hipótese ou premissa a validar. Legenda no slide de Resumo: números sem marcação vêm direto do briefing ou das premissas padrão; se os dados forem fictícios, diga isso.

**Visual:** deck estruturado com tema (navy 0B1F33, âmbar F5A623, teal 1F7A8C, cinza-azulado 5B7083, fundo claro EEF3F7), Cambria nos títulos e Calibri no corpo, capa escura e conteúdo claro, cards e ícones em círculos como motivo único, gráfico nativo, notas do orador em cada slide. Sem linhas sob títulos e sem barras decorativas. No pptxgenjs, `lineDash` do gráfico é uma palavra só para todas as séries (não use array).

## Passo 4: conferir
1. Extraia o texto dos slides e confira os [CONFIRMAR].
2. Converter para PDF e imagens e olhar todos os slides: texto cortado, sobreposição (principalmente tabela × rodapé) e títulos alinhados à esquerda.
3. Reconferir os números do deck contra o calc.json.

## Fechamento
Entregue o .pptx e responda com uma linha. Liste, em até 3 pontos, o que mais precisa de validação (normalmente: parcela compensável da tarifa, custo EPC na escala do projeto, regras regulatórias).