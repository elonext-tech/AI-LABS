---
name: cash-flow-management
description: "Use para controlar e projetar o fluxo de caixa da empresa: entradas e saídas registradas pela data em que o dinheiro entra ou sai, saldo diário conciliado com o banco, projeção de 13 semanas e de 12 meses, separação entre caixa da empresa e dos sócios, saldo mínimo definido e alerta antecipado de falta de dinheiro. Não use para o resultado contábil do período (income-statement-dre) nem para cobrar clientes atrasados (accounts-receivable)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Fluxo de caixa"
  department: "finance"
  reviewed: "2026-12-14"
---
# Fluxo de caixa

## Ativação

Use quando falta dinheiro mesmo com vendas boas, para saber se dá para pagar a folha e os fornecedores do mês, ou antes de assumir uma despesa nova.
Não use para lucro ou prejuízo do período (`income-statement-dre`) nem para cobrança de clientes (`accounts-receivable`).

## Entrada

- Saldos bancários.
- Contas a receber e a pagar com datas.
- Despesas fixas e compromissos futuros.

## Procedimento

1. Separe as contas da empresa das contas pessoais dos sócios; retiradas viram pró-labore ou distribuição registrada.
2. Registre entradas e saídas pela data do dinheiro (regime de caixa), não pela data da venda.
3. Classifique em operacional, investimento e financiamento.
4. Concilie o saldo diário com o extrato do banco.
5. Projete 13 semanas com recebimentos e pagamentos conhecidos e prováveis.
6. Projete 12 meses com sazonalidade e compromissos (impostos, 13º, parcelas).
7. Defina saldo mínimo (por exemplo, um mês de despesas fixas) e alerte quando a projeção ficar abaixo.
8. Revise semanalmente a projeção contra o realizado e explique as diferenças.

## Exemplo

```csv
semana,saldo_inicial,recebimentos,pagamentos,saldo_final,minimo,alerta
01/12,48.000,62.000,71.000,39.000,30.000,
08/12,39.000,55.000,58.000,36.000,30.000,
15/12,36.000,40.000,61.000,15.000,30.000,ABAIXO: antecipar cobrança e negociar fornecedor
22/12,15.000,70.000,44.000,41.000,30.000,
```

## Erros e alternativas

- Misturar contas pessoais e da empresa: o caixa fica impossível de ler.
- Projetar pela data da venda: o dinheiro de vendas a prazo chega depois.
- Esquecer impostos, 13º e férias na projeção.
- Projeção nunca comparada com o realizado: os erros se repetem.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (saldos e datas conferidos no extrato) e a saída (saldo projetado de hoje igual ao saldo real).
- Rollback: versões semanais da projeção guardadas para comparar.
- Revisão humana: decisões de empréstimo, corte de despesas ou retirada dos sócios são tomadas pela direção com o contador.

## Aprovação

- [ ] Caixa da empresa separado.
- [ ] Conciliação diária.
- [ ] Projeção de 13 semanas.
- [ ] Saldo mínimo com alerta.

## Colaboração

- `spreadsheet-report` — para a planilha de projeção.

## Validação

- Reproduzível: mesmos lançamentos, mesma projeção.
- Sucesso: falta de caixa prevista com semanas de antecedência.
- Falha esperada: saldo projetado diferente do banco é apontado.
- Limites: projeção depende de premissas; revise toda semana.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** as entradas, saídas e prazos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** contas pessoais e da empresa estiverem misturadas.

## Referências

- [Sebrae: Planilha para construção do fluxo de caixa](https://m.sebrae.com.br/sites/PortalSebrae/artigos/planilha-ajuda-a-fazer-fluxo-de-caixa-da-sua-empresa,adf8d53342603410VgnVCM100000b272010aRCRD) (consultado em 2026-12-14)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- [CPC 03: Demonstração dos Fluxos de Caixa](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/Pronunciamento?Id=34)
- Origem: conteúdo original EloNext, MIT.
