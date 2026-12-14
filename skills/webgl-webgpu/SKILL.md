---
name: webgl-webgpu
description: "Use para escolher e inicializar o caminho de renderização na GPU (WebGPU ou WebGL 2) com alternativa: navigator.gpu, requestAdapter e requestDevice com limites e recursos, device.lost, webglcontextlost e webglcontextrestored, tamanho do canvas com devicePixelRatio, limites de textura e recuperação sem loops duplicados. Não use para montar cenas Three.js (threejs-engineering) nem para escrever shaders (shader-development)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "3D · APIs de GPU"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Seleção e robustez do caminho de renderização

## Ativação

Use quando for preciso decidir entre WebGPU e WebGL, quando o canvas fica preto após suspender o aparelho ou trocar de GPU, ou quando a inicialização falha em alguns aparelhos.
Não use para cenas, câmeras e materiais (`threejs-engineering`) nem para escrever shaders (`shader-development`).

## Entrada

- Efeito necessário e se ele precisa de compute shaders ou recursos só do WebGPU.
- Navegadores e aparelhos-alvo; contexto seguro (HTTPS ou localhost) para WebGPU.
- Experiência equivalente sem GPU (imagem, vídeo ou HTML).

## Procedimento

1. Detecção real: `navigator.gpu` não basta; peça `requestAdapter()` (pode retornar `null`) e `requestDevice()` com os `requiredFeatures` e `requiredLimits` mínimos, checando `adapter.features` e `adapter.limits` antes.
2. Alternativa: sem adaptador ou com falha, use WebGL 2 (`getContext('webgl2')`), e sem ele a experiência estática. Um canvas que já tem um tipo de contexto não aceita outro: use um canvas novo ao trocar.
3. WebGPU perdido: trate `device.lost` (promessa); pare o loop, registre o motivo e recrie dispositivo e recursos, com limite de tentativas.
4. WebGL perdido: no `webglcontextlost` chame `preventDefault()` e pare o loop; no `webglcontextrestored` recrie buffers, texturas e programas. Teste com a extensão `WEBGL_lose_context`.
5. Canvas: tamanho do buffer = tamanho CSS × `devicePixelRatio` (limitado, por exemplo a 2) e dentro de `maxTextureDimension2D` ou `MAX_TEXTURE_SIZE`; atualize com `ResizeObserver`.
6. Ciclo de vida: um único loop `requestAnimationFrame`; suspenda quando invisível (`visibilitychange`, `IntersectionObserver`); movimento reduzido desliga animação automática de câmera.
7. Teste forçando cada rota (WebGPU, WebGL, sem GPU) e compare tempo de quadro e memória.

## Exemplo

```js
async function iniciar(canvas) {
  const adapter = await navigator.gpu?.requestAdapter().catch(() => null);
  if (adapter) {
    const device = await adapter.requestDevice();
    device.lost.then((info) => { pararLoop(); if (info.reason !== 'destroyed') agendarReinicio(); });
    return { tipo: 'webgpu', device };
  }
  const gl = canvas.getContext('webgl2');
  if (gl) {
    canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); pararLoop(); });
    canvas.addEventListener('webglcontextrestored', () => { recriarRecursos(gl); iniciarLoop(); });
    return { tipo: 'webgl2', gl };
  }
  return { tipo: 'estatico' };
}
```

## Erros e alternativas

- `requestDevice` rejeita: limites ou recursos pedidos acima do adaptador; peça menos ou use WebGL.
- Dois loops após recuperação: o loop antigo não foi cancelado; guarde o id do `requestAnimationFrame`.
- Texturas pretas após restaurar: recursos antigos foram reutilizados; recrie todos.

## Segurança

- Permissões: WebGPU exige contexto seguro; não desative proteções do navegador para testar.
- Dados privados: não registre informações detalhadas do adaptador junto com identificadores do usuário (podem ajudar a identificar o aparelho).
- Valide a entrada (limites antes de criar buffers e texturas) e a saída (primeiro quadro válido em cada rota).
- Tentativas de recuperação com limite e retorno à experiência estática, que é o caminho de reversão.

## Aprovação

- [ ] As três rotas (WebGPU, WebGL 2, estática) testadas e funcionais.
- [ ] Perda de contexto recuperada sem loops duplicados nem recursos velhos.
- [ ] Tamanho do canvas dentro dos limites da GPU com redimensionamento.
- [ ] Conteúdo essencial disponível sem GPU.

## Colaboração

Não encaminha para outras skills. Recebe pedidos de Three.js e de shaders quando o problema é a API, os limites ou a perda de contexto.

## Validação

- Reproduzível: chamar `gl.getExtension('WEBGL_lose_context').loseContext()` e depois `restoreContext()` numa página de teste.
- Sucesso: o quadro volta a ser desenhado e só um loop fica ativo.
- Falha esperada: sem `preventDefault()` no evento de perda, o contexto não é restaurado.
- Limites: emulação não reproduz drivers e aparelhos reais; confirme em celular.

## Capacidades e verificação

- **Com terminal:** force cada rota (WebGPU, WebGL, sem GPU) e compare.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** a inicialização e o loop.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a recuperação entrar em laço sem limite.

## Referências

- [WebGPU (W3C)](https://www.w3.org/TR/webgpu/)
- [Perda de contexto WebGL (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event)
- [WebGL 2 (Khronos)](https://registry.khronos.org/webgl/specs/latest/2.0/)
- Origem: EloNext, MIT.
