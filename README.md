# Solar PV Proposal Skill

> Monta propostas comerciais de usina fotovoltaica comparando usina própria e energia por assinatura, com cálculo em código e deck .pptx de 11 slides.

**Energia · Propostas · Solar** · Open source por [Movimento.ai](https://www.movimento.ai)

*English:* Builds commercial proposals for on-site solar PV vs. community solar subscription, with code-based sizing/payback and an 11-slide .pptx deck.

## O que faz

- Dimensionamento (kWp), investimento, economia e payback com reajuste (`scripts/calc_solar.py`)
- Comparativo usina própria x assinatura x opcional de baterias
- Regra [CONFIRMAR] em todo número que depende de hipótese
- Estrutura de deck com premissas, riscos, escopo excluído e próximos passos

## Como usar

Este repositório é uma **Agent Skill** (formato `SKILL.md`), pronta para o Claude e outros agentes compatíveis.

1. Baixe o repositório como `.zip` (ou `git clone`).
2. No Claude, adicione a pasta como skill (Configurações → Capabilities → Skills), ou copie para `~/.claude/skills/` no Claude Code.
3. Peça a tarefa em linguagem natural; a skill é acionada pela descrição no `SKILL.md`.

Os scripts também rodam isoladamente; veja o `SKILL.md` para comandos e dependências.

## Arquivos

- `SKILL.md`
- `references/briefing_exemplo.json`
- `references/premissas_exemplo.json`
- `scripts/calc_solar.py`

## Privacidade

Todos os exemplos, parâmetros e nomes deste repositório são fictícios ou foram anonimizados. Nenhum dado de cliente está incluído.

## Sobre a Movimento.ai

A [Movimento.ai](https://www.movimento.ai) é uma consultoria de estratégia e implementação de IA: assessment, governança, agentes, skills e treinamento. Quer adaptar este material para a sua operação? [Agende uma conversa](https://calendly.com/eniomoraes/30min).

Veja todos os projetos abertos em [movimento-ai-open-skills](https://github.com/emconsulting-ai/movimento-ai-open-skills).

## Licença

[MIT](LICENSE) © 2026 Movimento.ai
