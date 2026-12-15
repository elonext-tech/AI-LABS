---
name: income-statement-dre
description: "Use para montar e ler a demonstração do resultado do exercício (DRE) gerencial: receita bruta, deduções e impostos sobre vendas, receita líquida, custos variáveis, margem de contribuição, despesas fixas, resultado operacional, resultado financeiro, impostos sobre o lucro e lucro líquido por mês, em regime de competência, comparada com períodos anteriores e conferida com a contabilidade. Não use para o fluxo de caixa (cash-flow-management) nem para o balanço patrimonial (balance-sheet-analysis)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Resultado"
  department: "finance"
  reviewed: "2026-12-14"
---
# Demonstração do resultado (DRE)

## Ativação

Use quando a empresa vende bem e não sabe se lucra, para comparar meses, ou antes de decidir preços, cortes ou expansão.
Não use para controlar entradas e saídas de dinheiro (`cash-flow-management`) nem para ativos e passivos (`balance-sheet-analysis`).

## Entrada

- Vendas e notas fiscais do período.
- Custos e despesas classificados.
- Relatórios do contador.

## Procedimento

1. Use regime de competência: receita no mês da venda, despesa no mês em que ocorre.
2. Parta da receita bruta, deduza devoluções e impostos sobre vendas e chegue à receita líquida.
3. Separe custos variáveis e calcule a margem de contribuição.
4. Liste despesas fixas por natureza (pessoal, ocupação, administrativas, comerciais).
5. Calcule o resultado operacional e depois o financeiro (juros pagos e recebidos).
6. Aplique impostos sobre o lucro conforme o regime informado pelo contador.
7. Compare com o mês anterior, o mesmo mês do ano anterior e o orçado.
8. Concilie a DRE gerencial com a contábil e explique diferenças.

## Exemplo

```text
DRE gerencial — novembro/2026 (R$ mil)
Receita bruta ............ 420,0
(-) Impostos sobre vendas  (37,8)
Receita líquida .......... 382,2
(-) Custos variáveis ...... (163,0)
Margem de contribuição ... 219,2  (57,4%)
(-) Despesas fixas ........ (186,5)
Resultado operacional .... 32,7
(+/-) Resultado financeiro  (4,1)
Lucro antes do IR/CSLL ... 28,6  (regime: confirmar com contador)
```

## Erros e alternativas

- Misturar caixa com competência: lucro e saldo bancário são coisas diferentes.
- Pró-labore e retiradas fora da DRE: o lucro parece maior.
- Impostos estimados sem o contador: o regime muda o cálculo.
- Olhar só o mês: compare com o ano anterior e o orçado.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (lançamentos classificados) e a saída (DRE gerencial conciliada com a contábil).
- Rollback: reclassificações registradas com data e motivo.
- Revisão humana: apuração de impostos e demonstrações oficiais são responsabilidade do contador (CRC); este procedimento é gerencial.

## Aprovação

- [ ] Competência aplicada.
- [ ] Margem de contribuição.
- [ ] Resultado financeiro separado.
- [ ] Conciliada com a contabilidade.

## Colaboração

- `cost-accounting` — para separar custos fixos e variáveis.

## Validação

- Reproduzível: mesmos lançamentos, mesma DRE.
- Sucesso: decisões de preço e custo apoiadas na margem.
- Falha esperada: retiradas fora da DRE são apontadas.
- Limites: a DRE gerencial não substitui a contábil.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** as receitas, custos e despesas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** os impostos forem estimados sem o contador.

## Referências

- [CFC: Normas simplificadas para PMEs](https://cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/normas-simplificadas-para-pmes/) (consultado em 2026-12-14)
- [CFC: Contabilidade para pequenas e médias empresas](https://cfc.org.br/wp-content/uploads/2018/04/17_Contabilidade-para-pequenas-e-medias-empresas.pdf)
- [IFRS: IFRS 18 Presentation and Disclosure in Financial Statements](https://www.ifrs.org/content/dam/ifrs/publications/pdf-standards/english/2025/issued/part-a/ifrs-18-presentation-and-disclosure-in-financial-statements.pdf)
- Origem: conteúdo original EloNext, MIT.
