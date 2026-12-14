---
name: mobile-app-engineering
description: "Use para desenvolver, testar e levar até a publicação apps móveis nativos ou multiplataforma (Android, iOS, Flutter, React Native, Capacitor), do código à Play Store e à App Store: versões de SDK, ciclo de vida, permissões, armazenamento seguro, offline, deep links, notificações, acessibilidade, testes em aparelho real e requisitos de loja (targetSdk, privacidade, Data safety, App Privacy). Não use para detalhes nativos do Android (android-engineer) nem para faixas e lançamento gradual (app-store-release)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · apps multiplataforma"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Aplicativos móveis

## Ativação

Use para criar ou corrigir um app móvel, preparar publicação nas lojas ou quando o app falha com permissões, segundo plano, rede ou armazenamento.
Não use para ciclo de vida e serviços nativos do Android em profundidade (`android-engineer`), assinatura (`android-signing`) ou chamadas (`webrtc-engineer`).

## Entrada

- Plataforma e framework com versões (Gradle/AGP, Xcode e iOS SDK, Flutter, React Native, Capacitor) e os comandos do projeto ou do CI.
- Versões mínimas suportadas, aparelhos-alvo e lojas de destino.
- Recursos usados: câmera, localização, notificações, arquivos, pagamentos, login.

## Procedimento

1. Ciclo de vida: mapeie primeiro plano, segundo plano, suspensão, encerramento e restauração; o que sobrevive e o que é liberado (câmera, sensores, conexões).
2. Permissões: pedir no momento de uso, com explicação; tratar recusa, recusa permanente, revogação nas configurações e resposta que chega depois de o usuário sair da tela.
3. Armazenamento: segredos no Keystore (Android) ou Keychain (iOS), nunca em preferências em texto; dados do usuário com política de backup definida.
4. Rede e offline: tempo limite, nova tentativa com backoff, fila local para ações offline e indicação clara de estado.
5. Deep links: App Links (Android) e Universal Links (iOS) verificados; valide os parâmetros recebidos.
6. Notificações: permissão (Android 13+ e iOS), canais no Android, conteúdo sem dados sensíveis na tela bloqueada.
7. Acessibilidade e adaptação: fonte ampliada, leitor de tela (TalkBack, VoiceOver), alvos de toque de 48 dp/44 pt, modo escuro, rotação, teclado.
8. Lojas: `targetSdk` exigido pela Play na data, formulário Data safety, App Privacy da Apple e manifesto de privacidade, política de exclusão de conta quando houver contas.
9. Desempenho: listas longas virtualizadas (RecyclerView, LazyColumn, FlatList ou FlashList) com itens estáveis; imagens no tamanho exibido; animações em transformação e opacidade.
10. Teste em aparelho real: perda de rede, retorno ao app, permissão negada, pouco espaço, aparelho mais fraco.

## Exemplo

```sh
./gradlew :app:testDebugUnitTest :app:assembleDebug     # Android, se as tarefas existirem
flutter test && flutter build apk --debug               # Flutter
npx --no-install cap sync android                       # Capacitor, após o build web
```

Fluxo de câmera: saia do app antes de responder ao pedido de permissão; ao voltar, a câmera continua desligada e a tela oferece tentar de novo.

## Erros e alternativas

- Build falha: localize a primeira tarefa com erro e confira compatibilidade de SDK, plugin e ferramentas.
- Funciona no emulador e não no aparelho: permissões do fabricante, economia de bateria ou arquitetura nativa diferente.
- Sem aparelho de uma plataforma: marque sensores, bateria e segundo plano como pendentes.

## Segurança

- Permissões: apenas as necessárias, justificadas no formulário da loja; publicar exige autorização.
- Dados privados: Keystore/Keychain para segredos, nada sensível em logs, notificações ou capturas; Data safety e App Privacy coerentes com o código (LGPD).
- Valide a entrada (deep links, dados de outros apps, respostas da API) e a saída (dados compartilhados com outros apps e SDKs de terceiros).
- Migrações de dados locais com versão e caminho de reversão; não apague dados do usuário em atualização.

## Aprovação

- [ ] Jornada principal testada em aparelho real de cada plataforma-alvo.
- [ ] Recusa e revogação de permissões com recuperação.
- [ ] Segredos em armazenamento seguro; formulários de privacidade coerentes.
- [ ] Requisitos de loja da data conferidos (`targetSdk`, privacidade).

## Colaboração

- `android-engineer` — para ciclo de vida, serviços e `targetSdk` no Android.
- `android-signing` — para o build de release.
- `accessibility-engineering` — para leitores de tela e tamanhos.

## Validação

- Reproduzível: roteiro de teste em aparelho com os casos de permissão, rede e segundo plano.
- Sucesso: recusa da câmera leva a uma tela de recuperação e nenhuma câmera fica ligada.
- Falha esperada: um token salvo em preferências comuns é apontado na revisão e recusado.
- Limites: compilar não prova funcionamento; sensores e bateria exigem aparelho real.

## Capacidades e verificação

- **Com terminal:** rode o app em aparelho real com rede cortada e permissão negada.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** o módulo afetado e o manifesto.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados locais do usuário como dados.
- **Interrompa se:** a solução exigir segredo de servidor no app.

## Referências

- [Permissões no Android](https://developer.android.com/training/permissions/requesting)
- [Ciclo de vida do app no iOS (Apple)](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle)
- [Seção Data safety (Play)](https://support.google.com/googleplay/android-developer/answer/10787469)
- Origem: EloNext, MIT. Comparada com vercel-labs/agent-skills `react-native-skills`, sem cópia.
