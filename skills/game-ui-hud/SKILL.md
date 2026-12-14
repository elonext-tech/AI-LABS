---
name: game-ui-hud
description: "Use para a interface de jogos: HUD mínimo e legível sobre a ação, hierarquia do que importa agora, menu de pausa e configurações, navegação por gamepad com foco visível e ordem previsível, área segura em TVs e celulares com entalhe, escala da interface ajustável, feedback imediato de ações e estados, e textos traduzíveis. Não use para controles de jogo (game-input-controls) nem para interfaces de apps comuns (advanced-ui-ux)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · HUD"
  department: "games"
  reviewed: "2026-12-14"
---
# Interface e HUD de jogos

## Ativação

Use quando o HUD está poluído ou difícil de ler, ao fazer menus navegáveis por controle, ao adaptar a interface para TV e celular ou ao criar o menu de pausa e configurações.
Não use para mapeamento de botões (`game-input-controls`) nem para telas de aplicativos (`advanced-ui-ux`).

## Entrada

- Gênero, plataformas e distância da tela (TV, monitor, celular).
- Informações que o jogador precisa durante a ação.

## Procedimento

1. Liste o que a pessoa precisa saber em cada momento; o HUD mostra só isso, o resto vai para menus.
2. Posicione o HUD nos cantos e respeite a área segura de TVs e celulares.
3. Garanta texto legível: tamanho mínimo pela distância da tela, contraste e contorno sobre cenários variados.
4. Ofereça escala da interface e do texto nas configurações.
5. No gamepad, todo menu tem foco visível, ordem previsível, voltar consistente e nenhuma ação só com mouse.
6. Dê feedback imediato: som, animação curta e mudança de estado em cada ação.
7. Menu de pausa com retomar, opções, controles e sair, sem perder progresso.
8. Mantenha textos em arquivos de tradução e preveja textos mais longos.

## Exemplo

```gdscript
func _ready() -> void:
    $Menu/Retomar.grab_focus()                       # foco inicial para gamepad
    $Menu/Retomar.focus_neighbor_bottom = $Menu/Opcoes.get_path()
    $Menu/Opcoes.focus_neighbor_bottom = $Menu/Sair.get_path()

func _unhandled_input(evento: InputEvent) -> void:
    if evento.is_action_pressed("pausar"):
        get_tree().paused = not get_tree().paused
        visible = get_tree().paused
```

## Erros e alternativas

- HUD poluído: tudo na tela o tempo todo.
- Texto cortado na TV: fora da área segura.
- Menu preso no gamepad: foco sem vizinhos definidos.
- Texto ilegível em cenário claro: sem contorno ou fundo.

## Segurança

- Dados privados: nomes de jogadores exibidos conforme as preferências de privacidade.
- Permissões: não se aplica.
- Valide a entrada (textos e escalas) e a saída (menus navegáveis só com gamepad).
- Rollback: botão para restaurar configurações de interface.

## Aprovação

- [ ] HUD mínimo.
- [ ] Área segura.
- [ ] Navegação por gamepad.
- [ ] Escala de interface.

## Colaboração

- `game-accessibility` — para tamanho de texto e contraste.
- `typography-engineering` — para legibilidade.

## Validação

- Reproduzível: percorrer todos os menus só com gamepad.
- Sucesso: nenhum menu sem saída e textos legíveis na TV.
- Falha esperada: botão sem vizinho de foco aparece no teste.
- Limites: legibilidade depende do tamanho real da tela.

## Capacidades e verificação

- **Com terminal:** teste na TV, no celular e com gamepad.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o HUD e os menus.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o HUD esconder informação essencial.

## Referências

- [Godot Docs: Keyboard/Controller Navigation and Focus](https://docs.godotengine.org/en/stable/tutorials/ui/gui_navigation.html) (consultado em 2026-12-14)
- [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines)
- [Game Accessibility Guidelines: Basic](https://gameaccessibilityguidelines.com/basic/)
- Origem: conteúdo original EloNext, MIT.
