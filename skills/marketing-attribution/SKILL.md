---
name: marketing-attribution
description: "Use para saber quanto custa conquistar cada cliente e qual canal (channel) traz retorno (return): custo de aquisição (acquisition cost, CAC) com todos os custos, valor do cliente no tempo (LTV, lifetime value) com margem, modelo (model) de atribuição (attribution) escolhido e explicado, comparação entre modelos, testes incrementais (incremental) quando possível e decisão de orçamento com faixas de incerteza. Não use para configurar eventos (ga4-analytics) nem para marcar links (utm-campaign-tracking)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Métricas de marketing"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Atribuição e custo por cliente

## Ativação

Use para saber quanto custa conquistar cada cliente, para decidir qual canal de marketing traz mais retorno ou ao escolher modelo de atribuição e calcular customer acquisition cost.
Não use para configurar eventos (`ga4-analytics`) nem para links UTM (`utm-campaign-tracking`).

## Entrada

- Gastos por canal no período (mídia, ferramentas, equipe).
- Novos clientes e receita por período.
- Margem e retenção dos clientes.

## Procedimento

1. Some todos os custos de aquisição por canal: mídia, ferramentas, agência e equipe.
2. Calcule o CAC (custo de aquisição) = custos do período / novos clientes do período.
3. Calcule o LTV (lifetime value) com margem, não com receita bruta, e com retenção observada.
4. Compare LTV/CAC e o tempo para recuperar o CAC por canal.
5. Escolha e documente o modelo (model) de atribuição (attribution) usado e suas limitações.
6. Compare modelos (último clique, baseado em dados) para ver quais canais mudam muito.
7. Sempre que possível, rode teste incremental (incremental): pausar um canal numa região ou grupo de controle.
8. Decida o orçamento com faixas de incerteza e revise a cada mês.

## Exemplo

```markdown
Canal        | Custo total | Novos clientes | CAC    | LTV (margem) | LTV/CAC
-------------|-------------|----------------|--------|--------------|--------
Busca paga   | R$ 12.000   | 300            | R$ 40  | R$ 180       | 4,5
Redes pagas  | R$ 9.000    | 150            | R$ 60  | R$ 150       | 2,5
Teste incremental redes (região sul pausada 3 semanas): queda de 6% nas vendas
```

## Erros e alternativas

- CAC só com mídia: subestima o custo; inclua equipe e ferramentas.
- LTV com receita bruta: superestima; use margem.
- Último clique como verdade: subvaloriza canais de descoberta; compare modelos.
- Decisão com uma semana de dados: ruído; use períodos maiores.

## Segurança

- Dados privados: análises com dados agregados; nada de dados pessoais em planilhas compartilhadas.
- Permissões: dados financeiros só para quem decide orçamento.
- Valide a entrada (custos e clientes do mesmo período) e a saída (soma por canal igual ao total).
- Rollback: mudanças de orçamento graduais, revertidas se o resultado piorar.
- Revisão humana: cortes ou aumentos grandes de orçamento decididos pela liderança.

## Aprovação

- [ ] Custos completos.
- [ ] LTV com margem.
- [ ] Modelo documentado.
- [ ] Teste incremental quando possível.

## Colaboração

- `utm-campaign-tracking` — para a origem dos clientes.
- `ga4-analytics` — para os relatórios de atribuição.

## Validação

- Reproduzível: mesma planilha, mesmo período, mesmos números.
- Sucesso: orçamento move para canais com retorno comprovado.
- Falha esperada: CAC sem custos de equipe é apontado.
- Limites: atribuição é estimativa, não verdade.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** os canais e os custos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** a decisão usar só uma semana de dados.

## Referências

- [Google Analytics Help: Select attribution settings](https://support.google.com/analytics/answer/10597962?hl=en) (consultado em 2026-12-14)
- [Google Analytics Help: How to attribute credit for key events](https://support.google.com/analytics/answer/12958241)
- [Google Analytics Help: Key event attribution models report](https://support.google.com/analytics/answer/10596865?hl=en)
- Origem: conteúdo original EloNext, MIT.
