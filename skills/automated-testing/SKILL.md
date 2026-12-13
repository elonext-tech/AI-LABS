---
name: automated-testing
description: "Use para criar ou ampliar testes unitários, de integração ou ponta a ponta a partir de um requisito observável."
---

# Construção de testes automatizados

## Ferramentas

Executor já adotado, ferramentas de isolamento e, para web, navegador automatizado quando necessário. Prefira o runner nativo em projetos pequenos.

## Procedimento

1. Transforme cada requisito em cenário Dado, Quando e Então. Liste a resposta esperada, efeitos colaterais permitidos e invariantes. Inclua sucesso, limite e falha recuperável.
2. Escolha a camada mais barata que verifica o contrato. Use integração para fronteiras entre componentes e navegador para navegação, foco e eventos reais.
3. Escreva um caso que falhe pelo comportamento ausente. Controle dados, relógio e dependências externas. Isole cada teste e limpe somente os recursos que ele criou.
4. Implemente a mudança mínima se estiver no escopo. Rode o caso e a suíte relacionada. Confira a quantidade de testes, os códigos de saída e os artefatos gerados.

## Exemplo

Com Playwright, use localizadores por papel e nome para abrir um modal. Verifique foco inicial, fechamento por Escape e restauração do foco no botão que abriu o modal.

## Critérios de aprovação

Os testes detectam o defeito esperado, passam após a correção e executam de forma independente. Documente o comando de execução e as integrações simuladas.

## Tratamento de erros

Se um teste oscilar, substitua esperas fixas por uma condição observável e registre o trace sanitizado. Se o runner coletar zero casos, revise padrões de descoberta.

## Limitações

Um mock exercita o consumidor de um contrato. Mantenha a integração real pendente quando o provedor não tiver sido exercitado.

## Referências oficiais

- [Node.js Test Runner](https://nodejs.org/api/test.html)
- [Playwright, boas práticas](https://playwright.dev/docs/best-practices)
- [Vitest](https://vitest.dev/guide/)
