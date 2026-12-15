---
name: working-capital-cycle
description: "Use para dimensionar e reduzir a necessidade de capital de giro: prazo médio de recebimento, de estoque e de pagamento calculados, ciclo operacional e ciclo financeiro (de caixa) em dias, necessidade de capital de giro em reais, efeito de mudar prazos com clientes e fornecedores simulado e fontes de financiamento comparadas pelo custo efetivo. Não use para a projeção semanal de caixa (cash-flow-management) nem para comparar linhas de crédito em detalhe (business-credit-financing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Capital de giro"
  department: "finance"
  reviewed: "2026-12-14"
---
# Capital de giro e ciclo financeiro

## Ativação

Use quando a empresa cresce e falta dinheiro, antes de aumentar prazo para clientes ou estoque, ou para negociar prazos com fornecedores.
Não use para projeção de caixa (`cash-flow-management`) nem para comparar linhas de crédito (`business-credit-financing`).

## Entrada

- Vendas, compras e custo do período.
- Saldos de clientes, estoques e fornecedores.
- Condições de prazo praticadas.

## Procedimento

1. Calcule o prazo médio de recebimento: clientes sobre vendas a prazo vezes dias do período.
2. Calcule o prazo médio de estoque: estoque sobre custo das vendas vezes dias.
3. Calcule o prazo médio de pagamento: fornecedores sobre compras vezes dias.
4. Ciclo operacional: recebimento mais estoque; ciclo financeiro: operacional menos pagamento.
5. Estime a necessidade de capital de giro: custo diário vezes ciclo financeiro.
6. Simule mudanças: menos dias de estoque, antecipação de recebíveis, prazo maior com fornecedor.
7. Compare fontes de financiamento pelo custo efetivo total.
8. Acompanhe o ciclo todo mês.

## Exemplo

```python
pmr, pme, pmp = 41, 35, 28          # dias
ciclo_operacional = pmr + pme       # 76
ciclo_financeiro = ciclo_operacional - pmp   # 48 dias
custo_diario = 2_950_000 / 360      # custo das vendas do ano / 360
ncg = custo_diario * ciclo_financeiro
print(ciclo_financeiro, round(ncg))   # ~R$ 393 mil
# Simulação: estoque 35 -> 25 dias reduz a NCG em ~R$ 82 mil
```

## Erros e alternativas

- Crescer vendas a prazo sem capital: quebra por falta de caixa.
- Ignorar o estoque parado no ciclo.
- Antecipar recebíveis sem comparar o custo efetivo.
- Prazo maior do fornecedor com preço maior: compare.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (saldos da mesma data) e a saída (ciclo recalculado com dados do mês seguinte).
- Rollback: simulações não alteram contratos; mudanças de prazo são negociadas e registradas.
- Revisão humana: tomada de crédito e mudança de política comercial são decididas pela direção com o contador.

## Aprovação

- [ ] Prazos médios calculados.
- [ ] Ciclo financeiro em dias.
- [ ] Necessidade de capital de giro.
- [ ] Simulações comparadas.

## Colaboração

- `financial-ratios` — para os prazos médios.
- `inventory-control` — para reduzir dias de estoque.

## Validação

- Reproduzível: mesmos saldos, mesmo ciclo.
- Sucesso: ciclo financeiro menor sem perder vendas.
- Falha esperada: dados de datas diferentes são apontados.
- Limites: médias escondem clientes muito atrasados; veja o aging.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** os prazos e o estoque.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** a antecipação de recebíveis não tiver o custo efetivo comparado.

## Referências

- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf) (consultado em 2026-12-14)
- [Sebrae: Plano de Negócio](https://sebrae.com.br/sites/PortalSebrae/conteudos/planodeneg%C3%B3cio)
- [Banco Central: Guia de excelência na oferta de produtos e serviços financeiros](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/guia_de_excelencia/guia_de_excelencia_oferta_de_produtos_servi%C3%A7os_financeiros.pdf)
- Origem: conteúdo original EloNext, MIT.
