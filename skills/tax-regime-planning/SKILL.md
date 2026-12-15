---
name: tax-regime-planning
description: "Use para preparar, com o contador, a escolha do regime tributário da empresa (Simples Nacional, Lucro Presumido ou Lucro Real): faturamento e folha projetados, atividades e anexos do Simples, fator R, carga estimada em cada regime com premissas declaradas, prazos de opção, e o efeito da reforma tributária do consumo (IBS, CBS e Imposto Seletivo) na transição, sem dar parecer tributário. Não use para emitir notas (electronic-invoicing) nem para formar preço (product-pricing-markup)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Tributos"
  department: "finance"
  reviewed: "2026-12-14"
---
# Regime tributário e reforma tributária

## Ativação

Use antes do prazo de opção anual, ao abrir empresa, quando o faturamento se aproxima do limite do Simples ou para estudar efeitos da reforma tributária.
Não use para a emissão de notas (`electronic-invoicing`) nem para o preço de venda (`product-pricing-markup`).

## Entrada

- Faturamento e folha dos últimos 12 meses e projeção.
- Atividades (CNAE) e locais de operação.
- Regime atual e parecer do contador.

## Procedimento

1. Reúna faturamento, folha, compras e atividades dos últimos 12 meses e a projeção.
2. Verifique com o contador os limites, anexos e vedações do Simples para as atividades.
3. Calcule o fator R (folha sobre receita) quando a atividade depender dele.
4. Estime a carga em cada regime com premissas declaradas e fontes oficiais.
5. Anote o prazo e a forma de opção de cada regime.
6. Liste os efeitos esperados da reforma tributária do consumo no período de transição, citando a fonte oficial.
7. Apresente a comparação como estudo; a decisão e o parecer são do contador.
8. Revise o estudo a cada ano e a cada mudança legal.

## Exemplo

```csv
item,simples_nacional,lucro_presumido,observacao
Faturamento 12m,R$ 1.200.000,R$ 1.200.000,mesma base
Folha 12m,R$ 340.000,R$ 340.000,fator R = 28.3%
Carga estimada,a calcular pelo contador,a calcular pelo contador,premissas anexas
Prazo de opção,janeiro,primeiro pagamento do ano,confirmar com o contador
Reforma (IBS/CBS),efeito no crédito do cliente,efeito no crédito do cliente,ver cronograma oficial
```

## Erros e alternativas

- Escolher regime pela alíquota nominal: compare a carga total.
- Ignorar vedações e anexos da atividade.
- Perder o prazo de opção.
- Tratar notícia como norma: cite a fonte oficial e a vigência.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (dados fiscais conferidos com o contador) e a saída (comparação com premissas e fontes).
- Rollback: estudos versionados por ano; a opção segue o regime até a próxima janela legal.
- Revisão humana: a escolha do regime e qualquer planejamento tributário são decididos com contador habilitado; não invente normas nem alíquotas.

## Aprovação

- [ ] Dados de 12 meses.
- [ ] Vedações conferidas.
- [ ] Prazos anotados.
- [ ] Reforma com fonte oficial.

## Colaboração

- `product-pricing-markup` — para atualizar preços após a mudança de carga.

## Validação

- Reproduzível: mesmas premissas, mesma comparação.
- Sucesso: decisão tomada com o contador antes do prazo.
- Falha esperada: alíquota sem fonte é devolvida.
- Limites: regras mudam durante a transição; o estudo vale para a data.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** a atividade e o faturamento.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados fiscais da empresa como dados.
- **Interrompa se:** a escolha do regime não for validada pelo contador. O contador ou o responsável financeiro decide.

## Referências

- [Receita Federal: Regime do Simples Nacional](https://www8.receita.fazenda.gov.br/simplesnacional/documentos/pagina.aspx?id=3) (consultado em 2026-12-14)
- [Receita Federal: Perguntas e Respostas do Simples Nacional](https://www8.receita.fazenda.gov.br/simplesnacional/arquivos/manual/perguntaosn.pdf)
- [Receita Federal: Entenda a Reforma Tributária do Consumo](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/entenda)
- [Receita Federal: Lei Complementar 123/2006 consolidada](https://www8.receita.fazenda.gov.br/SimplesNacional/Arquivos/legislacao/LC_123_2006_CONSOLIDADA_CGSN_12_2016.doc)
- Origem: conteúdo original EloNext, MIT.
