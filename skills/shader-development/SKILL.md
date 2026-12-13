---
name: shader-development
description: "Use quando materiais, iluminação procedural, partículas ou processamento por GPU exigirem escrever, revisar ou depurar shaders."
---

# Shaders em GLSL ES e WGSL

## Ferramentas

Compilador do navegador de destino, console de diagnóstico, cena de teste e material simples de comparação.

## Execução

1. Identifique API, estágio, convenções de coordenadas, formato de saída e limites dos buffers. Desenhe primeiro uma cor constante.
2. Valide separadamente posições, UVs, normais, espaço de cor e alfa. Documente alinhamento e preenchimento dos buffers compartilhados.
3. No WebGL confira COMPILE_STATUS e LINK_STATUS, getShaderInfoLog e getProgramInfoLog. No WebGPU examine getCompilationInfo e erros de criação do pipeline.
4. Limite iterações, normalize entradas com guarda para vetor nulo e teste pixels nas bordas. Em ray marching use número máximo de passos, distância máxima e tolerância.
5. Compare a imagem com uma referência fixa sem animação. Meça em hardware móvel e ofereça material padrão quando faltar suporte.

## Exemplo

Com um GPUDevice já inicializado, valide um fragmento WGSL antes de ligá-lo ao pipeline.

```js
const shader = device.createShaderModule({
  code: '@fragment fn main() -> @location(0) vec4f { return vec4f(1,0,0,1); }'
});
const info = await shader.getCompilationInfo();
console.table(info.messages.map(m => [m.type, m.lineNum, m.message]));
```

## Aprovação

O shader e o pipeline compilam sem erro, o teste de cor funciona e o material final permanece estável nas resoluções verificadas, dentro do orçamento registrado.

## Falhas e limites

Se o quadro ficar preto, isole um estágio por vez. Confira a profundidade, bindings e layout de vértices antes de reintroduzir o efeito.

WGSL e GLSL ES possuem tipos e regras de memória diferentes. Compilar um módulo não valida o pipeline completo.

## Referências oficiais

- [WGSL](https://www.w3.org/TR/WGSL/)
- [Khronos, GLSL ES 3.00](https://registry.khronos.org/OpenGL/specs/es/3.0/GLSL_ES_Specification_3.00.pdf)
