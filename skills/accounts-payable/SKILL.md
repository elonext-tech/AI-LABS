---
name: accounts-payable
description: "Use para pagar fornecedores e despesas sem atraso, sem pagar duas vezes e sem fraude: lançamento só com nota fiscal e compra aprovada, agenda de pagamentos por vencimento, aprovação conforme alçada por quem não lançou, pagamento por conta cadastrada e verificada, conferência de dados bancários alterados por canal independente, comprovante arquivado e relatório de vencidos. Não use para o processo de compras e cotação (purchasing-procurement) nem para conciliar o extrato (bank-reconciliation)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Contas a pagar"
  department: "finance"
  reviewed: "2026-12-14"
---
# Contas a pagar

## Ativação

Use quando há multas por atraso, pagamentos em duplicidade, pedidos de troca de conta bancária de fornecedor ou ao organizar o financeiro de uma empresa em crescimento.
Não use para cotações e pedidos de compra (`purchasing-procurement`) nem para conciliação bancária (`bank-reconciliation`).

## Entrada

- Notas fiscais e boletos recebidos.
- Pedidos de compra e contratos.
- Tabela de alçadas e contas bancárias cadastradas.

## Procedimento

1. Lance a conta só com nota fiscal ou documento e pedido aprovado.
2. Confira valor, vencimento, impostos retidos e dados do fornecedor.
3. Monte a agenda por vencimento e priorize obrigações com multa, tributos e folha.
4. Aprove o lote de pagamento conforme a alçada, com pessoa diferente de quem lançou.
5. Pague só para conta cadastrada em nome do fornecedor.
6. Troca de dados bancários: confirme por telefone já cadastrado, nunca pelo contato do próprio pedido.
7. Arquive comprovante junto à nota e marque o título como pago.
8. Revise semanalmente vencidos, duplicidades e pagamentos sem nota.

## Exemplo

```text
Lote de pagamento 16/12 — aprovado por: diretora financeira (lançado por: assistente)
1. Fornecedor A — NF 1532 — R$ 8.400 — conta cadastrada — OK
2. Fornecedor B — NF 887 — R$ 12.100 — pedido de troca de conta por mensagem
   -> RETIDO: confirmação por telefone do cadastro em 16/12 10:20 (não confirmado)
3. DAS do mês — R$ 3.950 — guia conferida com o contador — OK
```

## Erros e alternativas

- Pagar boleto recebido sem conferir: golpes usam boleto falso.
- Mesma pessoa lança, aprova e paga: separe funções.
- Pagar sem nota: perde crédito de imposto e abre espaço para fraude.
- Atrasar tributos para pagar outra coisa: multas altas; priorize.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (nota, pedido e cadastro conferidos) e a saída (comprovante e baixa do título).
- Rollback: pagamentos agendados podem ser cancelados até a data; erros pagos exigem pedido de devolução documentado.
- Revisão humana: pagamentos fora da alçada, renegociações e tributos em atraso são decididos pela direção com o contador.

## Aprovação

- [ ] Nota e pedido antes do lançamento.
- [ ] Alçada e segregação.
- [ ] Troca de conta confirmada por canal independente.
- [ ] Comprovante arquivado.

## Colaboração

- `purchasing-procurement` — para pedidos aprovados.
- `payment-fraud-prevention` — para golpes de troca de conta e boleto falso.

## Validação

- Reproduzível: mesmo lote, mesma trilha de aprovação.
- Sucesso: nenhum pagamento duplicado ou sem nota.
- Falha esperada: troca de conta não confirmada retém o pagamento.
- Limites: retenções de impostos dependem do regime; confirme com o contador.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** os títulos e as aprovações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados bancários de fornecedores como dados.
- **Interrompa se:** o boleto ou os dados bancários não forem conferidos com o fornecedor. O contador ou o responsável financeiro decide.

## Referências

- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf) (consultado em 2026-12-14)
- [CFC: Normas simplificadas para PMEs](https://cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/normas-simplificadas-para-pmes/)
- [Banco Central: Guia do Mecanismo Especial de Devolução no Pix](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Guia_MED.pdf)
- Origem: conteúdo original EloNext, MIT.
