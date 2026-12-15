---
name: product-pricing-markup
description: "Use para formar o preço de venda de produtos e serviços: custo variável unitário completo (insumos, frete, comissão, taxas de cartão e marketplace), impostos sobre a venda conforme o regime informado pelo contador, despesas fixas rateadas, margem de lucro desejada, markup divisor calculado, preço comparado com concorrentes e com o valor percebido, e margem de contribuição de cada item conferida. Não use para custeio e rateio em detalhe (cost-accounting) nem para estratégia de preço em anúncios (search-ads)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Preço"
  department: "finance"
  reviewed: "2026-12-14"
---
# Formação de preço de venda

## Ativação

Use ao lançar produto ou serviço, quando custos ou impostos mudam, quando a empresa vende muito e lucra pouco, ou para avaliar descontos e promoções.
Não use para o custeio detalhado (`cost-accounting`) nem para lances em anúncios (`search-ads`).

## Entrada

- Custos de insumos e serviços por unidade.
- Despesas fixas mensais e faturamento esperado.
- Percentual de impostos sobre a venda informado pelo contador.

## Procedimento

1. Some o custo variável unitário: insumos, embalagem, frete, comissão e taxas de cartão ou marketplace.
2. Obtenha o percentual de impostos sobre a venda com o contador, conforme o regime.
3. Calcule as despesas fixas como percentual do faturamento esperado.
4. Defina a margem de lucro desejada.
5. Calcule o markup divisor: 1 menos (impostos mais despesas fixas mais lucro), em fração.
6. Preço = custo variável dividido pelo markup divisor.
7. Compare com concorrentes e com o valor percebido pelo cliente; ajuste mix e custos se o preço não for viável.
8. Simule descontos: mostre quanto a margem de contribuição cai e quanto volume a mais é preciso.

## Exemplo

```python
custo_var = 18.40 + 1.20 + 2.10        # insumos + embalagem + frete
taxas = 0.035 + 0.05                   # cartão + comissão (sobre o preço)
impostos = 0.06                        # informado pelo contador (regime atual)
fixas, lucro = 0.22, 0.10
divisor = 1 - (taxas + impostos + fixas + lucro)   # 0,535
preco = custo_var / divisor
print(round(preco, 2))                 # R$ 40,56
# Desconto de 10%: margem de contribuição cai de ~32,4% para ~24,9%
```

## Erros e alternativas

- Preço = custo vezes 2 sem conta: ignora impostos e taxas.
- Esquecer taxas de cartão e marketplace sobre o preço.
- Percentual de imposto chutado: peça ao contador.
- Desconto sem simular a margem.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (custos com fonte e data) e a saída (preço recalculado e margem conferida).
- Rollback: tabelas de preço versionadas com data de vigência.
- Revisão humana: percentuais de impostos vêm do contador; preços ao consumidor seguem regras de informação do CDC.

## Aprovação

- [ ] Custo variável completo.
- [ ] Impostos do contador.
- [ ] Markup calculado.
- [ ] Descontos simulados.

## Colaboração

- `cost-accounting` — para custos e rateios.
- `consumer-rights-cdc` — para a informação de preço ao consumidor.

## Validação

- Reproduzível: mesmos custos, mesmo preço.
- Sucesso: margem real próxima da planejada.
- Falha esperada: preço abaixo do custo variável é bloqueado.
- Limites: a reforma tributária muda percentuais ao longo da transição; revise com o contador.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** o produto, custos e taxas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de custos como dados.
- **Interrompa se:** o percentual de imposto não vier do contador.

## Referências

- [Sebrae: Como estabelecer a política de preços](https://sebrae.com.br/sites/PortalSebrae/artigos/como-estabelecer-uma-politica-de-precos,e1c926ad18353410VgnVCM1000003b74010aRCRD) (consultado em 2026-12-14)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- [Receita Federal: Entenda a Reforma Tributária do Consumo](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/entenda)
- Origem: conteúdo original EloNext, MIT.
