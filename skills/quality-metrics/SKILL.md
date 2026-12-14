---
name: quality-metrics
description: "Use para medir se a qualidade do software está melhorando sem criar metas que distorcem: poucas métricas ligadas a decisões, defeitos escapados para produção por versão, taxa de falha de mudança (change failure rate) e tempo de recuperação das métricas DORA, saúde da suíte (tempo, instabilidade), tendência em vez de número isolado, painel (dashboard) com dono e revisão mensal, e nenhuma meta individual por pessoa. Não use para métricas de serviço e SLO (reliability-engineering) nem para monitorar automações (workflow-monitoring)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · métricas de qualidade"
  department: "quality"
  reviewed: "2026-12-14"
---
# Métricas de qualidade de software

## Ativação

Use para saber como medir se a qualidade do software está melhorando, ao montar painel de qualidade para a equipe ou quando uma métrica virou meta e passou a ser manipulada.
Não use para SLI e SLO de serviços (`reliability-engineering`) nem para execuções de automações (`workflow-monitoring`).

## Entrada

- Perguntas que a equipe quer responder e decisões que dependem delas.
- Fontes: chamados, deploys, CI, incidentes.

## Procedimento

1. Comece pelas perguntas: o que a equipe decide com cada métrica; métrica sem decisão sai.
2. Meça defeitos escapados: bugs achados em produção por versão, por severidade.
3. Use as métricas DORA de estabilidade: taxa de falha de mudança (change failure) e tempo para recuperar.
4. Meça a saúde da suíte: tempo de execução, testes instáveis por semana, tempo para corrigir build vermelho.
5. Mostre tendência ao longo do tempo, não número isolado.
6. Monte um painel (dashboard) com dono, fonte de cada número e data de atualização.
7. Revise mensalmente com a equipe e registre decisões tomadas.
8. Não transforme métrica em meta individual; números de pessoas distorcem o comportamento.

## Exemplo

```sql
-- Taxa de falha de mudança por mês: deploys que causaram incidente ou rollback
SELECT date_trunc('month', d.concluido_em) AS mes,
       count(*) AS deploys,
       count(*) FILTER (WHERE d.gerou_incidente OR d.revertido) AS com_falha,
       round(100.0 * count(*) FILTER (WHERE d.gerou_incidente OR d.revertido) / count(*), 1)
         AS taxa_falha_mudanca_pct
FROM deploys d
WHERE d.ambiente = 'producao'
GROUP BY 1
ORDER BY 1;
```

## Erros e alternativas

- Número sobe e ninguém age: métrica sem decisão associada.
- Equipe esconde bugs: meta de defeitos por pessoa.
- Painel desatualizado: sem dono nem fonte.
- Conclusão errada com um mês ruim: olhe a tendência.

## Segurança

- Dados privados: painel sem dados de clientes e sem ranking de pessoas.
- Permissões: leitura para a equipe; só o dono altera fórmulas.
- Valide a entrada (fontes e definições escritas) e a saída (número conferido por amostra).
- Rollback: definições versionadas; mudança de fórmula registrada no painel.

## Aprovação

- [ ] Perguntas e decisões definidas.
- [ ] Defeitos escapados medidos.
- [ ] Painel com dono e fonte.
- [ ] Revisão mensal registrada.

## Colaboração

- `reliability-engineering` — para métricas de serviço.
- `technical-debt-management` — para priorizar o que as métricas mostram.

## Validação

- Reproduzível: mesma fonte e definição dão o mesmo número.
- Sucesso: decisão tomada a partir da tendência.
- Falha esperada: métrica sem decisão é removida.
- Limites: métricas não medem tudo; ouça a equipe e os usuários.

## Capacidades e verificação

- **Com terminal:** calcule as métricas a partir da fonte registrada.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** as métricas e as decisões.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados por pessoa como dados.
- **Interrompa se:** a métrica virar meta individual de defeitos.

## Referências

- [DORA: DORA metrics, the four keys](https://dora.dev/guides/dora-metrics-four-keys/) (consultado em 2026-12-14)
- [DORA: History of DORA metrics](https://dora.dev/insights/dora-metrics-history/)
- [Martin Fowler: Testing guide](https://martinfowler.com/testing/)
- Origem: conteúdo original EloNext, MIT.
