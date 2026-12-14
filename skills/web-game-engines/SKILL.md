---
name: web-game-engines
description: "Use para jogos 2D que rodam no navegador: escolha entre Phaser (motor completo), PixiJS (renderização) ou canvas próprio, sprite em atlas de textura, WebGL com fallback para canvas, tela de carregamento com progresso, escala para várias telas e densidades, controles de toque, áudio liberado após interação, pausa em aba oculta e tamanho do pacote controlado. Não use para o loop de atualização em si (game-loop) nem para desenho 2D sem jogo (canvas-2d-graphics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · jogos web"
  department: "games"
  reviewed: "2026-12-14"
---
# Motores de jogos para web

## Ativação

Use ao criar um jogo 2D de navegador, ao escolher entre Phaser e PixiJS, quando o jogo trava no celular ou quando demora a carregar.
Não use para passo fixo e interpolação (`game-loop`) nem para gráficos 2D fora de jogos (`canvas-2d-graphics`).

## Entrada

- Tipo de jogo, aparelhos-alvo e tamanho esperado de assets.
- Experiência da equipe com JavaScript e motores.

## Procedimento

1. Escolha: Phaser quando precisa de cenas, física simples, entrada e áudio prontos; PixiJS quando só precisa de renderização rápida; canvas próprio só para jogos muito simples.
2. Junte sprites num atlas de textura e use spritesheets para animação; menos trocas de textura.
3. Use WebGL e mantenha fallback para canvas onde fizer sentido.
4. Mostre tela de carregamento com progresso; carregue por fase, não tudo no início.
5. Configure escala (FIT ou RESIZE) e densidade de pixels limitada no celular.
6. Implemente controles de toque com áreas grandes e sem depender de hover.
7. Libere o áudio só depois da primeira interação; pause em visibilitychange.
8. Meça no celular real e controle o tamanho do pacote e dos assets.

## Exemplo

```javascript
class Carregamento extends Phaser.Scene {
  preload() {
    const barra = this.add.rectangle(160, 120, 1, 8, 0xffffff).setOrigin(0, 0.5);
    this.load.on('progress', (p) => barra.width = 300 * p);
    this.load.atlas('heroi', 'assets/heroi.png', 'assets/heroi.json');
  }
  create() { this.scene.start('Fase1'); }
}
new Phaser.Game({ type: Phaser.AUTO, width: 640, height: 360,
  scale: { mode: Phaser.Scale.FIT }, scene: [Carregamento] });
```

## Erros e alternativas

- Trava no celular: centenas de texturas soltas; use atlas.
- Tela preta longa: tudo carregado no início sem progresso.
- Sem som no iPhone: áudio antes da interação.
- Imagem borrada ou pesada: densidade de pixels sem limite.

## Segurança

- Dados privados: nenhum identificador pessoal em analytics do jogo sem consentimento.
- Permissões: bibliotecas fixadas e revisadas; CSP no site.
- Valide a entrada (assets e tamanho) e a saída (FPS e carregamento medidos no celular).
- Rollback: versão anterior publicada com cache por hash.

## Aprovação

- [ ] Motor escolhido com motivo.
- [ ] Atlas de textura.
- [ ] Carregamento com progresso.
- [ ] Toque e áudio testados no celular.

## Colaboração

- `game-loop` — para atualização em passo fixo.
- `canvas-2d-graphics` — para desenho 2D sem motor.

## Validação

- Reproduzível: mesma build medida no mesmo aparelho.
- Sucesso: carregamento e FPS dentro da meta no celular-alvo.
- Falha esperada: asset ausente aparece no carregamento, não no meio da fase.
- Limites: desempenho varia muito entre aparelhos.

## Capacidades e verificação

- **Com terminal:** rode no celular e meça memória de texturas.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o motor e os assets.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o jogo carregar tudo no início sem progresso.

## Referências

- [Phaser: Textures](https://docs.phaser.io/phaser/concepts/textures) (consultado em 2026-12-14)
- [Phaser: Loader](https://docs.phaser.io/phaser/concepts/loader)
- [PixiJS: Performance Tips](https://pixijs.com/8.x/guides/concepts/performance-tips)
- Origem: conteúdo original EloNext, MIT.
