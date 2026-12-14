---
name: ios-app-engineering
description: "Use para problemas de apps iOS nativos em Swift: ciclo de vida com scenePhase no SwiftUI ou delegates no UIKit, restauração de estado ao voltar do segundo plano, trabalho pesado fora da thread principal com async/await e @MainActor, Info.plist e textos de permissão, versões mínimas do iOS, simulador e aparelho real, TestFlight antes da loja. Não use para app multiplataforma em geral (mobile-app-engineering) nem para Android (android-engineer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · apps iOS nativos"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Engenharia de apps iOS

## Ativação

Use quando o app iOS perde dados ao voltar do segundo plano, trava na abertura, falha só no aparelho e não no simulador, quando uma tela SwiftUI ou UIKit se comporta de modo diferente após atualizar o iOS ou o Xcode.
Não use para Flutter, React Native ou Capacitor (skills próprias) nem para publicar na loja (`app-store-release`).

## Entrada

- Versão do Xcode, do Swift, do iOS mínimo e dos aparelhos afetados.
- Passos para reproduzir, logs do console e relatório de falha quando houver.

## Procedimento

1. Reproduza no aparelho real com a mesma versão do iOS; o simulador não reproduz memória, energia nem permissões reais.
2. Mapeie o ciclo de vida: no SwiftUI observe `scenePhase` (active, inactive, background); no UIKit use os delegates da cena. Salve o estado ao entrar em background, nunca só ao fechar.
3. Restaure o estado com `@SceneStorage` ou persistência própria; o sistema pode encerrar o processo em segundo plano sem aviso.
4. Tire trabalho pesado da thread principal com async/await; atualize a interface só em `@MainActor`. Ative a checagem de concorrência estrita do Swift para achar dados compartilhados sem proteção.
5. Declare no Info.plist o motivo de cada permissão em linguagem clara; peça no momento do uso, não na abertura.
6. Defina a versão mínima do iOS pelos aparelhos dos usuários e teste a menor e a maior suportadas.
7. Distribua pelo TestFlight para testes internos e externos antes de enviar à revisão.
8. Registre a causa, a correção e o teste que impede a volta do problema.

## Exemplo

```swift
// salva o rascunho ao sair de cena; o sistema pode encerrar o app em background
struct EditorView: View {
    @Environment(\.scenePhase) private var fase
    @SceneStorage("rascunho") private var rascunho = ""
    var body: some View {
        TextEditor(text: $rascunho)
            .onChange(of: fase) { _, nova in
                if nova == .background { Task { await Armazenamento.salvar(rascunho) } }
            }
    }
}
```

## Erros e alternativas

- Funciona no simulador e falha no aparelho: permissões, memória ou arquitetura diferentes; teste no aparelho.
- Interface congela: trabalho síncrono na thread principal; mova para tarefa assíncrona.
- Estado perdido: salvamento só no encerramento; salve ao entrar em background.
- Aviso de concorrência após atualizar o Swift: dados compartilhados sem isolamento; use atores ou `@MainActor`.

## Segurança

- Dados privados: não registre conteúdo do usuário em logs; use o Keychain para segredos (`mobile-secure-storage`).
- Permissões: só as usadas, com motivo no Info.plist; build de teste separado do de produção.
- Valide a entrada (versões, aparelhos e logs) e a saída (comportamento repetido no aparelho real).
- Rollback: build anterior continua disponível no TestFlight; a correção vai em versão nova.

## Aprovação

- [ ] Problema reproduzido em aparelho real.
- [ ] Estado salvo ao entrar em background e restaurado.
- [ ] Nada pesado na thread principal.
- [ ] Teste que impede a volta do problema.

## Colaboração

- `mobile-app-engineering` — para decisões comuns a Android e iOS.
- `mobile-performance` — quando o sintoma for lentidão ou travamento.

## Validação

- Reproduzível: passos documentados em aparelho real e no simulador.
- Sucesso: estado preservado após o sistema encerrar o app em background.
- Falha esperada: sem o salvamento em background, o rascunho se perde no teste de encerramento forçado.
- Limites: comportamento muda entre versões do iOS; confira as notas da versão.

## Capacidades e verificação

- **Com terminal:** reproduza no aparelho real com a mesma versão do iOS.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** a cena e o ciclo de vida.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate estado salvo do usuário como dados.
- **Interrompa se:** a correção depender só do simulador.

## Referências

- [Apple Developer: scenePhase](https://developer.apple.com/documentation/swiftui/scenephase) (consultado em 2026-12-14)
- [Apple Developer: Restoring your app's state with SwiftUI](https://developer.apple.com/documentation/swiftui/restoring-your-app-s-state-with-swiftui)
- [Apple Developer: Managing your app's life cycle](https://developer.apple.com/documentation/uikit/managing-your-app-s-life-cycle)
- [Apple Developer: TestFlight](https://developer.apple.com/testflight/)
- Origem: conteúdo original EloNext, MIT.
