---
name: flutter-engineering
description: "Use para apps Flutter: widgets que reconstroem demais (const, divisão em widgets menores, estado no nível certo), escolha da gestão de estado pelas necessidades do app, listas com builder, platform channel para código nativo, atualização do SDK e de pacotes do pubspec com changelog lido, DevTools para medir quadros, flutter test e testes de integração em aparelho. Não use para app nativo iOS ou Android (ios-app-engineering, android-engineer) nem para a escolha geral de tecnologia (mobile-app-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · apps Flutter"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Engenharia Flutter

## Ativação

Use quando um app Flutter fica lento ao tocar ou rolar, quando o estado se espalha sem controle, quando é preciso chamar código nativo ou atualizar a versão do Flutter e dos pacotes.
Não use para apps nativos (`ios-app-engineering`, `android-engineer`) nem para React Native (`react-native-engineering`).

## Entrada

- Versão do Flutter e do Dart, `pubspec.yaml` e `pubspec.lock`.
- Tela afetada, aparelho e perfil do DevTools em modo profile.

## Procedimento

1. Meça em modo profile no aparelho, nunca em debug; abra o DevTools e veja quadros lentos e reconstruções.
2. Reduza reconstruções: widgets `const`, divida telas grandes em widgets menores e mantenha o estado o mais perto possível de quem o usa.
3. Escolha a gestão de estado pela necessidade (estado local, compartilhado, assíncrono); não troque de abordagem no meio sem motivo medido.
4. Listas longas com `ListView.builder`; imagens com tamanho de cache adequado.
5. Código nativo por platform channel (method channel) com contrato de mensagens versionado e erros tratados nos dois lados.
6. Atualize o SDK e os pacotes do pubspec em passos pequenos, lendo o changelog e rodando os testes a cada passo.
7. Teste com `flutter test` (unidade e widget) e testes de integração no aparelho.
8. Registre medições antes e depois.

## Exemplo

```dart
// só o contador reconstrói; o restante da tela fica const
class Placar extends StatelessWidget {
  const Placar({super.key, required this.pontos});
  final ValueListenable<int> pontos;
  @override
  Widget build(BuildContext context) => Column(children: [
        const Cabecalho(),
        ValueListenableBuilder<int>(
          valueListenable: pontos,
          builder: (_, valor, __) => Text('$valor pontos'),
        ),
      ]);
}
```

## Erros e alternativas

- Lento só em debug: meça em profile.
- setState no topo reconstrói a tela inteira: desça o estado.
- Pacote quebra após atualizar: versão maior sem ler o changelog; volte o lock e atualize em passos.
- Canal nativo sem resposta: método não registrado na plataforma ou nome divergente.

## Segurança

- Dados privados: não registre dados do usuário em logs; segredos ficam no armazenamento seguro da plataforma.
- Permissões: pacotes revisados (licença, manutenção, permissões nativas que adicionam).
- Valide a entrada (versões e perfil) e a saída (quadros medidos em profile e testes passando).
- Rollback: `pubspec.lock` anterior versionado; cada atualização em commit separado.

## Aprovação

- [ ] Medição em profile no aparelho.
- [ ] Reconstruções reduzidas onde importa.
- [ ] Pacotes atualizados com changelog lido.
- [ ] Testes de widget e integração passando.

## Colaboração

- `mobile-app-engineering` — para requisitos de loja e decisões comuns.
- `mobile-testing` — para matriz de aparelhos e testes de interface.

## Validação

- Reproduzível: mesma tela em modo profile com o DevTools aberto.
- Sucesso: quadros dentro do orçamento e menos reconstruções.
- Falha esperada: o teste de widget detecta texto errado quando o estado não atualiza.
- Limites: desempenho varia entre motores de renderização e aparelhos.

## Capacidades e verificação

- **Com terminal:** meça em modo profile no aparelho.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** a tela e seus widgets.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a melhoria só aparecer em debug.

## Referências

- [Flutter: Performance best practices](https://docs.flutter.dev/perf/best-practices) (consultado em 2026-12-14)
- [Flutter: Approaches to state management](https://docs.flutter.dev/data-and-backend/state-mgmt/options)
- [Flutter: Platform channels](https://docs.flutter.dev/platform-integration/platform-channels)
- [Flutter: Performance profiling](https://docs.flutter.dev/perf/ui-performance)
- Origem: conteúdo original EloNext, MIT.
