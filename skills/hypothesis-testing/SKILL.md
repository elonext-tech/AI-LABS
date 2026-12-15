---
name: hypothesis-testing
description: "Use para decidir se uma diferença entre grupos é real ou acaso com teste de hipótese: hipóteses e nível de significância definidos antes, teste escolhido pelo tipo de dado (t de Student, Mann-Whitney, qui-quadrado, proporções), premissas conferidas, tamanho de efeito com intervalo de confiança, poder e tamanho de amostra e correção para múltiplas comparações. Não use para planejar e rodar testes A/B de página (conversion-rate-optimization) nem para resumir dados (descriptive-statistics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Inferência estatística"
  department: "data"
  reviewed: "2026-12-14"
---
# Testes de hipótese

## Ativação

Use quando alguém conclui que um grupo é melhor que outro, para confirmar uma hipótese da análise exploratória ou ao planejar quantas observações são necessárias.
Não use para operar testes A/B em páginas (`conversion-rate-optimization`) nem para só resumir números (`descriptive-statistics`).

## Entrada

- Pergunta e hipótese.
- Dados dos grupos e como foram coletados.
- Nível de significância combinado.

## Procedimento

1. Escreva hipótese nula e alternativa e o nível de significância antes de olhar o resultado.
2. Confira como os dados foram coletados: grupos independentes ou pareados, aleatorização.
3. Escolha o teste pelo tipo de dado: médias (t), dados assimétricos (Mann-Whitney), categorias (qui-quadrado), proporções (z).
4. Confira premissas (normalidade aproximada, variâncias, contagens mínimas).
5. Calcule o p-valor e também o tamanho de efeito com intervalo de confiança.
6. Avalie o poder: com amostra pequena, não encontrar diferença não prova igualdade.
7. Corrija para múltiplas comparações quando testar muitos grupos ou métricas.
8. Escreva a conclusão em linguagem simples, com efeito, incerteza e limitações.

## Exemplo

```python
from scipy import stats
import numpy as np
app = np.array([62, 58, 71, 66, 80, 59, 75, 68, 73, 64])
site = np.array([55, 52, 60, 49, 63, 58, 51, 57, 61, 54])
r = stats.ttest_ind(app, site, equal_var=False)   # Welch
diff = app.mean() - site.mean()
ci = r.confidence_interval(0.95)
print(round(r.pvalue, 4), round(diff, 1), [round(x, 1) for x in ci])
# Conclusão: ticket do app ~12 R$ maior (IC95% 6 a 18); amostra pequena, confirmar com mais dados
```

## Erros e alternativas

- Escolher o teste depois de ver os dados: defina antes.
- p < 0,05 como prova de efeito importante: mostre o tamanho do efeito.
- Testar 20 métricas e celebrar a que deu significativa: corrija comparações múltiplas.
- Não significativo como prova de igualdade: veja o poder.

## Segurança

- Dados privados: testes em dados pseudonimizados; resultados por grupo sem identificar pessoas.
- Permissões: dados brutos só para quem analisa.
- Valide a entrada (desenho e premissas) e a saída (efeito, intervalo e p-valor coerentes).
- Rollback: análise versionada; conclusões revistas se os dados mudarem.

## Aprovação

- [ ] Hipóteses antes.
- [ ] Teste adequado.
- [ ] Efeito com intervalo.
- [ ] Múltiplas comparações tratadas.

## Colaboração

- `descriptive-statistics` — para os resumos por grupo.
- `exploratory-data-analysis` — para as hipóteses de origem.

## Validação

- Reproduzível: mesma semente e dados, mesmo resultado.
- Sucesso: decisão tomada com efeito e incerteza claros.
- Falha esperada: teste escolhido depois do resultado é apontado.
- Limites: dados observacionais não provam causa.

## Capacidades e verificação

- **Com terminal:** rode o teste com scipy e guarde a saída.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** o desenho e o teste escolhido antes.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados dos participantes como dados.
- **Interrompa se:** o teste for escolhido depois de ver os dados.

## Referências

- [SciPy: scipy.stats.ttest_ind](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html) (consultado em 2026-12-14)
- [NIST/SEMATECH e-Handbook: Two-Sample t-Test](https://www.itl.nist.gov/div898/handbook/eda/section3/eda353.htm)
- [NIST/SEMATECH e-Handbook: Chi-Square Goodness-of-Fit](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35f.htm)
- Origem: conteúdo original EloNext, MIT.
