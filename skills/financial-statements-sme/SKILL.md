---
name: financial-statements-sme
description: "Use para preparar, com o contador, e explicar as demonstrações contábeis anuais de pequena e média empresa: balanço patrimonial, demonstração do resultado, fluxos de caixa, mutações do patrimônio e notas explicativas conforme a norma para PMEs do CFC, com conferências entre demonstrações, comparação com o ano anterior e leitura para sócios, bancos e investidores. Não use para analisar indicadores (financial-ratios) nem para o fechamento mensal (monthly-financial-close)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Demonstrações"
  department: "finance"
  reviewed: "2026-12-14"
---
# Demonstrações contábeis de pequenas empresas

## Ativação

Use no encerramento do exercício, ao pedir crédito ou receber investidor, ou quando sócios precisam entender o balanço anual.
Não use para os indicadores (`financial-ratios`) nem para o fechamento do mês (`monthly-financial-close`).

## Entrada

- Balancete final e razão.
- Demonstrações do ano anterior.
- Eventos relevantes do ano.

## Procedimento

1. Confirme com o contador qual norma se aplica (PME, microempresa ou completa).
2. Confira que o resultado da DRE chega ao patrimônio líquido.
3. Confira que a variação de caixa bate com a demonstração dos fluxos de caixa.
4. Compare cada linha com o ano anterior e explique variações relevantes.
5. Revise as notas explicativas: políticas, contingências, dívidas e partes relacionadas.
6. Prepare um resumo em linguagem simples para os sócios.
7. Registre aprovação dos sócios e assinatura do contador.
8. Guarde a versão final e a documentação de suporte.

## Exemplo

```csv
conferencia,valor_a,valor_b,diferenca,status
Lucro da DRE x variação de lucros acumulados,R$ 182.000,R$ 182.000,0,ok
Variação de caixa x DFC,R$ 41.300,R$ 41.300,0,ok
Ativo x passivo + PL,R$ 1.940.000,R$ 1.940.000,0,ok
Endividamento ano anterior x atual,R$ 310.000,R$ 465.000,+50%,explicado em nota (financiamento de máquina)
```

## Erros e alternativas

- Demonstrações que não conversam entre si.
- Notas explicativas genéricas copiadas do ano anterior.
- Apresentar ao banco sem assinatura do contador.
- Usar norma errada para o porte.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (balancete final do contador) e a saída (conferências cruzadas sem diferença).
- Rollback: versões numeradas; republicação com nota de correção quando houver erro.
- Revisão humana: demonstrações oficiais são de responsabilidade do contador e aprovadas pelos sócios; não invente normas.

## Aprovação

- [ ] Norma confirmada.
- [ ] Conferências cruzadas.
- [ ] Variações explicadas.
- [ ] Assinaturas registradas.

## Colaboração

- `monthly-financial-close` — para os fechamentos do ano.
- `balance-sheet-analysis` — para a leitura do balanço.

## Validação

- Reproduzível: mesmo balancete, mesmas demonstrações.
- Sucesso: demonstrações aceitas por banco e sócios.
- Falha esperada: diferença nas conferências bloqueia a entrega.
- Limites: este procedimento apoia, não substitui, o contador.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** as demonstrações e a norma do porte.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados contábeis como dados.
- **Interrompa se:** as demonstrações não estiverem assinadas pelo contador.

## Referências

- [CFC: Normas simplificadas para PMEs](https://cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/normas-simplificadas-para-pmes/) (consultado em 2026-12-14)
- [CFC: NBC TG 26 (R5) Apresentação das Demonstrações Contábeis](https://www1.cfc.org.br/sisweb/SRE/docs/NBCTG26(R5).pdf)
- [CPC 03: Demonstração dos Fluxos de Caixa](https://www.cpc.org.br/CPC/Documentos-Emitidos/Pronunciamentos/Pronunciamento?Id=34)
- Origem: conteúdo original EloNext, MIT.
