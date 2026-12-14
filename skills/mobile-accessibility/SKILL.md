---
name: mobile-accessibility
description: "Use para apps acessíveis no Android e iOS: nomes para leitores de tela (contentDescription, accessibilityLabel), ordem de foco do TalkBack e do VoiceOver, alvos de toque de 48 dp no Android e 44 pontos no iOS, texto que cresce com Dynamic Type e escala de fonte do sistema sem quebrar o layout, contraste, movimento reduzido e teste com Accessibility Scanner e leitor de tela ligado. Não use para acessibilidade web (accessibility-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Mobile · acessibilidade mobile"
  department: "mobile"
  reviewed: "2026-12-14"
---
# Acessibilidade em apps móveis

## Ativação

Use quando o TalkBack ou o VoiceOver leem errado, quando a fonte grande do sistema quebra o layout ou quando botões são pequenos demais para tocar.
Não use para páginas web (`accessibility-engineering`).

## Entrada

- Telas e fluxos principais, plataforma e componentes usados.
- Relatos de usuários e resultados de ferramentas, se houver.

## Procedimento

1. Dê nome a todo controle sem texto: `contentDescription` no Android, `accessibilityLabel` no iOS; imagens decorativas ficam fora da leitura.
2. Agrupe elementos relacionados para o leitor ler uma vez (cartão de partida com times e placar).
3. Confira a ordem de foco do TalkBack e do VoiceOver nos fluxos principais.
4. Alvos de toque de pelo menos 48 dp (Android) e 44 pontos (iOS).
5. Texto escala com a fonte do sistema (sp no Android, Dynamic Type no iOS); teste na maior escala sem cortar nem sobrepor.
6. Contraste mínimo de 4,5:1 para texto; cor não é o único sinal.
7. Respeite movimento reduzido e não dependa de gestos complexos sem alternativa.
8. Teste com Accessibility Scanner, Accessibility Inspector e com o leitor de tela ligado, por uma pessoa.

## Exemplo

```kotlin
// Compose: cartão lido como um item, com nome completo e alvo mínimo
Row(
    modifier = Modifier
        .sizeIn(minHeight = 48.dp)
        .semantics(mergeDescendants = true) {}
        .clickable(onClickLabel = "abrir partida") { abrir(partida.id) }
) {
    Text(partida.casa); Text("${partida.golsCasa} a ${partida.golsFora}"); Text(partida.fora)
    Icon(Icons.Default.Star, contentDescription = "favorita")
}
```

## Erros e alternativas

- Leitor diz "botão" sem nome: falta contentDescription ou accessibilityLabel.
- Layout corta texto com fonte grande: altura fixa; use altura mínima.
- Foco pula de forma estranha: ordem do layout diferente da visual.
- Botão difícil de tocar: alvo menor que 48 dp ou 44 pontos.

## Segurança

- Dados privados: rótulos não leem dados sensíveis sem necessidade.
- Permissões: serviços de acessibilidade de terceiros não são exigidos para usar o app.
- Valide a entrada (telas e componentes) e a saída (fluxos concluídos com leitor de tela e fonte máxima).
- Rollback: correções de acessibilidade em commits pequenos por tela.

## Aprovação

- [ ] Todos os controles com nome.
- [ ] Alvos de toque mínimos.
- [ ] Layout íntegro na maior fonte.
- [ ] Fluxos principais testados com TalkBack e VoiceOver.

## Colaboração

- `accessibility-engineering` — para critérios WCAG e método de auditoria.
- `mobile-testing` — para automatizar checagens nos testes de interface.

## Validação

- Reproduzível: roteiro dos fluxos principais com leitor de tela e fonte máxima.
- Sucesso: pessoa completa os fluxos só com leitor de tela.
- Falha esperada: o Accessibility Scanner aponta alvo pequeno quando o tamanho é reduzido.
- Limites: ferramentas automáticas acham parte dos problemas; teste com pessoas.

## Capacidades e verificação

- **Com terminal:** percorra o fluxo com TalkBack e VoiceOver.
- **Sem terminal:** entregue comandos e código marcados como não executados em aparelho.
- **Sem navegação ou API:** sem aparelho, marque o teste como pendente em aparelho real.
- **Contexto limitado:** as telas principais.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a correção exigir esconder controles do leitor de tela.

## Referências

- [Android Developers: Make apps more accessible](https://developer.android.com/guide/topics/ui/accessibility/apps) (consultado em 2026-12-14)
- [Apple Developer: Accessibility](https://developer.apple.com/accessibility/)
- [Apple Developer: Scaling fonts automatically](https://developer.apple.com/documentation/uikit/scaling-fonts-automatically)
- Origem: conteúdo original EloNext, MIT.
