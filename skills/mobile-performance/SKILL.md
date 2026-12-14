---
name: mobile-performance
description: "Use para medir e corrigir desempenho de apps: tempo de inicialização (frio, morno e quente), ANR e thread principal bloqueada, quadros lentos na rolagem, memória e bateria, com Macrobenchmark e Baseline Profile no Android, Perfetto para rastros e Instruments no iOS, sempre em build de release em aparelho de entrada. Não use para desempenho da web (performance-engineering) nem para animações (motion-performance)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · desempenho mobile"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Desempenho de apps móveis

## Ativação

Use quando o app demora para abrir, trava ou mostra ANR, quando a rolagem engasga ou a bateria some.
Não use para páginas web (`performance-engineering`) nem para custo de animações web (`motion-performance`).

## Entrada

- Sintoma, tela e aparelhos (inclua um de entrada).
- Build de release e métricas do Android vitals ou do App Store Connect.

## Procedimento

1. Meça em build de release no aparelho de entrada; debug distorce tudo.
2. Inicialização: meça frio, morno e quente com Macrobenchmark (Android) ou Instruments (iOS); adie inicializações que a primeira tela não usa.
3. ANR: ache o bloqueio da thread principal (disco, rede, trava) pelo rastro no Perfetto ou pelo relatório do vitals; mova o trabalho para segundo plano.
4. Quadros: grave um rastro durante a rolagem e identifique layout, imagens grandes ou trabalho por quadro.
5. Android: gere e publique Baseline Profile para os caminhos críticos e meça o ganho.
6. Memória: procure vazamentos de telas e imagens; bateria: trabalho em segundo plano e localização desnecessários.
7. Defina orçamentos (por exemplo inicialização fria abaixo de 1 s no aparelho de referência) e um teste que falhe quando piorar.
8. Compare antes e depois com o mesmo aparelho e o mesmo roteiro.

## Exemplo

```kotlin
// Macrobenchmark: inicialização fria com e sem Baseline Profile
@RunWith(AndroidJUnit4::class)
class InicioBenchmark {
    @get:Rule val regra = MacrobenchmarkRule()
    @Test fun inicioFrio() = regra.measureRepeated(
        packageName = "br.exemplo.placar",
        metrics = listOf(StartupTimingMetric()),
        iterations = 10,
        startupMode = StartupMode.COLD,
        compilationMode = CompilationMode.Partial()
    ) { pressHome(); startActivityAndWait() }
}
```

## Erros e alternativas

- Rápido no celular do desenvolvedor: meça no aparelho de entrada.
- ANR ao abrir: leitura de disco ou rede na thread principal.
- Rolagem engasga: imagens decodificadas em tamanho cheio.
- Ganho não aparece: Baseline Profile não incluído no build publicado.

## Segurança

- Dados privados: rastros podem conter dados da tela; use contas de teste.
- Permissões: ferramentas de medição só em builds de teste.
- Valide a entrada (aparelho, build e roteiro) e a saída (medições repetidas com variação registrada).
- Rollback: cada otimização em commit separado com medição; reverter se piorar.

## Aprovação

- [ ] Medição em release no aparelho de entrada.
- [ ] Causa identificada por rastro.
- [ ] Orçamento definido com teste.
- [ ] Antes e depois comparados.

## Colaboração

- `android-engineer` — para ciclo de vida e trabalho em segundo plano.
- `performance-engineering` — para método geral de medição.

## Validação

- Reproduzível: mesmo roteiro, aparelho e build, 10 repetições.
- Sucesso: mediana dentro do orçamento e sem ANR novo.
- Falha esperada: com leitura de disco na thread principal, o StrictMode acusa.
- Limites: resultados variam com temperatura e bateria do aparelho.

## Capacidades e verificação

- **Com terminal:** meça em build de release no aparelho de entrada.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** a inicialização e a tela lenta.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a medição vier só de debug.

## Referências

- [Android Developers: App startup time](https://developer.android.com/topic/performance/vitals/launch-time) (consultado em 2026-12-14)
- [Android Developers: ANRs](https://developer.android.com/topic/performance/vitals/anr)
- [Android Developers: Baseline Profiles](https://developer.android.com/topic/performance/baselineprofiles/overview)
- [Apple Developer: Reducing your app's launch time](https://developer.apple.com/documentation/xcode/reducing-your-app-s-launch-time)
- Origem: conteúdo original EloNext, MIT.
