---
name: webgl-webgpu
description: "Use ao integrar renderização GPU, escolher entre WebGPU e WebGL ou recuperar um canvas após perda de contexto."
---

# Seleção do caminho de renderização

## Ferramentas

Navegador em contexto seguro, DevTools, entrada de teste sem GPU e dispositivo móvel representativo.

## Execução

1. Registre o efeito necessário, o custo máximo por quadro e a experiência equivalente em HTML ou imagem.
2. Se WebGPU trouxer benefício, tente obter adaptador e dispositivo. Verifique limites e recursos obrigatórios antes de criar buffers. Trate a rejeição e escute `device.lost`.
3. Para WebGL 2, valide o contexto e as extensões exigidas. No evento `webglcontextlost`, interrompa o loop e cancele o padrão se planeja restaurar. Recrie os recursos em `webglcontextrestored`.
4. Redimensione o buffer considerando a densidade de pixels e os limites da GPU. Suspenda desenho invisível. Desative câmera automática em movimento reduzido.
5. Force cada rota de inicialização em testes e compare tempo de quadro, consumo de memória e interação.

## Exemplo

No console de uma origem HTTPS, obtenha um inventário sem reservar o canvas da página.

```js
const adapter = await navigator.gpu?.requestAdapter().catch(() => null);
const gl = document.createElement('canvas').getContext('webgl2');
console.table({ webgpuAdapter: !!adapter, webgl2: !!gl });
```

A criação do dispositivo e um primeiro quadro válido ainda precisam de teste.

## Aprovação

O conteúdo continua navegável com GPU indisponível. O caminho escolhido desenha uma cena reconhecível, suporta redimensionamento e não deixa loops duplicados após a recuperação.

## Falhas e limites

Se um canvas já recebeu um tipo de contexto, use outro canvas ao trocar de API. Registre a etapa que falhou e limite as novas tentativas.

A presença de navigator.gpu não garante adaptador, recursos nem desempenho. A emulação de navegador não comprova comportamento de um telefone.

## Referências oficiais

- [WebGPU](https://www.w3.org/TR/webgpu/)
- [WebGL 2](https://registry.khronos.org/webgl/specs/latest/2.0/)
- [MDN, perda de contexto](https://developer.mozilla.org/en-US/docs/Web/API/HTMLCanvasElement/webglcontextlost_event)
