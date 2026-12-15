---
name: time-series-forecasting
description: "Use para prever demanda, vendas ou volume ao longo do tempo: série com frequência regular e lacunas tratadas, tendência e sazonalidade vistas na decomposição, referência simples (ingênuo sazonal), suavização exponencial (Holt-Winters, ETS) da statsmodels, validação em janela que respeita o tempo, erro medido (MAE, MAPE) contra a referência e previsão com intervalo. Não use para armazenar séries no banco (time-series-data) nem para regressão entre variáveis sem tempo (regression-analysis)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Previsão"
  department: "data"
  reviewed: "2026-12-14"
---
# Previsão de séries temporais

## Ativação

Use para planejar estoque, equipe ou orçamento dos próximos meses, ou quando a previsão atual erra muito e ninguém sabe quanto.
Não use para modelagem de séries no banco (`time-series-data`) nem para relações entre variáveis (`regression-analysis`).

## Entrada

- Série histórica com datas.
- Horizonte e frequência da previsão.
- Eventos conhecidos (feriados, promoções).

## Procedimento

1. Monte a série com frequência regular e trate lacunas com regra registrada.
2. Visualize e decomponha em tendência, sazonalidade e resíduo.
3. Defina a referência simples: repetir o valor do mesmo período anterior (ingênuo sazonal).
4. Ajuste um modelo (suavização exponencial Holt-Winters, ETS ou ARIMA).
5. Valide em janelas no tempo: treine no passado e teste no período seguinte, nunca embaralhando datas.
6. Compare o erro (MAE, MAPE) do modelo com o da referência; só use o modelo se for melhor.
7. Gere a previsão com intervalo e explique o que ela não considera.
8. Acompanhe o erro real todo mês e reajuste quando piorar.

## Exemplo

```python
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing
s = pd.read_csv("vendas_mensais.csv", parse_dates=["mes"], index_col="mes")["vendas"].asfreq("MS")
treino, teste = s[:-12], s[-12:]
ingenuo = s.shift(12)[-12:]
m = ExponentialSmoothing(treino, trend="add", seasonal="add", seasonal_periods=12).fit()
prev = m.forecast(12)
mae = lambda p: (teste - p).abs().mean()
print("MAE modelo", round(mae(prev)), "MAE ingênuo", round(mae(ingenuo)))
```

## Erros e alternativas

- Validar embaralhando datas: o modelo vê o futuro; respeite o tempo.
- Não comparar com a referência simples: o modelo pode ser pior.
- Previsão sem intervalo: comunica certeza falsa.
- Ignorar mudanças estruturais (pandemia, nova loja): marque e trate.

## Segurança

- Dados privados: séries agregadas; sem dados de clientes individuais.
- Permissões: modelo e previsões publicados por quem valida.
- Valide a entrada (frequência e lacunas) e a saída (erro fora da amostra contra a referência).
- Rollback: mantenha a previsão anterior e volte a ela se o novo modelo errar mais.

## Aprovação

- [ ] Série regular.
- [ ] Referência simples.
- [ ] Validação temporal.
- [ ] Previsão com intervalo.

## Colaboração

- `time-series-data` — para a origem dos dados no banco.
- `descriptive-statistics` — para medidas de erro.

## Validação

- Reproduzível: mesma série e parâmetros, mesma previsão.
- Sucesso: erro menor que a referência e acompanhado.
- Falha esperada: validação com datas embaralhadas é apontada.
- Limites: eventos novos não estão no histórico.

## Capacidades e verificação

- **Com terminal:** valide com TimeSeriesSplit e compare com a referência simples.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** a série e o horizonte.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a validação embaralhar as datas.

## Referências

- [statsmodels: Time Series analysis (tsa)](https://www.statsmodels.org/stable/tsa.html) (consultado em 2026-12-14)
- [statsmodels: ExponentialSmoothing](https://www.statsmodels.org/stable/generated/statsmodels.tsa.holtwinters.ExponentialSmoothing.html)
- [scikit-learn: TimeSeriesSplit](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html)
- Origem: conteúdo original EloNext, MIT.
