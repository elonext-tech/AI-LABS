---
name: cohort-retention-analysis
description: "Use para medir retenção e recompra com análise de coortes: coorte definida pelo período da primeira compra ou do cadastro, evento de retorno definido, tabela de coortes com percentual retido por período, curvas comparadas entre coortes, efeito de mudanças (preço, onboarding) visto nas coortes seguintes e cuidado com coortes jovens incompletas. Não use para segmentar clientes por comportamento (customer-segmentation) nem para configurar eventos no GA4 (ga4-analytics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Coortes"
  department: "data"
  reviewed: "2026-12-14"
---
# Análise de coortes e retenção

## Ativação

Use quando a base cresce mas a receita não, para saber se clientes novos voltam, ou para avaliar se uma mudança no produto melhorou a retenção.
Não use para segmentação por comportamento (`customer-segmentation`) nem para configurar eventos de medição (`ga4-analytics`).

## Entrada

- Eventos de cadastro ou primeira compra com data.
- Eventos de retorno (compra, login).
- Período de análise.

## Procedimento

1. Defina a coorte (mês da primeira compra) e o evento de retorno (nova compra no mês).
2. Calcule para cada cliente o mês da coorte e os meses de atividade.
3. Monte a tabela: coortes nas linhas, meses desde a entrada nas colunas, percentual ativo.
4. Marque células incompletas de coortes recentes.
5. Compare curvas: retenção no mês 1, 3 e 6 entre coortes.
6. Relacione mudanças na curva com eventos datados (lançamento, preço).
7. Calcule receita por coorte quando a pergunta for valor, não só presença.
8. Apresente o mapa de calor com legenda e a conclusão em uma frase.

## Exemplo

```python
import pandas as pd
p = pd.read_parquet("pedidos.parquet")[["cliente_id", "data"]]
p["mes"] = p["data"].dt.to_period("M")
p["coorte"] = p.groupby("cliente_id")["mes"].transform("min")
p["idade"] = (p["mes"] - p["coorte"]).apply(lambda d: d.n)
ativos = p.groupby(["coorte", "idade"])["cliente_id"].nunique().unstack()
retencao = ativos.div(ativos[0], axis=0).round(3)
print(retencao.iloc[-6:, :7])   # últimas 6 coortes, meses 0 a 6
```

## Erros e alternativas

- Misturar clientes novos e antigos numa taxa só: separe por coorte.
- Comparar coortes recentes incompletas com antigas: marque e espere.
- Evento de retorno mal definido (qualquer visita): escolha o que gera valor.
- Concluir causa por uma coorte: veja várias e o contexto.

## Segurança

- Dados privados: análise com identificadores pseudonimizados; resultados agregados.
- Permissões: dados de eventos só para quem analisa.
- Valide a entrada (datas e evento de retorno) e a saída (coorte do mês 0 igual a 100%).
- Rollback: definições versionadas para recalcular se mudarem.

## Aprovação

- [ ] Coorte e retorno definidos.
- [ ] Tabela com percentuais.
- [ ] Coortes incompletas marcadas.
- [ ] Conclusão com contexto.

## Colaboração

- `ga4-analytics` — para os eventos de origem.
- `customer-segmentation` — para cortar coortes por segmento.

## Validação

- Reproduzível: mesmos eventos, mesma tabela.
- Sucesso: mudança de retenção ligada a eventos datados.
- Falha esperada: mês 0 diferente de 100% indica erro de cálculo.
- Limites: coortes mostram padrão; não provam causa.

## Capacidades e verificação

- **Com terminal:** rode a análise com pandas nos dados reais e guarde a saída.
- **Sem terminal:** entregue o código e a análise marcados como não executados, sem números inventados.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** as coortes e o evento de retorno.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes como dados.
- **Interrompa se:** o evento de retorno não estiver definido.

## Referências

- [Google Analytics Help: Cohort exploration](https://support.google.com/analytics/answer/9670133?hl=en) (consultado em 2026-12-14)
- [pandas: Group by: split-apply-combine](https://pandas.pydata.org/docs/user_guide/groupby.html)
- [Google Analytics Help: Cohort](https://support.google.com/analytics/answer/9355644?hl=en)
- Origem: conteúdo original EloNext, MIT.
