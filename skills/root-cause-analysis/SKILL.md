---
name: root-cause-analysis
description: "Use quando um defeito recorrente, intermitente ou distribuído exigir distinguir a causa do sintoma."
---

# Diagnóstico da causa de uma falha

## Ferramentas

Logs sanitizados, depurador, rastros de rede autorizados, Git e executor de testes do projeto.

## Procedimento

1. Registre entrada mínima, saída esperada e observada, revisão, versões e frequência. Preserve ambiente e dados originais.
2. Divida o caminho em fronteiras observáveis. Correlacione chamadas por identificador temporário sem registrar dados privados. Localize a primeira divergência.
3. Ordene hipóteses por evidência. Para cada uma, descreva uma previsão e um experimento que possa refutá-la. Altere uma variável por vez, com controle negativo.
4. Registre a causa demonstrada e crie um teste que falhe pelo motivo original. Corrija no ponto responsável. Repita nas mesmas condições e também com entradas vizinhas.

## Exemplo

Uma busca exibe resultados antigos quando duas chamadas terminam em ordem inversa. Controle a ordem de resolução com duas promessas, teste as duas ordens e verifique se só a última consulta atualiza a tela.

## Critérios de aprovação

O teste reproduz a falha anterior, passa com a correção e preserva o caso de controle. A explicação liga uma condição verificável ao efeito observado.

## Tratamento de erros

Se o defeito for intermitente, repita um lote limitado e registre falhas por tentativas. Sem reprodução, identifique qual observação falta e não declare causa confirmada.

## Limitações

Evite alternar revisões em árvore com trabalho local. Use git bisect apenas em contexto descartável compatível com a tarefa. Correlação temporal sozinha não demonstra causalidade.

## Referências oficiais

- [Git bisect](https://git-scm.com/docs/git-bisect)
- [Chrome DevTools, rede](https://developer.chrome.com/docs/devtools/network/)
