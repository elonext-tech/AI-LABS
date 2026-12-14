---
name: game-input-controls
description: "Use para controles de jogos: ação abstrata em vez de tecla fixa, remapear teclas e botões, gamepad com zona morta (dead zone), buffer de entrada e coyote time para precisão justa, toque com áreas grandes e controles virtuais, vibração opcional, ícones do controle em uso e salvamento das preferências. Não use para menus e foco da interface (game-ui-hud) nem para a revisão completa de acessibilidade (game-accessibility)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · controles"
  department: "games"
  reviewed: "2026-12-14"
---
# Controles e entrada em jogos

## Ativação

Use ao adicionar suporte a controle de videogame, ao permitir remapear, quando os pulos parecem injustos ou quando os controles por toque são ruins.
Não use para navegação de menus (`game-ui-hud`) nem para o conjunto de opções de acessibilidade (`game-accessibility`).

## Entrada

- Plataformas, dispositivos de entrada e gênero do jogo.
- Ações do jogo e controles atuais.

## Procedimento

1. Defina ações (pular, atacar, pausar) e ligue teclas e botões a elas; o código do jogo só conhece ações.
2. Permita remapear todas as ações e salve as preferências por jogador.
3. Leia o gamepad com zona morta nos analógicos e mapeamento padrão; teste vários controles.
4. Use buffer de entrada (aceitar o pulo apertado pouco antes de tocar o chão) e coyote time (pular logo após sair da borda).
5. No toque, use áreas grandes, posição ajustável e controles virtuais que não cobrem a ação.
6. Mostre os ícones do dispositivo em uso e troque quando a pessoa muda de dispositivo.
7. Vibração sempre opcional e com intensidade ajustável.
8. Teste a latência de entrada e leia a entrada no ponto certo do quadro.

## Exemplo

```javascript
const ZONA_MORTA = 0.2;
function lerEixo(v) { return Math.abs(v) < ZONA_MORTA ? 0 : v; }

let ultimoPedidoDePulo = -Infinity, ultimoNoChao = -Infinity;
function atualizar(agora, gamepad, noChao) {
  if (gamepad?.buttons[mapa.pular].pressed) ultimoPedidoDePulo = agora;
  if (noChao) ultimoNoChao = agora;
  const buffer = agora - ultimoPedidoDePulo < 120;      // ms
  const coyote = agora - ultimoNoChao < 100;
  if (buffer && coyote) { pular(); ultimoPedidoDePulo = -Infinity; }
}
```

## Erros e alternativas

- Personagem anda sozinho: analógico sem zona morta.
- Pulo ignorado na borda: sem coyote time.
- Não dá para jogar com uma mão: controles fixos sem remapear.
- Polegar cobre o inimigo: botões virtuais fixos no lugar errado.

## Segurança

- Dados privados: preferências de controle salvas localmente ou na conta, sem dados extras.
- Permissões: Gamepad API sem permissões especiais; vibração opcional.
- Valide a entrada (mapeamento de cada dispositivo) e a saída (ações disparadas como esperado).
- Rollback: botão para restaurar controles padrão.

## Aprovação

- [ ] Ações abstratas.
- [ ] Remapeamento salvo.
- [ ] Zona morta e buffer.
- [ ] Toque testado em celular.

## Colaboração

- `game-accessibility` — para opções de acessibilidade.
- `mobile-accessibility` — para toque acessível.

## Validação

- Reproduzível: sequência de entradas gravada reaplicada no teste.
- Sucesso: pulos na borda funcionam e remapeamento persiste.
- Falha esperada: duas ações na mesma tecla geram aviso.
- Limites: mapeamento de controles varia por navegador e sistema.

## Capacidades e verificação

- **Com terminal:** teste com teclado, gamepad e toque.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o mapa de ações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate preferências do jogador como dados.
- **Interrompa se:** o controle exigir tecla fixa sem remapeamento.

## Referências

- [MDN: Using the Gamepad API](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API) (consultado em 2026-12-14)
- [Godot Docs: Using InputEvent](https://docs.godotengine.org/en/stable/tutorials/inputs/inputevent.html)
- [MDN: Implementing controls using the Gamepad API](https://developer.mozilla.org/en-US/docs/Games/Techniques/Controls_Gamepad_API)
- Origem: conteúdo original EloNext, MIT.
