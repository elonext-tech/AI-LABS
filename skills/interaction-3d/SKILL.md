---
name: interaction-3d
description: "Use para interação com cenas 3D na web: seleção de objetos por raycasting com pointer events, OrbitControls e limites de câmera, gestos de toque (girar, pinçar, arrastar) sem bloquear a rolagem da página, foco e controle por teclado, cursor e realce no objeto apontado, estado que o leitor de tela entende e alternativa 2D quando o 3D não carrega. Não use para montar a cena e o renderer (threejs-engineering) nem para experiências de realidade virtual (webxr-experiences)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos 3D · interação"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Interação em cenas 3D

## Ativação

Use quando o usuário precisa clicar ou tocar em partes de um modelo, quando um visualizador 3D prende a rolagem da página no celular, quando a câmera atravessa o objeto ou quando o 3D não pode ser usado por teclado e leitor de tela.
Não use para criar cena, luzes e renderer (`threejs-engineering`) nem para sessões de realidade virtual ou aumentada (`webxr-experiences`).

## Entrada

- O que pode ser selecionado ou manipulado e o que acontece depois.
- Dispositivos (mouse, toque, teclado) e onde o visualizador fica na página.

## Procedimento

1. Pointer events no canvas (`pointerdown`, `pointermove`, `pointerup`) para mouse, toque e caneta com um só código.
2. Raycasting: converta a posição do ponteiro para coordenadas normalizadas, teste só os objetos selecionáveis (lista ou camada), limite a frequência no `pointermove`.
3. Diferencie clique de arrasto por distância mínima, para girar a câmera não selecionar objetos sem querer.
4. Câmera: OrbitControls com limites de zoom, ângulo polar e alvo; amortecimento; botão de "voltar à vista inicial".
5. Toque: um dedo gira, dois pinçam e arrastam; a página continua rolando fora da área do visualizador; `touch-action` ajustado só no canvas e, no celular, interação ativada por toque explícito quando o visualizador ocupa a tela.
6. Teclado: o canvas ou os controles ao lado recebem foco visível; setas giram, `+` e `-` aproximam, Tab percorre as partes selecionáveis por uma lista no DOM.
7. Retorno: cursor de mão sobre selecionáveis, realce do objeto apontado e anúncio textual da seleção (região `aria-live`) para leitores de tela.
8. Alternativa: imagem estática ou lista das partes quando WebGL falha ou o usuário prefere; nada essencial só dentro do 3D.

## Exemplo

```javascript
const raycaster = new THREE.Raycaster();
const ponteiro = new THREE.Vector2();
let inicio = null;

canvas.addEventListener('pointerdown', (e) => { inicio = { x: e.clientX, y: e.clientY }; });
canvas.addEventListener('pointerup', (e) => {
  if (!inicio || Math.hypot(e.clientX - inicio.x, e.clientY - inicio.y) > 5) return; // foi arrasto
  const r = canvas.getBoundingClientRect();
  ponteiro.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
  raycaster.setFromCamera(ponteiro, camera);
  const [acerto] = raycaster.intersectObjects(selecionaveis, true);
  if (acerto) selecionar(acerto.object.userData.parte);   // também atualiza a lista e o aria-live
});

controles.minDistance = 1.5; controles.maxDistance = 6;
controles.maxPolarAngle = Math.PI * 0.49;                  // câmera não passa por baixo do chão
```

## Erros e alternativas

- Girar a câmera seleciona objetos: falta distinguir clique de arrasto.
- Página não rola no celular: `touch-action: none` em área grande.
- Seleção errada em tela de alta densidade: coordenadas do ponteiro sem o retângulo do canvas.
- Leitor de tela não sabe o que foi selecionado: estado só visual.

## Segurança

- Dados privados: não se aplica.
- Permissões: não se aplica; nenhuma permissão extra do navegador.
- Valide a entrada (objetos marcados como selecionáveis) e a saída (seleção refletida na lista e anunciada).
- Rollback: alternativa estática sempre disponível; desligar a interação não esconde conteúdo.

## Aprovação

- [ ] Clique e arrasto distinguidos.
- [ ] Limites de câmera e vista inicial.
- [ ] Rolagem da página preservada no celular.
- [ ] Teclado, foco e anúncio da seleção.

## Colaboração

- `threejs-engineering` — para cena, câmera e renderer.
- `accessibility-engineering` — para foco, teclado e leitores de tela.

## Validação

- Reproduzível: visualizador de teste com cinco partes selecionáveis em celular e computador.
- Sucesso: seleção correta por toque, mouse e teclado, e página rolando fora do visualizador.
- Falha esperada: arrastar 20 px não seleciona nada.
- Limites: gestos variam entre navegadores móveis; teste nos aparelhos-alvo.

## Capacidades e verificação

- **Com terminal:** teste ponteiro, toque e teclado na cena.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** a cena e os objetos clicáveis.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a interação depender só de mouse.

## Referências

- [Three.js: Raycaster](https://threejs.org/docs/pages/Raycaster.html) (consultado em 2026-12-14)
- [Three.js: OrbitControls](https://threejs.org/docs/pages/OrbitControls.html)
- [W3C: Pointer Events Level 3](https://www.w3.org/TR/pointerevents3/)
- [W3C WCAG 2.2: Keyboard (2.1.1)](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html)
- Origem: conteúdo original EloNext, MIT.
