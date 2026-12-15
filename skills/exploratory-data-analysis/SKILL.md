---
name: exploratory-data-analysis
description: "Use para conhecer uma base antes de concluir qualquer coisa, com análise exploratória (EDA): pergunta de negócio escrita, formato e período da base, distribuição de cada variável em histograma e boxplot, valores extremos, relações entre pares em gráfico de dispersão, cortes por grupo, achados anotados como hipóteses e não como conclusões. Não use para testar estatisticamente uma hipótese (hypothesis-testing) nem para desenhar o gráfico final de apresentação (data-visualization-design)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Análise exploratória"
  department: "data"
  reviewed: "2026-12-14"
---
# Análise exploratória de dados

## Ativação

Use ao receber uma base nova, antes de montar modelo ou relatório, ou quando um número do painel parece estranho e ninguém sabe por quê.
Não use para teste de hipótese formal (`hypothesis-testing`) nem para o gráfico final de apresentação (`data-visualization-design`).

## Entrada

- Base limpa e dicionário de dados.
- Pergunta de negócio.
- Período e unidade de cada linha.

## Procedimento

1. Escreva a pergunta e o que cada linha representa (pedido, cliente, dia).
2. Confira formato, período coberto e lacunas de datas.
3. Para cada variável numérica, veja resumo (mínimo, quartis, máximo) e histograma.
4. Para categóricas, conte frequências e junte categorias raras com regra.
5. Procure valores extremos com boxplot e confira alguns na fonte.
6. Veja relações entre pares com dispersão e correlação, lembrando que correlação não é causa.
7. Corte por grupos relevantes (região, canal, mês) e compare.
8. Anote achados como hipóteses com o gráfico que as sustenta e o que precisa ser testado.

## Exemplo

```python
import pandas as pd
df = pd.read_parquet("vendas_limpa.parquet")
print(df.shape, df["data"].min(), df["data"].max())
print(df.describe(percentiles=[.25, .5, .75, .95]).T)
print(df["canal"].value_counts(normalize=True).round(3))
mensal = df.set_index("data").resample("MS")["valor"].sum()
print(mensal.pct_change().round(3).tail(6))
print(df.groupby("canal")["valor"].median())
# Hipótese H1: ticket mediano do app é maior que o do site -> testar em hypothesis-testing
```

## Erros e alternativas

- Olhar só a média: veja a distribuição e a mediana.
- Concluir causa a partir de correlação: registre como hipótese.
- Ignorar lacunas de datas: um mês vazio parece queda de vendas.
- Explorar sem pergunta: o trabalho não termina; escreva a pergunta antes.

## Segurança

- Dados privados: análise em dados agregados ou pseudonimizados; nada de dados pessoais em gráficos compartilhados.
- Permissões: notebook em ambiente com acesso restrito à base.
- Valide a entrada (período e unidade de linha) e a saída (cada achado com gráfico e número).
- Rollback: notebook versionado; achados revisados quando a base muda.

## Aprovação

- [ ] Pergunta escrita.
- [ ] Distribuições vistas.
- [ ] Extremos conferidos na fonte.
- [ ] Achados como hipóteses.

## Colaboração

- `data-cleaning-pandas` — para a base limpa de partida.
- `data-visualization-design` — para os gráficos finais.

## Validação

- Reproduzível: notebook roda do início ao fim na mesma base.
- Sucesso: hipóteses claras para testar ou decidir.
- Falha esperada: lacuna de datas é detectada.
- Limites: exploração não prova nada; use testes para confirmar.

## Capacidades e verificação

- **Com terminal:** rode a análise com pandas nos dados reais e guarde a saída.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** os dados e a pergunta escrita.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais como dados.
- **Interrompa se:** a análise não tiver pergunta.

## Referências

- [NIST/SEMATECH e-Handbook: Exploratory Data Analysis](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35.htm) (consultado em 2026-12-14)
- [pandas: Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [NIST: Engineering Statistics Handbook](https://www.nist.gov/programs-projects/nistsematech-engineering-statistics-handbook)
- Origem: conteúdo original EloNext, MIT.
