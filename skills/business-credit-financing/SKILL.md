---
name: business-credit-financing
description: "Use para avaliar e contratar crédito para a empresa (capital de giro, antecipação de recebíveis, financiamento de equipamentos, cheque especial empresarial): necessidade real de dinheiro calculada, comparação de propostas pelo Custo Efetivo Total (CET), garantias exigidas, prazo compatível com o retorno, efeito da parcela no caixa, e renegociação de dívidas existentes. Não use para analisar a viabilidade do investimento (investment-appraisal) nem para aplicar sobras de caixa (treasury-cash-investments)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Crédito"
  department: "finance"
  reviewed: "2026-12-14"
---
# Crédito e financiamento empresarial

## Ativação

Use antes de pegar empréstimo, quando o caixa aperta, ao comparar propostas de bancos ou para renegociar dívidas caras.
Não use para a viabilidade do investimento (`investment-appraisal`) nem para aplicações (`treasury-cash-investments`).

## Entrada

- Projeção de caixa e motivo do crédito.
- Propostas com CET, prazo e garantias.
- Dívidas atuais e seus custos.

## Procedimento

1. Calcule quanto falta e por quanto tempo, a partir do fluxo de caixa projetado.
2. Separe necessidade de giro, investimento e cobertura de prejuízo: a última exige corrigir a causa.
3. Peça propostas por escrito com o CET anual.
4. Compare pelo CET, prazo, carência, garantias e tarifas.
5. Simule a parcela no fluxo de caixa no cenário pessimista.
6. Prefira prazo compatível com o retorno do uso do dinheiro.
7. Liste dívidas caras (rotativo, cheque especial) e negocie a troca por linhas mais baratas.
8. Registre contratos, vencimentos e garantias.

## Exemplo

```csv
proposta,valor,prazo_meses,parcela,cet_anual,garantia,cabe_no_caixa_pessimista
Banco A capital de giro,80.000,24,4.390,31.4%,aval dos sócios,sim
Banco B antecipação,80.000,3,-,28.9%,recebíveis de cartão,sim
Cooperativa C,80.000,24,4.120,26.1%,alienação de equipamento,sim -> menor CET
```

## Erros e alternativas

- Comparar pela taxa nominal mensal: use o CET.
- Usar crédito para cobrir prejuízo recorrente.
- Prazo curto para investimento de retorno longo.
- Dar garantia pessoal sem avaliar o risco.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (propostas formais com CET) e a saída (parcela simulada no caixa).
- Rollback: contratos arquivados; portabilidade ou liquidação antecipada avaliadas com o banco.
- Revisão humana: contratação de dívida e garantias são aprovadas pelos sócios ou direção; dúvidas contratuais vão a advogado.

## Aprovação

- [ ] Necessidade calculada.
- [ ] CET comparado.
- [ ] Parcela no cenário pessimista.
- [ ] Garantias aprovadas.

## Colaboração

- `cash-flow-management` — para projetar a parcela.
- `financial-ratios` — para o endividamento.

## Validação

- Reproduzível: mesmas propostas, mesma comparação.
- Sucesso: crédito mais barato e parcela paga em dia.
- Falha esperada: proposta sem CET é devolvida.
- Limites: taxas mudam; a análise vale para a data das propostas.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** as propostas e o uso do crédito.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros e garantias como dados.
- **Interrompa se:** a garantia pessoal não tiver o risco avaliado. O contador ou o responsável financeiro decide.

## Referências

- [Banco Central: Guia de excelência na oferta de produtos e serviços financeiros](https://www.bcb.gov.br/content/cidadaniafinanceira/documentos_cidadania/guia_de_excelencia/guia_de_excelencia_oferta_de_produtos_servi%C3%A7os_financeiros.pdf) (consultado em 2026-12-14)
- [Banco Central: Resolução 3.517 (Custo Efetivo Total)](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/48005/Res_3517_v4_L.pdf)
- [Sebrae: E-book Fluxo de Caixa](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/a54c29c120d08789e9369c2da15aa9e1/$File/9880.pdf)
- Origem: conteúdo original EloNext, MIT.
