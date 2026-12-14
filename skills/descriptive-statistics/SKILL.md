---
name: descriptive-statistics
description: "Use para resumir dados com estatística descritiva correta: média, mediana e moda conforme a distribuição, desvio padrão e intervalo interquartil, percentis, proporções com denominador explícito, taxa de crescimento e média ponderada quando os grupos têm tamanhos diferentes, sempre com contagem de casos e unidade. Não use para testar se uma diferença é real (hypothesis-testing) nem para explorar uma base nova sem pergunta (exploratory-data-analysis)."
license: MIT
metadata:
  version: "6.0.0"
  specialty: "Dados · Estatística descritiva"
  department: "data"
  reviewed: "2026-12-14"
---
# Estatística descritiva

## Ativação

Use ao montar um relatório com médias, percentuais e variações, quando dois números parecem contraditórios ou quando alguém pergunta qual é o valor típico.
Não use para teste de significância (`hypothesis-testing`) nem para exploração inicial da base (`exploratory-data-analysis`).

## Entrada

- Base e pergunta.
- Unidade de medida e período.
- Grupos a comparar.

## Procedimento

1. Informe sempre o número de casos (n) e a unidade.
2. Escolha a medida central: mediana quando a distribuição é assimétrica (renda, ticket), média quando é simétrica.
3. Mostre dispersão: desvio padrão para simétricas, intervalo interquartil para assimétricas.
4. Use percentis (p90, p95) para tempos e valores extremos.
5. Escreva proporções com numerador e denominador (37 de 120 = 30,8%).
6. Use média ponderada ao juntar grupos de tamanhos diferentes.
7. Calcule variação percentual com base clara e diferencie pontos percentuais de por cento.
8. Arredonde só no fim e mantenha as casas decimais coerentes.

## Exemplo

```python
import pandas as pd
t = pd.Series([38, 41, 45, 47, 52, 55, 61, 240])  # tickets em R$
print(len(t), t.mean().round(1), t.median(), (t.quantile(.75) - t.quantile(.25)))
# média 72.4 puxada por 240; mediana 49.5 representa melhor o típico
lojas = pd.DataFrame({"loja": ["A", "B"], "conv": [0.05, 0.02], "visitas": [1000, 9000]})
print((lojas.conv * lojas.visitas).sum() / lojas.visitas.sum())  # 0.023, não 0.035
# 12% -> 15%: +3 pontos percentuais = +25% relativo
```

## Erros e alternativas

- Média de médias de grupos diferentes: use ponderada.
- Percentual sem denominador: o leitor não sabe a base.
- Confundir pontos percentuais com por cento: escreva os dois.
- Média de dados muito assimétricos: mostre a mediana.

## Segurança

- Dados privados: estatísticas de grupos pequenos podem identificar pessoas; não publique células com poucos casos.
- Permissões: dados individuais só para quem calcula; publique agregados.
- Valide a entrada (n e unidade) e a saída (soma dos grupos igual ao total).
- Rollback: script versionado; números corrigidos com nota de errata.

## Aprovação

- [ ] n informado.
- [ ] Medida central adequada.
- [ ] Dispersão junto.
- [ ] Proporções com denominador.

## Colaboração

- `exploratory-data-analysis` — para ver a distribuição antes de resumir.
- `spreadsheet-report` — para apresentar os números em planilha.

## Validação

- Reproduzível: mesmo dado, mesmos números.
- Sucesso: leitor entende o valor típico e a variação.
- Falha esperada: média de médias é apontada.
- Limites: descrever não é inferir; diferenças podem ser acaso.

## Referências

- [NIST/SEMATECH e-Handbook: Quantitative Techniques](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35.htm) (consultado em 2026-12-14)
- [Python: statistics module](https://docs.python.org/3/library/statistics.html)
- [pandas: DataFrame.describe](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html)
- Origem: conteúdo original EloNext, MIT.
