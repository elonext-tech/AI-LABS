---
name: android-engineer
description: "Use para problemas de ciclo de vida e estado em apps Android nativos (Kotlin/Java): app que perde o estado ao girar o celular, Activity e Fragment recriadas, morte do processo, ViewModel e SavedStateHandle, serviços em primeiro plano com foregroundServiceType, permissões por nível de API, WorkManager, targetSdk exigido pela Play e testes com adb. Não use para app multiplataforma em geral (mobile-app-engineering) nem para assinatura (android-signing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · Android nativo"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Ciclo de vida Android

## Ativação

Use quando o app perde estado ao girar ou voltar do segundo plano, o serviço da chamada é encerrado pelo sistema, uma permissão falha numa versão do Android ou o `targetSdk` precisa subir.
Não use para Flutter/React Native em geral (`mobile-app-engineering`), assinatura (`android-signing`) ou login Google (`udp-android-oauth-check`).

## Entrada

- `compileSdk`, `targetSdk`, `minSdk`, versões de AGP, Kotlin e bibliotecas AndroidX no Gradle.
- Componentes envolvidos: Activities, Fragments, ViewModels, Services, BroadcastReceivers, WorkManager.
- Aparelhos e versões do Android onde falha.

## Procedimento

1. Estado: dados de tela no `ViewModel` (sobrevive à rotação); dados mínimos para recriar a tela em `SavedStateHandle` (sobrevive à morte do processo); dados do usuário persistidos (Room, DataStore).
2. Teste a morte do processo: app em segundo plano e `adb shell am kill <pacote>`, depois volte pelo recentes; ou "Não manter atividades" nas opções do desenvolvedor.
3. Observação ligada ao ciclo de vida: `repeatOnLifecycle(Lifecycle.State.STARTED)` ou `collectAsStateWithLifecycle` no Compose; nada de coletar fluxos sem escopo.
4. Serviço em primeiro plano: a partir do Android 14 declare `foregroundServiceType` (por exemplo `camera`, `microphone`, `phoneCall`, `mediaProjection`) e a permissão `FOREGROUND_SERVICE_*` correspondente; inicie com notificação e só quando o usuário está usando o recurso.
5. Trabalho adiável ou garantido: WorkManager com restrições, não serviço permanente.
6. Permissões por nível de API: runtime para câmera e microfone; `POST_NOTIFICATIONS` (Android 13+); acesso a fotos parcial (Android 14+). Trate recusa e "não perguntar de novo".
7. `targetSdk`: a Play exige para apps novos e atualizações a API definida na data (desde 31/08/2026, Android 16, API 36); leia as mudanças de comportamento da versão (por exemplo edge-to-edge e voltar preditivo) antes de subir.
8. Teste rotação, multi-janela, troca de tema, idioma, segundo plano longo e morte do processo.

## Exemplo

```kotlin
class ChamadaViewModel(private val estado: SavedStateHandle) : ViewModel() {
  val salaId: StateFlow<String?> = estado.getStateFlow("salaId", null)
  fun entrar(id: String) { estado["salaId"] = id }
}
```

```sh
adb shell am kill com.exemplo.app   # com o app em segundo plano
adb shell dumpsys activity services com.exemplo.app | grep -i foreground
```

## Erros e alternativas

- `ForegroundServiceStartNotAllowedException`: início do serviço com o app em segundo plano; inicie a partir de ação do usuário ou use WorkManager.
- `MissingForegroundServiceTypeException`: tipo não declarado no manifesto (Android 14+).
- Estado volta vazio após morte do processo: estava só no `ViewModel`; mova a chave mínima para `SavedStateHandle`.

## Segurança

- Permissões: peça só o necessário, no momento de uso, com explicação; nada de permissões amplas por conveniência.
- Dados privados: não registre dados pessoais em Logcat; `allowBackup` conforme a política do app e exclusão de dados sensíveis do backup.
- Valide a entrada de Intents e deep links (componentes exportados só quando necessário, `android:exported` explícito) e a saída (dados enviados a outros apps).
- Mudança de `targetSdk` em branch separada, com testes de regressão e possibilidade de reverter a versão.

## Aprovação

- [ ] Estado preservado em rotação, segundo plano e morte do processo.
- [ ] Serviço em primeiro plano com tipo e permissão corretos no Android 14+.
- [ ] Recusa de permissão com caminho de recuperação.
- [ ] `targetSdk` atende à exigência atual da Play, com mudanças de comportamento testadas.

## Colaboração

- `android-signing` — quando o problema surgir só no build assinado de release.
- `webrtc-engineer` — quando o serviço em primeiro plano for de uma chamada.

## Validação

- Reproduzível: teste instrumentado ou roteiro com `adb shell am kill` e rotação.
- Sucesso: após a morte do processo, a tela volta à mesma sala.
- Falha esperada: com a sala só no `ViewModel`, a tela volta vazia.
- Limites: o emulador não reproduz todas as políticas de fabricantes que encerram apps em segundo plano.

## Capacidades e verificação

- **Com terminal:** rode adb am kill e volte pelo recentes.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** a Activity, o ViewModel e o manifesto.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate estado salvo do usuário como dados.
- **Interrompa se:** a correção exigir manter serviço permanente sem tipo declarado.

## Referências

- [Salvar estados da IU (Android)](https://developer.android.com/topic/libraries/architecture/saving-states)
- [Tipos de serviço em primeiro plano (Android)](https://developer.android.com/develop/background-work/services/fgs/service-types)
- [Requisito de API de destino da Play](https://developer.android.com/google/play/requirements/target-sdk)
- Origem: EloNext, MIT.
