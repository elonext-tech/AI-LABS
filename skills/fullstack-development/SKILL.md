---
name: fullstack-development
description: "Use quando uma funcionalidade atravessa interface, serviço e persistência e precisa ser entregue e verificada de ponta a ponta."
---

# Desenvolvimento integrado

## Quando usar

Use quando uma funcionalidade atravessa interface, serviço e persistência e precisa ser entregue e verificada de ponta a ponta.

## Ferramentas

Cliente HTTP, ambiente local do serviço, banco de teste, logs sanitizados e ferramenta de automação de navegador. Consulte os manifestos antes de definir comandos.

## Procedimento

1. Desenhe o caminho da ação do usuário até a resposta persistida. Liste limites de confiança, versões em uso, possíveis efeitos externos e o ponto de reversão.
2. Especifique um cenário de sucesso e outro de recusa no formato Dado, Quando, Então. Defina corpo, tipos, códigos, permissões e impacto sobre clientes antigos.
3. Crie dados isolados e um teste que leia o resultado por uma nova sessão. Registre o estado inicial para distinguir falha prévia de regressão.
4. Entregue uma alteração vertical pequena. Se o esquema mudar, adicione primeiro os campos compatíveis, implante a leitura tolerante e só depois passe a escrever o formato novo.
5. Execute o fluxo completo, recarregue o cliente e confira o resultado na persistência. Simule indisponibilidade temporária e resposta atrasada. Verifique a versão anterior do cliente contra o novo serviço.

## Exemplo

Dado um usuário editor, quando altera o título de um documento, então a listagem recarregada exibe o novo título. Repita com um leitor e confirme a recusa do servidor e o valor inalterado.

## Aprovação

O estado exibido coincide com o persistido após recarga, a autorização é aplicada pelo serviço e a recuperação de falha não duplica efeitos.

## Tratamento de erros

Isole a primeira divergência entre evento, requisição, resposta e armazenamento pelo identificador de correlação. Corrija essa camada e repita tanto o cenário que falhou quanto o de sucesso.

## Limitações

Use dados sintéticos em ambiente isolado. Diferencie dependências simuladas das integrações efetivamente executadas e não envie mensagens reais durante testes locais.

## Referências oficiais

- [OpenAPI](https://spec.openapis.org/oas/latest.html)
- [Playwright para APIs](https://playwright.dev/docs/api-testing)
- [Princípios de autorização da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
