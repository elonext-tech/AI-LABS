---
name: self-verification
description: "Use para integrar resultados de uma tarefa complexa, revisar alegações de conclusão ou resolver uma falha antes da entrega."
---

# Verificação final por evidência

## Ferramentas

Especificação do usuário, comandos do projeto, registros atuais de execução e diff completo. Use revisão independente quando disponível e autorizada.

## Procedimento

1. Associe cada requisito ao arquivo ou comportamento esperado, ao método de verificação e ao critério objetivo. Registre a revisão e o ambiente.
2. Avalie G01 sintaxe, G02 build, G03 comportamento, G04 segurança, G05 responsividade, G06 design, G07 acessibilidade, G08 desempenho, G09 compatibilidade, G10 dependências, G11 dados, G12 autenticação, G13 custos, G14 regressão e G15 integridade.
3. Atribua APROVADO somente com evidência atual, REPROVADO para violação observada, PENDENTE para ausência de prova e NÃO APLICÁVEL com motivo. Confira se relatórios e artefatos correspondem à execução atual.
4. Para cada falha, investigue uma causa, faça uma correção delimitada e repita as verificações afetadas. Pare de repetir quando não houver nova hipótese ou mudança de ambiente. Continue os itens independentes.
5. Revise o diff procurando efeitos colaterais e uma entrada que contradiga a hipótese. Integre observações do revisor. Confronte o resumo final com as evidências, inclusive bloqueios.

## Exemplo

Se o navegador usou um provedor simulado, o fluxo visual pode passar em G03. O login externo continua PENDENTE em G12 até uma execução real autorizada.

## Critérios de aprovação

Cada exigência tem status e evidência ou justificativa. As pendências indicam impacto e próximo passo. A entrega relata a extensão real das verificações.

## Tratamento de erros

Se um pipeline mascarar uma saída não zero, execute diretamente o comando original e guarde seu status. Remova afirmações sem suporte.

## Limitações

A aprovação é específica ao requisito, à revisão e ao ambiente. Não converta testes ignorados em sucesso nem deduza cobertura de produção pela quantidade de testes.

## Referências oficiais

- [GitHub Actions, etapas e resultados](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)
- [Git diff](https://git-scm.com/docs/git-diff)
