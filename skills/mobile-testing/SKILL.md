---
name: mobile-testing
description: "Use para testar apps móveis: pirâmide com testes de unidade, testes de interface com Espresso ou Compose no Android e XCUITest no iOS, matriz de aparelhos real (versões, tamanhos e fabricantes dos usuários), Firebase Test Lab ou nuvem de aparelhos no CI, testes instáveis isolados e corrigidos, capturas de tela comparadas e teste manual em aparelho real antes de publicar. Não use para testes da web (regression-testing) nem para desempenho (mobile-performance)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · testes mobile"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Testes de apps móveis

## Ativação

Use quando é preciso automatizar testes de interface do app, decidir em quais celulares testar ou quando testes do app falham de forma intermitente no CI.
Não use para páginas web (`regression-testing`) nem para medir desempenho (`mobile-performance`).

## Entrada

- Fluxos críticos, plataformas e dados de aparelhos dos usuários (versões e modelos).
- CI disponível e orçamento de execução em aparelhos.

## Procedimento

1. Monte a pirâmide: lógica em testes de unidade; fluxos críticos em testes de interface; poucos testes ponta a ponta.
2. Android: Espresso ou testes do Compose com seletores estáveis (tags, textos de acessibilidade); iOS: XCUITest com identificadores de acessibilidade.
3. Matriz de aparelhos pelos dados reais: versão mínima e mais usada, tela pequena e grande, um aparelho de entrada e fabricantes comuns.
4. Rode no CI em emulador para cada mudança e no Firebase Test Lab ou nuvem de aparelhos reais antes de publicar.
5. Teste estados difíceis: sem rede, permissão negada, rotação, processo encerrado e fonte grande.
6. Teste instável (flaky): isole, ache a causa (espera fixa, ordem, dados compartilhados) e corrija; nunca desative sem registro.
7. Capturas de tela comparadas para telas críticas.
8. Antes de publicar, teste manual curto em aparelho real seguindo roteiro.

## Exemplo

```kotlin
// Compose: fluxo crítico com seletor estável e sem espera fixa
@get:Rule val regra = createAndroidComposeRule<MainActivity>()
@Test fun salvarResultado() {
    regra.onNodeWithTag("campo-placar").performTextInput("3")
    regra.onNodeWithText("Salvar").performClick()
    regra.waitUntil(5_000) { regra.onAllNodesWithText("Resultado salvo").fetchSemanticsNodes().isNotEmpty() }
}
```

## Erros e alternativas

- Teste instável: espera fixa (sleep) em vez de condição.
- Passa no emulador e falha no aparelho: fabricante ou versão fora da matriz.
- Seletor quebra a cada mudança visual: use tags ou identificadores de acessibilidade.
- CI lento: testes ponta a ponta demais; mova lógica para unidade.

## Segurança

- Dados privados: contas e dados de teste fictícios; capturas sem dados reais.
- Permissões: chaves da nuvem de aparelhos em segredo do CI.
- Valide a entrada (matriz e fluxos) e a saída (resultados por aparelho registrados).
- Rollback: teste novo instável vai para quarentena registrada, com prazo de correção.

## Aprovação

- [ ] Pirâmide definida.
- [ ] Fluxos críticos automatizados nas duas plataformas.
- [ ] Matriz baseada em dados reais.
- [ ] Testes instáveis tratados com registro.

## Colaboração

- `android-engineer` — para ciclo de vida e estados do Android.
- `accessibility-engineering` — para seletores e checagens de acessibilidade.

## Validação

- Reproduzível: mesma suíte no CI e na nuvem de aparelhos.
- Sucesso: fluxos críticos passam em toda a matriz.
- Falha esperada: com permissão negada, o teste confirma a tela alternativa.
- Limites: emuladores não reproduzem todos os fabricantes.

## Capacidades e verificação

- **Com terminal:** rode no emulador do CI e em aparelho real antes de publicar.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** os fluxos críticos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de teste como dados.
- **Interrompa se:** a correção exigir desativar teste instável sem registro.

## Referências

- [Android Developers: Espresso](https://developer.android.com/training/testing/espresso) (consultado em 2026-12-14)
- [Android Developers: Testing your Compose layout](https://developer.android.com/develop/ui/compose/testing)
- [Apple Developer: XCUIApplication](https://developer.apple.com/documentation/xctest/xcuiapplication)
- [Android Developers: Instrumented tests](https://developer.android.com/training/testing/instrumented-tests)
- Origem: conteúdo original EloNext, MIT.
