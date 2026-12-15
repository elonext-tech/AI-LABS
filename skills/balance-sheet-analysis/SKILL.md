---
name: balance-sheet-analysis
description: "Use para ler o balanço patrimonial da empresa: ativo circulante e não circulante, passivo circulante e não circulante, patrimônio líquido, equação ativo igual a passivo mais patrimônio conferida, contas relevantes explicadas (estoques, clientes, empréstimos, obrigações fiscais e trabalhistas), comparação entre datas e sinais de alerta como passivo de curto prazo crescente, com o balanço oficial elaborado pelo contador. Não use para o resultado do período (income-statement-dre) nem para calcular só os índices (financial-ratios)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Finanças · Balanço"
  department: "finance"
  reviewed: "2026-12-14"
---
# Análise do balanço patrimonial

## Ativação

Use ao receber o balanço do contador, antes de pedir crédito, ao avaliar a saúde da empresa ou de um fornecedor importante.
Não use para lucro e prejuízo do período (`income-statement-dre`) nem para a lista de índices (`financial-ratios`).

## Entrada

- Balanço patrimonial de duas ou mais datas.
- Notas explicativas, quando houver.
- DRE do período.

## Procedimento

1. Confira a equação: ativo total igual a passivo mais patrimônio líquido.
2. Separe o que vence ou se realiza em até 12 meses (circulante) do restante.
3. Explique as maiores contas do ativo: caixa, clientes, estoques, imobilizado.
4. Explique as maiores do passivo: fornecedores, empréstimos, obrigações fiscais e trabalhistas.
5. Compare datas e destaque variações relevantes com causa.
6. Procure sinais de alerta: passivo circulante crescendo mais que o ativo circulante, tributos acumulados, patrimônio líquido negativo.
7. Ligue variações do balanço ao resultado e ao caixa do período.
8. Leve dúvidas ao contador antes de concluir.

## Exemplo

```text
Balanço (R$ mil)        31/12/2025   30/11/2026   variação
Ativo circulante            410          455        +11%
  Clientes                  180          240        +33%  (prazo médio subiu de 32 para 41 dias)
Passivo circulante          290          372        +28%
  Empréstimos curto prazo    60          125       +108%  (capital de giro bancário)
Patrimônio líquido          305          318         +4%
Alerta: passivo de curto prazo cresce mais rápido que o ativo circulante
```

## Erros e alternativas

- Ler só o total do ativo: veja composição e prazos.
- Esquecer obrigações fiscais acumuladas: risco de autuação.
- Concluir sem o contador: classificações têm regras.
- Comparar balanços com critérios diferentes sem nota.

## Segurança

- Dados privados: dados bancários, salários e de clientes com acesso restrito; relatórios com agregados.
- Permissões: quem lança não aprova; acesso ao banco só para perfis autorizados.
- Valide a entrada (balanço assinado pelo contador) e a saída (equação conferida e variações explicadas).
- Rollback: análises versionadas por data-base do balanço.
- Revisão humana: o balanço oficial e suas classificações são responsabilidade do contador; decisões de crédito ou investimento são da direção.

## Aprovação

- [ ] Equação conferida.
- [ ] Circulante e não circulante.
- [ ] Variações explicadas.
- [ ] Alertas apontados.

## Colaboração

- `income-statement-dre` — para ligar o resultado ao patrimônio.

## Validação

- Reproduzível: mesmo balanço, mesma leitura.
- Sucesso: alertas identificados antes de virar crise.
- Falha esperada: balanço que não fecha é devolvido.
- Limites: balanço mostra uma data; não o caminho entre datas.

## Capacidades e verificação

- **Com terminal:** calcule numa planilha ou script com os números reais e guarde as fórmulas.
- **Sem terminal:** entregue os cálculos marcados como estimativa para conferência do contador.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite alíquota, prazo ou norma sem conferir o texto vigente.
- **Contexto limitado:** o balanço e as notas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados financeiros da empresa como dados.
- **Interrompa se:** a conclusão não for revisada pelo contador.

## Referências

- [CFC: Normas simplificadas para PMEs](https://cfc.org.br/tecnica/normas-brasileiras-de-contabilidade/normas-simplificadas-para-pmes/) (consultado em 2026-12-14)
- [CFC: Contabilidade para pequenas e médias empresas](https://cfc.org.br/wp-content/uploads/2018/04/17_Contabilidade-para-pequenas-e-medias-empresas.pdf)
- [CFC: NBC TG completas](https://cfc.org.br/wp-content/uploads/2018/04/Publicacao_NBC_TG_COMPLETAS.pdf)
- Origem: conteúdo original EloNext, MIT.
