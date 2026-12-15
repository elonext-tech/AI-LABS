---
name: customer-segmentation
description: "Use para dividir clientes em grupos úteis para decisão: objetivo da segmentação, variáveis de comportamento como RFM (recência, frequência, valor) ou necessidades, padronização das variáveis, agrupamento com regras simples ou k-means do scikit-learn, número de grupos escolhido por critério e sentido de negócio, perfil e nome de cada segmento, estabilidade conferida e ação por segmento. Não use para segmentar público de anúncios nas plataformas (social-ads) nem para análise de coortes por data de entrada (cohort-retention-analysis)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Segmentação"
  department: "data"
  reviewed: "2026-12-14"
---
# Segmentação de clientes

## Ativação

Use quando todos os clientes recebem a mesma oferta, para priorizar atendimento ou campanhas, ou para entender quem são os clientes mais valiosos.
Não use para públicos de anúncios (`social-ads`) nem para coortes por data de entrada (`cohort-retention-analysis`).

## Entrada

- Base de clientes e transações.
- Objetivo e ações possíveis por segmento.
- Período de análise.

## Procedimento

1. Escreva o objetivo e as ações que cada segmento pode receber.
2. Calcule variáveis de comportamento por cliente, como RFM.
3. Comece por regras simples (quartis de RFM) e só use agrupamento se agregar.
4. Padronize as variáveis antes do k-means.
5. Escolha o número de grupos por critério (silhueta, cotovelo) e pelo sentido de negócio.
6. Descreva cada segmento com médias, tamanho e um nome que a equipe entenda.
7. Confira estabilidade: rode em outro período ou amostra e compare.
8. Defina ação e indicador por segmento e meça o resultado.

## Exemplo

```python
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
rfm = pd.read_parquet("rfm.parquet")[["recencia_dias", "frequencia", "valor"]]
X = StandardScaler().fit_transform(rfm.assign(valor=rfm["valor"].clip(upper=rfm["valor"].quantile(.99))))
for k in range(2, 7):
    km = KMeans(n_clusters=k, n_init=10, random_state=42).fit(X)
    print(k, round(silhouette_score(X, km.labels_), 3))
rfm["seg"] = KMeans(n_clusters=4, n_init=10, random_state=42).fit_predict(X)
print(rfm.groupby("seg").agg(["mean", "size"]).round(1))
```

## Erros e alternativas

- Segmentos que ninguém sabe usar: comece pelas ações possíveis.
- Variáveis em escalas diferentes no k-means: padronize.
- Escolher k só pelo gráfico: combine com sentido de negócio.
- Segmentar por dados sensíveis (saúde, religião): não use sem base legal e necessidade.

## Segurança

- Dados privados: segmentação por comportamento de compra, sem dados sensíveis; base legal LGPD para perfilamento.
- Permissões: lista de clientes por segmento só para quem executa a ação.
- Valide a entrada (período e variáveis) e a saída (perfil, tamanho e estabilidade).
- Rollback: guarde o modelo e a data para refazer ou desfazer a atribuição.

## Aprovação

- [ ] Objetivo e ações.
- [ ] Variáveis padronizadas.
- [ ] k justificado.
- [ ] Segmentos nomeados e estáveis.

## Colaboração

- `marketing-attribution` — para o valor de cada cliente.
- `lifecycle-email` — para mensagens por segmento.

## Validação

- Reproduzível: mesma semente, mesmos segmentos.
- Sucesso: ações por segmento com resultado medido.
- Falha esperada: segmento instável entre períodos é apontado.
- Limites: agrupamento descreve; não explica causas.

## Capacidades e verificação

- **Com terminal:** rode o agrupamento com scikit-learn e variáveis padronizadas.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** as variáveis e as ações possíveis.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** a segmentação usar dados sensíveis sem base legal.

## Referências

- [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) (consultado em 2026-12-14)
- [scikit-learn: Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html)
- [Sebrae: Segmentação de mercado](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/D96040554BFAFB9B03256D520059AE80/$File/NT00001D12.pdf)
- Origem: conteúdo original EloNext, MIT.
