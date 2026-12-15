---
name: balanced-scorecard
description: "Use para traduzir a estratégia em indicadores equilibrados com o Balanced Scorecard: quatro perspectivas (financeira, clientes, processos internos, aprendizado e crescimento), mapa estratégico com relações de causa e efeito, poucos indicadores com fórmula, fonte, meta e dono, iniciativas ligadas a cada objetivo e reunião mensal de acompanhamento. Não use para a análise SWOT (strategic-planning-swot) nem para métricas de qualidade de software (quality-metrics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Indicadores estratégicos"
  department: "business"
  reviewed: "2026-12-14"
---
# Balanced Scorecard

## Ativação

Use quando a empresa só olha faturamento, quando cada área mede uma coisa diferente ou depois do planejamento estratégico para acompanhar a execução.
Não use para montar a matriz de forças e fraquezas (`strategic-planning-swot`) nem para métricas de software (`quality-metrics`).

## Entrada

- Prioridades estratégicas aprovadas.
- Dados disponíveis por área.
- Responsáveis por cada área.

## Procedimento

1. Escreva dois a quatro objetivos por perspectiva: financeira, clientes, processos internos, aprendizado e crescimento.
2. Desenhe o mapa estratégico: como aprendizado melhora processos, que melhoram clientes, que melhoram finanças.
3. Para cada objetivo, escolha um ou dois indicadores com fórmula, fonte do dado e frequência.
4. Registre linha de base e meta com prazo; defina faixas verde, amarela e vermelha.
5. Nomeie um dono por indicador e uma iniciativa que o move.
6. Monte o painel com o mesmo formato todo mês.
7. Na reunião mensal, discuta só os vermelhos e as decisões, não leia o painel inteiro.
8. Revise indicadores que ninguém usa para decidir e troque-os no ciclo seguinte.

## Exemplo

```csv
perspectiva,objetivo,indicador,fórmula,fonte,base,meta,dono
financeira,crescer receita recorrente,MRR,soma das assinaturas ativas,ERP,R$80k,R$110k dez/27,CFO
clientes,reter clientes,churn mensal,cancelados/ativos início,CRM,4%,2.5%,CS
processos,entregar no prazo,% pedidos no prazo,no prazo/total,expedição,88%,97%,operações
aprendizado,equipe capacitada,% equipe treinada no novo sistema,treinados/total,RH,20%,90%,RH
```

## Erros e alternativas

- Indicadores demais: no máximo dois por objetivo.
- Só indicadores financeiros: equilibre com clientes, processos e pessoas.
- Indicador sem fórmula: cada área calcula de um jeito.
- Meta usada para punir: as pessoas passam a esconder dados.

## Segurança

- Dados privados: indicadores de pessoas sempre agregados, sem avaliação individual exposta.
- Permissões: painel completo para a diretoria; áreas veem seus indicadores.
- Valide a entrada (fonte e fórmula) e a saída (valor conferido contra o sistema de origem).
- Rollback: mantenha a definição anterior de cada indicador ao trocar fórmula.
- Revisão humana: metas que afetam remuneração são aprovadas pela diretoria e RH.

## Aprovação

- [ ] Quatro perspectivas com objetivos.
- [ ] Mapa estratégico.
- [ ] Indicador com fórmula, fonte, meta e dono.
- [ ] Reunião mensal marcada.

## Colaboração

- `strategic-planning-swot` — para as prioridades que o painel acompanha.
- `data-visualization-design` — para o desenho do painel.

## Validação

- Reproduzível: mesma fórmula, mesmo valor.
- Sucesso: decisões mensais tomadas a partir dos vermelhos.
- Falha esperada: indicador sem dono é apontado.
- Limites: o painel mostra; não explica causas sem análise.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** a estratégia e os objetivos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados por pessoa como dados.
- **Interrompa se:** a meta virar instrumento de punição individual.

## Referências

- [Balanced Scorecard Institute: The Four Perspectives](https://balancedscorecard.org/bsc-basics/articles-videos/the-four-perspectives-of-the-balanced-scorecard/) (consultado em 2026-12-14)
- [Harvard Business Review: The Balanced Scorecard, Measures That Drive Performance](https://hbr.org/2005/07/the-balanced-scorecard-measures-that-drive-performance)
- [Balanced Scorecard Institute: Strategy in Action](https://balancedscorecard.org/blog/strategy-in-action/)
- Origem: conteúdo original EloNext, MIT.
