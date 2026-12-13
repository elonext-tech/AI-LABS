---
name: firebase-engineering
description: Use para criar ou alterar fluxos de Firestore, Auth, regras de acesso, índices e funções Firebase sem tocar nos dados reais.
---

# Firebase em ambiente isolado

Ferramentas — CLI Firebase já fixada no projeto, SDK de teste das regras, Java compatível e executor de testes do repositório.

1. Leia firebase.json, mapeie coleções, consultas e atores. Diferencie Admin SDK, que ignora regras Firestore, do SDK do cliente. Desenhe uma tabela com papel, documento, operação e decisão esperada.
2. Se o projeto usa npm e possui emuladores configurados, confira a CLI com `npx --no-install firebase --version`. Em um perfil local sem credenciais de produção, execute `npx --no-install firebase emulators:exec --project demo-regressao --only auth,firestore "npm test"`. Ajuste o comando ao executor real. Configure a aplicação para usar somente os emuladores e o mesmo ID de demonstração.
3. Teste leitura do próprio documento, negação a outro usuário, anônimo e gravação de campos reservados. Simule submissão repetida e concorrência sobre dados descartáveis. Conte leituras por consulta e desconecte listeners ao sair.
4. Para funções privilegiadas, teste autorização diretamente no manipulador. Confirme que o identificador do recurso pertence ao usuário do token verificado.

**Aprovação.** A tabela coincide com as respostas, a escrita repetida conserva o estado e nenhuma operação atinge produção. Registre a quantidade de testes.

**Falhas e limites.** Pare se o SDK resolver o host real. Em caso de portas ocupadas, use portas locais livres e atualize a configuração de teste. O emulador não comprova índices, limites ou preços em produção.

[Emulator Suite](https://firebase.google.com/docs/emulator-suite) · [Testes de regras](https://firebase.google.com/docs/firestore/security/test-rules-emulator) · [Cotas](https://firebase.google.com/docs/firestore/quotas)
