---
name: cost-accounting
description: "Use para saber quanto custa cada produto, serviço ou cliente: custos diretos e indiretos separados, fixos e variáveis classificados, margem de contribuição por item, ponto de equilíbrio da empresa, rateio de custos indiretos com critério declarado (horas, área, volume) ou custeio por atividade quando os indiretos pesam, e decisões de mix apoiadas na margem e não no custo rateado. Não use para formar o preço final (product-pricing-markup) nem para a DRE do período (income-statement-dre)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Custos"
  department: "finance"
  reviewed: "2026-12-14"
---
# Custeio e margem de contribuição

## Ativação

Use quando não se sabe quais produtos dão lucro, antes de cortar linhas ou clientes, ou para decidir se vale aceitar um pedido com desconto.
Não use para a formação do preço de venda (`product-pricing-markup`) nem para a demonstração do resultado (`income-statement-dre`).

## Entrada

- Custos e despesas do período.
- Volume por produto ou serviço.
- Base para rateio (horas, área, unidades).

## Procedimento

1. Separe custos diretos (atribuíveis ao item) e indiretos.
2. Classifique cada custo em fixo ou variável.
3. Calcule a margem de contribuição unitária e total por item.
4. Calcule o ponto de equilíbrio: despesas fixas divididas pela margem de contribuição percentual.
5. Se ratear indiretos, declare o critério e mostre o resultado com e sem rateio.
6. Quando os indiretos são relevantes, use custeio por atividade.
7. Decida mix e pedidos especiais pela margem de contribuição e pela capacidade.
8. Revise a classificação quando o processo mudar.

## Exemplo

```csv
produto,preco,custo_variavel,margem_contrib,mc_pct,volume,mc_total
Bolo inteiro,90,38,52,57.8%,300,15.600
Fatia,12,6.50,5.50,45.8%,2.400,13.200
Encomenda festa,450,260,190,42.2%,25,4.750
```

Despesas fixas do mês: R$ 27.000. Com o mix atual, a margem de contribuição total (R$ 33.550) passa do ponto de equilíbrio.

## Erros e alternativas

- Cortar produto pelo custo rateado: ele pode ter margem positiva.
- Critério de rateio arbitrário escondido: declare.
- Misturar fixo e variável: o ponto de equilíbrio fica errado.
- Ignorar capacidade: margem por hora do gargalo importa.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (custos classificados conferidos com a contabilidade) e a saída (soma das margens menos fixas igual ao resultado).
- Rollback: critérios de classificação e rateio versionados.
- Revisão humana: custeio para fins fiscais e de estoque contábil segue as normas aplicadas pelo contador.

## Aprovação

- [ ] Diretos e indiretos.
- [ ] Fixos e variáveis.
- [ ] Margem por item.
- [ ] Critério de rateio declarado.

## Colaboração

- `spreadsheet-report` — para relatórios de margem por item.

## Validação

- Reproduzível: mesmos custos, mesmas margens.
- Sucesso: decisões de mix baseadas na margem.
- Falha esperada: rateio sem critério é devolvido.
- Limites: custeio gerencial difere do contábil.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** os produtos e os custos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de custos como dados.
- **Interrompa se:** o critério de rateio não for declarado.

## Referências

- [CFC: Contabilidade para pequenas e médias empresas](https://cfc.org.br/wp-content/uploads/2018/04/17_Contabilidade-para-pequenas-e-medias-empresas.pdf) (consultado em 2026-12-14)
- [Sebrae: Como estabelecer a política de preços](https://sebrae.com.br/sites/PortalSebrae/artigos/como-estabelecer-uma-politica-de-precos,e1c926ad18353410VgnVCM1000003b74010aRCRD)
- [CFC: Normas simplificadas para PMEs](https://cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/normas-simplificadas-para-pmes/)
- Origem: conteúdo original EloNext, MIT.
