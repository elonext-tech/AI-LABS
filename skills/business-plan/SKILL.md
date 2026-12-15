---
name: business-plan
description: "Use para elaborar o plano de negócios de uma empresa nova ou de uma expansão: sumário executivo, análise de mercado com fontes, plano de marketing e operacional, investimento inicial, capital de giro, projeção de receitas e despesas em cenários, ponto de equilíbrio e prazo de retorno, seguindo o roteiro do Sebrae. Não use para o resumo do modelo em uma página (business-model-canvas) nem para o orçamento anual de uma empresa que já opera."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Plano de negócios"
  department: "business"
  reviewed: "2026-12-14"
---
# Plano de negócios

## Ativação

Use antes de abrir a empresa, pedir crédito ou investimento, abrir uma filial ou lançar uma linha de negócio que exige capital.
Não use para o rascunho do modelo em uma página (`business-model-canvas`) nem para metas e indicadores do ano (`balanced-scorecard`).

## Entrada

- Ideia validada ou canvas.
- Pesquisa de mercado e concorrentes com fonte.
- Orçamentos de fornecedores, aluguel e equipe.
- Capital disponível dos sócios.

## Procedimento

1. Escreva o sumário executivo por último, com negócio, mercado, investimento e retorno em uma página.
2. Descreva o mercado: clientes, tamanho estimado com fonte, concorrentes e fornecedores.
3. Defina o plano de marketing: produto, preço, praça e promoção com custo.
4. Monte o plano operacional: layout, capacidade, processos e equipe necessária.
5. Calcule o investimento total: fixo, capital de giro e despesas pré-operacionais.
6. Projete receitas e despesas mês a mês do primeiro ano em três cenários (pessimista, provável, otimista).
7. Calcule ponto de equilíbrio, lucratividade e prazo de retorno do investimento em cada cenário.
8. Liste riscos e o que fazer se o cenário pessimista acontecer; peça revisão de um contador antes de usar o plano.

## Exemplo

```text
Investimento total: R$ 85.000 (fixo 52.000; giro 25.000; pré-operacional 8.000)
Custos fixos mensais: R$ 14.000 | Margem de contribuição: 45%
Ponto de equilíbrio = 14.000 / 0,45 = R$ 31.111 de faturamento/mês
Cenário provável: R$ 42.000/mês -> lucro R$ 4.900 -> retorno em ~17 meses
Cenário pessimista: R$ 28.000/mês -> abaixo do equilíbrio -> plano B: reduzir horário
```

## Erros e alternativas

- Projeção só otimista: sempre três cenários.
- Capital de giro esquecido: a empresa quebra antes de vender o suficiente.
- Mercado sem fonte (todo mundo precisa): cite pesquisa ou dado público.
- Plano escrito para o banco e não usado: revise a cada trimestre com o real.

## Segurança

- Dados privados: dados pessoais e patrimônio dos sócios fora de versões compartilhadas.
- Permissões: plano com números só para sócios, contador e financiador.
- Valide a entrada (orçamentos e fontes) e a saída (contas conferidas por outra pessoa).
- Rollback: mantenha versões datadas e as premissas de cada uma.
- Revisão humana: tributos, tipo de empresa e crédito são decididos com contador; este procedimento não substitui assessoria.

## Aprovação

- [ ] Três cenários calculados.
- [ ] Capital de giro incluído.
- [ ] Ponto de equilíbrio e retorno.
- [ ] Revisão do contador.

## Colaboração

- `business-model-canvas` — para partir do modelo já testado.
- `spreadsheet-report` — para montar a planilha de projeções.

## Validação

- Reproduzível: mesmas premissas, mesmos resultados.
- Sucesso: decisão de abrir, adiar ou mudar tomada com números.
- Falha esperada: falta de capital de giro é apontada.
- Limites: projeção não é garantia; não invente tributos, confirme com contador.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** o negócio e as premissas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** a projeção tiver um só cenário.

## Referências

- [Sebrae: Plano de Negócio](https://sebrae.com.br/sites/PortalSebrae/conteudos/planodeneg%C3%B3cio) (consultado em 2026-12-14)
- [Sebrae: Como elaborar um plano de negócios (manual)](https://bibliotecas.sebrae.com.br/chronus/ARQUIVOS_CHRONUS/bds/bds.nsf/5f6dba19baaf17a98b4763d4327bfb6c/$File/2021.pdf)
- [Sebrae: Plano de negócios passo a passo](https://sebrae.com.br/empreendedores/conteudos/comecar/como-fazer-plano-de-negocios-passo-a-passo)
- Origem: conteúdo original EloNext, MIT.
