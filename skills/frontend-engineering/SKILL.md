---
name: frontend-engineering
description: "Use para implementar componentes interativos, navegação no cliente e sincronização entre estado da interface e dados remotos."
---

# Engenharia de interfaces

## Quando usar

Use para implementar componentes interativos, navegação no cliente e sincronização entre estado da interface e dados remotos.

## Ferramentas

Inspetor do navegador, monitor de rede, testes de componentes e verificador de tipos disponíveis no projeto. Use Playwright para fluxos que dependem de eventos reais.

## Procedimento

1. Localize a fonte de verdade de cada dado. Enumere eventos do usuário, entradas, saídas, estados de carregamento, sucesso, ausência, erro e cancelamento.
2. Escreva um teste que reproduza a transição relevante. Use papéis acessíveis e nomes visíveis para identificar elementos.
3. Implemente controles HTML nativos sempre que possível. Mantenha o estado local no menor componente responsável, derive valores calculáveis e preserve o foco após alterações.
4. Descarte respostas antigas com um identificador de solicitação ou AbortController. Libere assinaturas, temporizadores e observadores ao sair. Evite repetir mutações em cliques rápidos.
5. Inverta a ordem de duas respostas em teste, simule falha e nova tentativa e verifique voltar e avançar do navegador. Execute scripts existentes de tipos, lint e testes.

## Exemplo

Na pesquisa de produtos, solicite “cam” e depois “camisa”. Resolva “camisa” primeiro e confirme que a resposta tardia de “cam” não altera o resultado exibido.

## Aprovação

Cada evento válido produz a transição prevista. O foco permanece utilizável, a tentativa seguinte funciona e a desmontagem não deixa assinaturas ativas.

## Tratamento de erros

Se houver atualização duplicada, registre a sequência de eventos sem dados pessoais. Verifique listeners repetidos e efeitos sem limpeza antes de aplicar qualquer atraso artificial.

## Limitações

Cancelar a espera do navegador não desfaz uma operação processada pelo servidor. Para escritas críticas, combine o controle do botão com idempotência no servidor.

## Referências oficiais

- [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController)
- [Localizadores no Playwright](https://playwright.dev/docs/locators)
- [Histórico de navegação](https://developer.mozilla.org/en-US/docs/Web/API/History_API)
