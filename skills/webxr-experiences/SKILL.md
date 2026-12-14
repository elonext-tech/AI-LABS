---
name: webxr-experiences
description: "Use para experiências de realidade virtual e aumentada no navegador com WebXR: botão de entrar em VR ou AR só quando há suporte (navigator.xr.isSessionSupported), sessões immersive-vr e immersive-ar iniciadas por gesto do usuário em HTTPS, espaços de referência, controles e mãos, hit test para posicionar objetos no mundo real, conforto (taxa de quadros, sem mover a câmera à força), permissões e alternativa sem XR. Não use para interação 3D comum na tela (interaction-3d) nem para apps nativos de AR."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos 3D · WebXR"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Experiências WebXR

## Ativação

Use quando um site 3D precisa de um botão "Entrar em VR" ou "Ver no seu espaço", quando um objeto deve ser posicionado no chão real com AR, quando a experiência enjoa as pessoas ou quando não funciona em certos aparelhos.
Não use para visualizadores 3D comuns na tela (`interaction-3d`) nem para AR em apps nativos.

## Entrada

- Objetivo da experiência, aparelhos-alvo (óculos, celulares) e o que acontece sem suporte.
- Cena 3D existente e meta de quadros do aparelho.

## Procedimento

1. Página em HTTPS; detecte suporte com `navigator.xr?.isSessionSupported('immersive-vr' | 'immersive-ar')` e mostre o botão só quando houver suporte.
2. Inicie a sessão a partir de um gesto do usuário (clique no botão), pedindo recursos opcionais (`hit-test`, `hand-tracking`) como opcionais quando não forem essenciais.
3. Espaço de referência adequado: `local-floor` para ficar de pé, `bounded-floor` para andar em área delimitada, `local` para sentado.
4. Entrada: controles e mãos pelos eventos de seleção (`select`, `squeeze`) e raios do controle; não dependa de botões específicos de um aparelho.
5. AR: hit test para posicionar o objeto em superfícies reais, com retículo e confirmação; escala real do objeto.
6. Conforto: mantenha a taxa de quadros do aparelho, nunca mova ou gire a câmera sem ação da pessoa, teletransporte ou movimento suave com opção de vinheta, texto grande e legível.
7. Desempenho: orçamento menor que no computador (cena renderizada duas vezes), poucas luzes com sombra, texturas comprimidas.
8. Encerramento e alternativa: botão para sair, tratamento de `end` e da perda de foco; quem não tem XR vê o mesmo conteúdo em 3D na tela.

## Exemplo

```javascript
const botao = document.querySelector('#entrar-ar');
if (await navigator.xr?.isSessionSupported('immersive-ar')) {
  botao.hidden = false;
  botao.addEventListener('click', async () => {
    const sessao = await navigator.xr.requestSession('immersive-ar', {
      requiredFeatures: ['local-floor'], optionalFeatures: ['hit-test', 'dom-overlay'],
      domOverlay: { root: document.querySelector('#painel-ar') },
    });
    renderer.xr.setReferenceSpaceType('local-floor');
    await renderer.xr.setSession(sessao);
    sessao.addEventListener('end', voltarParaVisualizadorNaTela);
  });
}
```

## Erros e alternativas

- Botão não faz nada: página sem HTTPS ou sessão pedida fora de um gesto.
- Pessoas enjoam: queda de quadros ou câmera movida pelo código.
- Objeto flutuando em AR: sem hit test ou escala errada.
- Funciona só em um aparelho: código preso a botões de um controle específico.

## Segurança

- Dados privados: câmera e mapa do ambiente são sensíveis; não grave nem envie dados do ambiente sem consentimento explícito.
- Permissões: peça só os recursos necessários, como opcionais quando possível; explique antes de pedir.
- Valide a entrada (suporte detectado e recursos concedidos) e a saída (sessão encerrada libera câmera e sensores).
- Rollback: o visualizador na tela continua sendo o caminho principal; desligar o botão de XR não remove conteúdo.

## Aprovação

- [ ] HTTPS, detecção de suporte e sessão iniciada por gesto.
- [ ] Taxa de quadros do aparelho mantida.
- [ ] Nenhum movimento de câmera forçado.
- [ ] Alternativa sem XR.

## Colaboração

- `threejs-engineering` — para cena, renderer e integração com `renderer.xr`.
- `interaction-3d` — para a experiência na tela que serve de alternativa.

## Validação

- Reproduzível: aparelho de VR e celular com AR, mais o emulador de WebXR no computador.
- Sucesso: entrar, posicionar o objeto e sair sem queda de quadros nos aparelhos-alvo.
- Falha esperada: em navegador sem suporte, o botão não aparece e o visualizador funciona.
- Limites: suporte a AR e recursos como mãos varia muito entre aparelhos e navegadores.

## Capacidades e verificação

- **Com terminal:** teste em aparelho XR real ou no emulador e declare qual.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem aparelho XR, use o emulador e marque como não testado em hardware.
- **Contexto limitado:** a sessão e a cena.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate imagem da câmera em AR como dados.
- **Interrompa se:** a experiência precisar mover a câmera sem ação da pessoa.

## Referências

- [W3C: WebXR Device API](https://www.w3.org/TR/webxr/) (consultado em 2026-12-14)
- [W3C: WebXR Hit Test Module](https://www.w3.org/TR/webxr-hit-test-1/)
- [Three.js: WebXRManager](https://threejs.org/docs/pages/WebXRManager.html)
- [MDN: WebXR Device API](https://developer.mozilla.org/en-US/docs/Web/API/WebXR_Device_API)
- Origem: conteúdo original EloNext, MIT.
