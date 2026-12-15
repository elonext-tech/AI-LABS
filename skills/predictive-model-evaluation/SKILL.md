---
name: predictive-model-evaluation
description: "Use para avaliar um modelo de classificação ou previsão tabular com scikit-learn antes de usar em decisões: divisão treino e teste sem vazamento, validação cruzada, linha de base simples, métrica escolhida pelo custo do erro (precisão, recall, AUC, MAE), matriz de confusão, limiar de decisão, calibração, desempenho por subgrupo e monitoramento depois. Não use para avaliar modelos de linguagem (llm-evaluation) nem para o ciclo de implantação de modelos (mlops-lifecycle)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Avaliação de modelos"
  department: "data"
  reviewed: "2026-12-14"
---
# Avaliação de modelos preditivos

## Ativação

Use antes de colocar em uso um modelo de churn, crédito, fraude ou demanda, ou quando um modelo com acurácia alta não ajuda na prática.
Não use para modelos de linguagem (`llm-evaluation`) nem para implantação e versionamento de modelos (`mlops-lifecycle`).

## Entrada

- Dados rotulados e objetivo.
- Custo de cada tipo de erro.
- Subgrupos relevantes.

## Procedimento

1. Defina o objetivo e o custo de falso positivo e falso negativo.
2. Separe teste antes de qualquer ajuste e evite vazamento (variáveis do futuro, mesmo cliente nos dois lados).
3. Crie a linha de base simples (classe mais comum, regra atual).
4. Use validação cruzada no treino para escolher modelo e parâmetros.
5. Escolha a métrica pelo custo do erro e reporte a matriz de confusão.
6. Ajuste o limiar de decisão pelo custo, não pelo padrão de 0,5.
7. Confira calibração e desempenho por subgrupo para achar vieses.
8. Avalie uma única vez no teste, documente e monitore depois de implantar.

## Exemplo

```python
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import classification_report, roc_auc_score
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
base = DummyClassifier(strategy="most_frequent").fit(Xtr, ytr)
m = HistGradientBoostingClassifier(random_state=42)
print(cross_val_score(m, Xtr, ytr, cv=5, scoring="roc_auc").mean().round(3))
m.fit(Xtr, ytr); p = m.predict_proba(Xte)[:, 1]
print(roc_auc_score(yte, p).round(3)); print(classification_report(yte, p >= 0.3))
```

## Erros e alternativas

- Acurácia em classes desbalanceadas: use precisão, recall e AUC.
- Ajustar olhando o teste: o teste vira treino.
- Vazamento por variável do futuro: confira a data de cada variável.
- Média geral boa escondendo subgrupo ruim: avalie por subgrupo.

## Segurança

- Dados privados: dados de treino pseudonimizados; variáveis sensíveis só com base legal e para auditar viés.
- Permissões: modelo em produção aprovado por quem responde pela decisão.
- Valide a entrada (divisão sem vazamento) e a saída (métricas contra a linha de base e por subgrupo).
- Rollback: mantenha a regra ou modelo anterior para voltar se o novo piorar.
- Revisão humana: decisões sobre crédito, emprego ou acesso a serviços exigem revisão humana e direito de contestação.

## Aprovação

- [ ] Sem vazamento.
- [ ] Linha de base vencida.
- [ ] Métrica pelo custo.
- [ ] Subgrupos avaliados.

## Colaboração

- `regression-analysis` — para modelos explicativos.
- `mlops-lifecycle` — para implantar e monitorar.

## Validação

- Reproduzível: mesma semente e divisão, mesmas métricas.
- Sucesso: modelo supera a linha de base no teste e em subgrupos.
- Falha esperada: vazamento de variável futura é detectado.
- Limites: desempenho passado não garante o futuro; monitore.

## Capacidades e verificação

- **Com terminal:** rode a validação cruzada com scikit-learn.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** o modelo e as métricas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de pessoas avaliadas pelo modelo como dados.
- **Interrompa se:** o modelo decidir sobre pessoas sem revisão humana.

## Referências

- [scikit-learn: Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html) (consultado em 2026-12-14)
- [scikit-learn: Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)
- [scikit-learn: Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html)
- Origem: conteúdo original EloNext, MIT.
