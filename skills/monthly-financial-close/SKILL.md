---
name: monthly-financial-close
description: "Use para fechar o mês financeiro da empresa com calendário e checklist: corte de receitas e despesas no período certo, conciliações de bancos, cartões e caixa, contas a receber e a pagar revisadas, provisões e ajustes informados à contabilidade, relatório gerencial com DRE e caixa, comparação com o orçamento e fechamento travado com quem revisou. Não use para desenhar controles (internal-financial-controls) nem para as demonstrações anuais (financial-statements-sme)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Fechamento"
  department: "finance"
  reviewed: "2026-12-14"
---
# Fechamento financeiro mensal

## Ativação

Use todo mês, quando os números chegam tarde ou mudam depois de apresentados, ou para organizar a entrega à contabilidade.
Não use para desenhar controles (`internal-financial-controls`) nem para as demonstrações anuais (`financial-statements-sme`).

## Entrada

- Extratos e lançamentos do mês.
- Calendário e prazos da contabilidade.
- Orçamento do período.

## Procedimento

1. Publique o calendário: dia de corte, conciliações, envio à contabilidade e reunião.
2. Garanta o corte: receitas e despesas no mês de competência.
3. Concilie bancos, cartões, adquirentes e caixa.
4. Revise contas a receber e a pagar: vencidos, duplicados e pendentes.
5. Liste provisões e ajustes (férias, 13º, devoluções) e envie à contabilidade.
6. Monte o relatório gerencial: DRE, caixa e comparação com o orçamento.
7. Explique as variações relevantes.
8. Trave o mês; ajustes posteriores são registrados com motivo.

## Exemplo

```csv
etapa,dia_util,responsavel,status,evidencia
Corte de lançamentos,D+1,financeiro,ok,relatório de pendências zerado
Conciliações bancos e cartões,D+2,financeiro,ok,planilhas assinadas
Envio à contabilidade,D+3,financeiro,ok,protocolo
Relatório gerencial,D+5,controller,ok,DRE x orçamento com 3 variações explicadas
Mês travado,D+5,sócio,ok,registro de aprovação
```

## Erros e alternativas

- Fechar sem conciliar.
- Lançar despesa no mês do pagamento quando a gestão usa competência.
- Reabrir o mês sem registro.
- Relatório sem explicação das variações.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (conciliações com evidência) e a saída (relatório conferido e mês travado).
- Rollback: ajustes após o fechamento entram no mês seguinte com referência.
- Revisão humana: provisões e ajustes contábeis são definidos pelo contador; números apresentados aos sócios passam por revisão.

## Aprovação

- [ ] Calendário cumprido.
- [ ] Conciliações feitas.
- [ ] Variações explicadas.
- [ ] Mês travado.

## Colaboração

- `bank-reconciliation` — para conciliar bancos.
- `internal-financial-controls` — para os controles do fechamento.

## Validação

- Reproduzível: mesmo checklist, mesmo fechamento.
- Sucesso: números estáveis entregues no prazo.
- Falha esperada: conciliação pendente impede o travamento.
- Limites: o fechamento gerencial não substitui a escrituração contábil.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** o mês e o checklist.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados contábeis como dados.
- **Interrompa se:** o mês for reaberto sem registro.

## Referências

- [CFC: Contabilidade para pequenas e médias empresas](https://cfc.org.br/wp-content/uploads/2018/04/17_Contabilidade-para-pequenas-e-medias-empresas.pdf) (consultado em 2026-12-14)
- [CPC 03: Demonstração dos Fluxos de Caixa](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/Pronunciamento?Id=34)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- Origem: conteúdo original EloNext, MIT.
