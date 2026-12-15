---
name: inventory-control
description: "Use para controlar o estoque de mercadorias e insumos: cadastro com código único, curva ABC por valor, estoque mínimo e ponto de pedido calculados com consumo médio e prazo do fornecedor, entradas e saídas registradas na hora, inventário rotativo, primeiro que vence primeiro que sai e giro e cobertura acompanhados. Não use para o fluxo de cotação e compra (purchasing-procurement) nem para estoque de recursos de nuvem."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Estoque"
  department: "business"
  reviewed: "2026-12-14"
---
# Controle de estoque

## Ativação

Use quando falta produto na hora da venda, quando sobra mercadoria parada ou vencida, quando o sistema não bate com a prateleira ou ao abrir loja ou depósito novo.
Não use para cotação e pedido de compra (`purchasing-procurement`) nem para relatórios em planilha genéricos (`spreadsheet-report`).

## Entrada

- Cadastro de itens e saídas dos últimos meses.
- Prazo de entrega de cada fornecedor.
- Saldo físico atual.

## Procedimento

1. Dê a cada item um código único e unidade de medida padrão.
2. Classifique pela curva ABC: A (cerca de 80% do valor consumido), B e C.
3. Calcule consumo médio diário a partir das saídas reais.
4. Defina estoque de segurança e ponto de pedido: consumo médio vezes prazo do fornecedor mais segurança.
5. Registre toda entrada (com nota) e saída (venda, perda, uso) no momento em que acontece.
6. Faça inventário rotativo: itens A todo mês, B a cada trimestre, C no semestre; ajuste com motivo.
7. Organize por validade (primeiro que vence, primeiro que sai) e registre perdas.
8. Acompanhe giro e cobertura em dias e reveja mínimos a cada trimestre.

## Exemplo

```text
Item: filtro de café 103 (curva A)
Consumo médio: 40 un/dia | Prazo do fornecedor: 6 dias
Estoque de segurança: 3 dias = 120 un
Ponto de pedido = 40 x 6 + 120 = 360 un
Saldo hoje: 340 -> abrir requisição de compra
Inventário rotativo (dez): sistema 352, físico 340 -> ajuste -12, motivo: avaria
```

## Erros e alternativas

- Ponto de pedido chutado: calcule com consumo e prazo reais.
- Ajuste de inventário sem motivo: esconde furtos e erros.
- Mesmo cuidado para todos os itens: priorize a curva A.
- Saídas registradas no fim do dia: o saldo fica errado durante as vendas.

## Segurança

- Dados privados: estoque não envolve dados pessoais; custos com acesso restrito.
- Permissões: só quem conta pode propor ajuste; aprovação por outra pessoa.
- Valide a entrada (nota e contagem) e a saída (saldo sistema igual ao físico após inventário).
- Rollback: ajustes registrados com motivo e reversíveis por lançamento contrário.
- Revisão humana: ajustes grandes e baixas por perda são aprovados pelo gestor e informados à contabilidade.

## Aprovação

- [ ] Curva ABC.
- [ ] Ponto de pedido calculado.
- [ ] Inventário rotativo.
- [ ] Ajustes com motivo e aprovação.

## Colaboração

- `purchasing-procurement` — para disparar a requisição no ponto de pedido.
- `spreadsheet-report` — para o relatório de giro e cobertura.

## Validação

- Reproduzível: mesmas saídas, mesmo ponto de pedido.
- Sucesso: menos rupturas e menos itens vencidos.
- Falha esperada: diferença de inventário sem motivo é bloqueada.
- Limites: regras fiscais de estoque são do contador.

## Capacidades e verificação

- **Com terminal:** calcule ponto de pedido e curva ABC numa planilha ou script com os dados reais.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** os itens e as movimentações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o ajuste de inventário não tiver motivo.

## Referências

- [Sebrae: Como dimensionar o seu estoque](https://respostas.sebrae.com.br/como-dimensionar-o-seu-estoque/) (consultado em 2026-12-14)
- [Sebrae: Organização e controle de estoque](https://polosebraeagro.sebrae.com.br/wp-content/uploads/2024/11/ORGANIZACAO-E-CONTROLE-DE-ESTOQUE.pdf)
- [Sebrae: Gestão de estoque para pequenas empresas](https://blog.rn.sebrae.com.br/gestao-de-estoque-para-pequenas-empresas/)
- Origem: conteúdo original EloNext, MIT.
