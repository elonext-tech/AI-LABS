---
name: competitive-research
description: "Use ao comparar produtos, estimar lacunas de uma funcionalidade ou priorizar melhorias antes de implementar."
---

# Pesquisa comparativa orientada à tarefa

## Ferramentas

Navegador autorizado, documentação de produto, histórico de versões e uma tabela Markdown. Use um perfil isolado quando a comparação exigir cadastro de teste.

## Procedimento

1. Defina a tarefa, o público, a plataforma e uma métrica observável. Registre o desempenho atual do produto sob análise.
2. Escolha referências com público e restrições comparáveis. Para cada recurso, anote URL, data UTC, plano, região e versão. Separe observação direta, alegação do fornecedor e inferência.
3. Reproduza a mesma jornada e os mesmos estados de erro com dados fictícios. Registre passos, barreiras de acessibilidade e custo por operação quando disponível.
4. Monte uma matriz por recurso com diferença, impacto, esforço, dependências e riscos. Aplique os mesmos critérios a todos. Recomende adotar, adaptar ou descartar e escreva um teste para a proposta prioritária.

## Exemplo

Para cadastro em celular, compare digitação, navegação por teclado e recuperação de e-mail inválido. Um critério útil é manter os demais campos preenchidos após o erro.

## Critérios de aprovação

Cada recomendação aponta para evidência datada, uma necessidade do usuário e um resultado verificável. A proposta tem identidade própria.

## Tratamento de erros

Se o acesso exigir assinatura ou conta indisponível, marque o comportamento como pendente. Se a interface divergir do manual, informe as duas versões com suas datas.

## Limitações

Não copie interface, ativos ou código protegido. Não extrapole de um teste local para a base de usuários. Não compre acesso.

## Referências oficiais

- [W3C, avaliação de acessibilidade](https://www.w3.org/WAI/test-evaluate/)
- [Google, métricas de experiência](https://web.dev/articles/vitals)
