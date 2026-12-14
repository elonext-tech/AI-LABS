---
name: game-loop
description: "Use para estruturar o loop de jogos e simulações no navegador: requestAnimationFrame, atualização em passo fixo com acumulador, interpolação na renderização, limite contra a espiral da morte, pausa em aba oculta, entrada desacoplada, física determinística com semente e testes que repetem entradas em taxas de quadro diferentes. Não use para animação de interface (gsap-motion)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · loop e simulação"
  department: "games"
  reviewed: "2026-12-14"
---
# Loop de jogo e simulação

## Ativação

Use quando o jogo roda mais rápido em telas de 120/144 Hz, a física fica instável, o personagem atravessa paredes após uma pausa ou é preciso reproduzir partidas.
Não use para animações de interface (`gsap-motion`) nem para otimizar renderização 3D (`threejs-engineering`).

## Entrada

- Tipo de jogo (ação, física, turnos), taxa de simulação desejada (por exemplo 60 Hz) e se há rede ou replay.
- Motor ou biblioteca em uso (Phaser, Three.js, canvas puro) e como ela já gerencia o tempo.
- Requisitos de determinismo (replay, multiplayer com lockstep).

## Procedimento

1. Separe `update(dt)` (simulação, passo fixo) de `render(alpha)` (desenho, a cada quadro).
2. Acumulador: some o tempo real do quadro; enquanto acumulado ≥ passo, rode `update(passo)` e subtraia.
3. Espiral da morte: limite o tempo do quadro (por exemplo 250 ms) e o número de atualizações por quadro; descarte o excesso.
4. Interpolação: `alpha = acumulado / passo` mistura o estado anterior e o atual para desenhar sem tremor.
5. Aba oculta (`visibilitychange`): pause e, ao voltar, zere a referência de tempo para não simular minutos de uma vez.
6. Entrada: eventos guardam o estado dos controles; a simulação lê esse estado no início de cada passo.
7. Determinismo: gerador aleatório com semente própria, ordem estável de iteração, sem depender de `Date.now()` na simulação.
8. Testes: rode a simulação sem render com a mesma sequência de entradas simulando 30, 60 e 144 FPS; compare o estado final.

## Exemplo

```js
const PASSO = 1000 / 60; let anterior = performance.now(), acumulado = 0;
function quadro(agora) {
  acumulado += Math.min(agora - anterior, 250); anterior = agora;
  let passos = 0;
  while (acumulado >= PASSO && passos++ < 5) { estadoAnterior = copiar(estado); atualizar(estado, PASSO); acumulado -= PASSO; }
  desenhar(estadoAnterior, estado, acumulado / PASSO);
  requestAnimationFrame(quadro);
}
document.addEventListener('visibilitychange', () => { if (!document.hidden) anterior = performance.now(); });
requestAnimationFrame(quadro);
```

## Erros e alternativas

- Velocidade diferente por monitor: movimento multiplicado por quadro em vez de por tempo; use o passo fixo.
- Objetos atravessam paredes: passo grande ou velocidade alta; reduza o passo ou use detecção contínua.
- Replays divergem: aleatoriedade sem semente ou ordem de iteração instável.

## Segurança

- Permissões: nenhuma especial; gamepad e tela cheia só após ação do usuário.
- Dados privados: replays e telemetria sem identificação pessoal e com consentimento.
- Valide a entrada (comandos dentro do esperado, especialmente em multiplayer, onde o servidor é a autoridade) e a saída (estado final igual entre taxas de quadro).
- Guarde a versão do loop anterior para reverter se a física mudar o comportamento de fases existentes.

## Aprovação

- [ ] Mesma velocidade de jogo a 30, 60 e 144 FPS.
- [ ] Sem espiral da morte após pausa ou aba oculta.
- [ ] Renderização suave com interpolação.
- [ ] Simulação reproduzível com semente e entradas gravadas.

## Colaboração

- `motion-performance` — quando o desenho de cada quadro estourar o orçamento.

## Validação

- Reproduzível: teste que executa a simulação com a mesma lista de entradas em três taxas de quadro.
- Sucesso: posições finais iguais dentro da tolerância.
- Falha esperada: multiplicar o movimento por quadro faz a posição a 144 FPS ser mais que o dobro da de 60 FPS.
- Limites: ponto flutuante pode divergir entre plataformas; lockstep entre aparelhos diferentes exige aritmética controlada.

## Capacidades e verificação

- **Com terminal:** rode em monitores de 60 e 144 Hz e compare a velocidade.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o loop e o passo fixo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o movimento depender da taxa de quadros.

## Referências

- [requestAnimationFrame (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame)
- [Page Visibility API (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
- [Anatomia de um videogame (MDN)](https://developer.mozilla.org/en-US/docs/Games/Anatomy)
- Origem: EloNext, MIT.
