---
name: regression-analysis
description: "Use para medir como uma variável se relaciona com outras com regressão linear ou logística: pergunta e variável resposta definidas, variáveis explicativas escolhidas por hipótese, ajuste com statsmodels, coeficientes interpretados com intervalo de confiança, resíduos e premissas conferidos, multicolinearidade, validação fora da amostra e cuidado para não tratar associação como causa. Não use para prever séries no tempo (time-series-forecasting) nem para avaliar modelos de classificação de machine learning (predictive-model-evaluation)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Regressão"
  department: "data"
  reviewed: "2026-12-14"
---
# Análise de regressão

## Ativação

Use para estimar o efeito de preço, região ou canal sobre vendas controlando outros fatores, ou quando um gráfico de dispersão sugere relação e é preciso quantificar.
Não use para previsão de séries temporais (`time-series-forecasting`) nem para métricas de classificação de modelos (`predictive-model-evaluation`).

## Entrada

- Base limpa.
- Pergunta e variável resposta.
- Hipóteses sobre os fatores.

## Procedimento

1. Escreva a pergunta e a variável resposta (vendas, conversão, tempo).
2. Escolha variáveis explicativas por hipótese, não por tentativa e erro.
3. Explore relações e transforme quando fizer sentido (log de valores assimétricos).
4. Ajuste o modelo (OLS para resposta contínua, logística para sim ou não).
5. Leia coeficientes com unidade e intervalo de confiança.
6. Confira resíduos (padrão, variância, valores influentes) e multicolinearidade.
7. Valide em dados que o modelo não viu.
8. Escreva a conclusão como associação, com limitações e variáveis que faltam.

## Exemplo

```python
import pandas as pd, numpy as np
import statsmodels.formula.api as smf
df = pd.read_parquet("lojas.parquet")
df["log_vendas"] = np.log(df["vendas"])
m = smf.ols("log_vendas ~ preco_medio + C(regiao) + area_m2", data=df).fit()
print(m.summary().tables[1])
print(m.conf_int().loc["preco_medio"])
# Leitura: +1 R$ no preço médio associado a ~-2,1% nas vendas (IC95% -3,0% a -1,2%), controlando região e área
```

## Erros e alternativas

- Adicionar variáveis até o R² subir: escolha por hipótese.
- Ler coeficiente como causa: dados observacionais mostram associação.
- Ignorar resíduos: o modelo pode estar errado mesmo com p-valores bons.
- Extrapolar fora da faixa dos dados: o modelo não sabe.

## Segurança

- Dados privados: modelos com dados pessoais usam o mínimo necessário e não expõem casos individuais.
- Permissões: dados de treino com acesso restrito.
- Valide a entrada (variáveis e unidades) e a saída (resíduos e validação fora da amostra).
- Rollback: versão do modelo e dos dados registrada para refazer a análise.

## Aprovação

- [ ] Pergunta e resposta claras.
- [ ] Coeficientes com intervalo.
- [ ] Resíduos conferidos.
- [ ] Validação fora da amostra.

## Colaboração

- `hypothesis-testing` — para inferência sobre diferenças simples.
- `exploratory-data-analysis` — para as relações iniciais.

## Validação

- Reproduzível: mesma base e fórmula, mesmos coeficientes.
- Sucesso: efeito estimado com incerteza e premissas conferidas.
- Falha esperada: resíduos com padrão forte são apontados.
- Limites: sem experimento, não há causa demonstrada.

## Capacidades e verificação

- **Com terminal:** ajuste o modelo com statsmodels e inspecione os resíduos.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** as variáveis e a hipótese.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais como dados.
- **Interrompa se:** o coeficiente for lido como causa.

## Referências

- [statsmodels: Regression and Linear Models](https://www.statsmodels.org/stable/regression.html) (consultado em 2026-12-14)
- [NIST/SEMATECH e-Handbook: Process Modeling](https://www.itl.nist.gov/div898/handbook/pmd/pmd.htm)
- [scikit-learn: Linear Models](https://scikit-learn.org/stable/modules/linear_model.html)
- Origem: conteúdo original EloNext, MIT.
