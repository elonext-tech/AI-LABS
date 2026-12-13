---
name: mobile-app-engineering
description: "Use ao desenvolver ou corrigir aplicativos móveis nativos ou multiplataforma com permissões, ciclo de vida, armazenamento e empacotamento."
---

# Aplicativos móveis

## Quando usar

Use ao desenvolver ou corrigir aplicativos móveis nativos ou multiplataforma com permissões, ciclo de vida, armazenamento e empacotamento.

## Ferramentas

SDK e ferramentas de compilação fixados pelo projeto, simulador ou dispositivo de teste, registros sanitizados e perfilador da plataforma.

## Procedimento

1. Identifique plataforma, versões suportadas, variante, SDK, configuração de assinatura e dependências nativas. Consulte os comandos do projeto ou da integração contínua.
2. Mapeie a jornada nos estados de primeiro plano, pausa, restauração e encerramento. Identifique quais recursos precisam sobreviver e quais devem ser liberados.
3. Solicite permissões apenas ao usar o recurso. Preveja recusa, revogação e resposta tardia. Valide o contexto da sessão antes de aplicar o resultado assíncrono.
4. Teste rotação, teclado, fontes ampliadas, perda de conectividade e retorno ao aplicativo. Verifique consumo em repouso e liberação de sensores ou mídia.
5. Execute a compilação da variante solicitada. Leia o identificador, a versão e a assinatura no artefato final. Se houver dispositivo autorizado, instale e percorra a jornada real.

## Exemplo

Em um Android com Gradle Wrapper e módulo app, execute `./gradlew :app:testDebugUnitTest :app:assembleDebug` quando essas tarefas existirem. Para um fluxo de câmera, saia antes de responder ao pedido de permissão e confirme que a câmera continua desligada.

## Aprovação

O artefato corresponde à revisão, a recusa permite recuperação e a restauração não repete operações nem mantém recursos indevidos. Associe cada resultado ao dispositivo testado.

## Tratamento de erros

Se a compilação falhar, localize a primeira tarefa com erro e confira compatibilidade de SDK e ferramentas. Em conflito de assinatura, preserve a instalação existente e os dados.

## Limitações

Compilação não comprova funcionamento no aparelho. Sem hardware, identifique como pendentes os sensores, bateria e comportamento em segundo plano. Não distribua chaves ou publique em lojas.

## Referências oficiais

- [Ciclo de vida no Android](https://developer.android.com/guide/components/activities/activity-lifecycle)
- [Permissões no Android](https://developer.android.com/training/permissions/requesting)
- [Ciclo de vida no UIKit](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle)
- [Testes de integração em Flutter](https://docs.flutter.dev/testing/integration-tests)
