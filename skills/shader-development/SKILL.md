---
name: shader-development
description: "Use para escrever, revisar ou depurar shaders GLSL ES (WebGL) e WGSL (WebGPU), incluindo ShaderMaterial e TSL no Three.js: estágios, uniforms e bindings, alinhamento de buffers, precisão, espaço de cor linear e sRGB, NaN e divisões por zero, ramificações, ray marching com limites, diagnóstico de compilação e alternativa sem suporte. Não use para montar a cena (threejs-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "3D · shaders"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Shaders em GLSL ES e WGSL

## Ativação

Use para materiais procedurais, pós-processamento, partículas na GPU, compute shaders ou quando um shader compila errado ou desenha preto.
Não use para carregar modelos, câmera e luzes (`threejs-engineering`) nem para escolher a API (`webgl-webgpu`).

## Entrada

- API e linguagem (WebGL 2 com GLSL ES 3.00, WebGPU com WGSL, Three.js com `ShaderMaterial` ou TSL), estágio (vértice, fragmento, compute) e versão da biblioteca.
- Entradas (atributos, uniforms, texturas, buffers) com tipos, espaço de coordenadas e de cor; saída esperada e formato do alvo.
- Orçamento: resolução, aparelho-alvo e tempo de quadro.

## Procedimento

1. Comece com uma cor constante para provar o pipeline; depois introduza uma entrada por vez.
2. Visualize dados intermediários como cor (UV, normais em `n*0.5+0.5`, profundidade) para validar cada etapa.
3. Diagnóstico de compilação: WebGL `getShaderParameter(s, COMPILE_STATUS)`, `getShaderInfoLog`, `getProgramInfoLog`; WebGPU `getCompilationInfo()` e escopo de erro (`pushErrorScope('validation')`) na criação do pipeline.
4. Precisão: em GLSL ES declare `precision highp float;` no fragmento quando necessário e trate a falta de `highp` em aparelhos antigos; cuidado com tempo crescente (`uTime`) perdendo precisão, use valor em ciclo.
5. Segurança numérica: guarda contra vetor nulo antes de `normalize`, `max(x, 1e-5)` em divisões, `clamp` antes de `pow`/`sqrt`; NaN contamina a cena toda.
6. Cor: cálculos de luz em espaço linear; converta para sRGB só na saída, coerente com o renderer.
7. Desempenho: evite ramificações divergentes caras, use `mix`/`step`; amostre texturas o mínimo; laços com limite fixo; em ray marching, número máximo de passos, distância máxima e tolerância.
8. WGSL: respeite alinhamento de structs uniformes (vec3 ocupa 16 bytes) ao preencher o buffer na CPU.
9. Compare com imagem de referência fixa (sem animação) e meça no aparelho mais fraco; ofereça material padrão como alternativa.

### Cinematic VFX Supervisor · /energyvfx

No fluxo de anime e VFX do EloNext, use Blender Compositor. Separe emissão, máscara de oclusão e luz refletida em passes lineares. Some a emissão antes da transformação de exibição.

Exemplo — Descarga atrás de uma silhueta. Alterne o passe de emissão e exija diferença nula no interior da máscara opaca.

**EN** — Composite emission in linear light and test opaque holdouts. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

```js
const shader = device.createShaderModule({ code: `
  @fragment fn main(@builtin(position) p: vec4f) -> @location(0) vec4f {
    let uv = p.xy / vec2f(800.0, 600.0);
    return vec4f(uv, 0.0, 1.0);
  }` });
const info = await shader.getCompilationInfo();
for (const m of info.messages) console.log(m.type, m.lineNum, m.message);
```

## Erros e alternativas

- Tela preta: isole o estágio; confira bindings, layout de vértices, profundidade e se a saída alfa é zero.
- Funciona no desktop e não no celular: precisão, limite de uniforms ou extensão ausente.
- Faixas de cor: falta de dithering ou cálculo em 8 bits; use alvo com mais precisão quando suportado.

## Segurança

- Permissões: shaders de terceiros só com licença compatível e revisão.
- Dados privados: texturas de teste sem imagens pessoais.
- Valide a entrada (tamanho de buffers e texturas dentro dos limites do dispositivo) e a saída (sem NaN, comparação com a referência).
- Laços sem limite podem travar a GPU e o navegador: sempre com máximo fixo. Mantenha o material padrão como reversão.

## Aprovação

- [ ] Compila e liga sem avisos nas APIs-alvo.
- [ ] Imagem de referência confere nas resoluções testadas.
- [ ] Sem NaN nem artefatos nas bordas; laços limitados.
- [ ] Tempo de GPU dentro do orçamento no aparelho mais fraco; alternativa sem suporte.

## Colaboração

- `webgl-webgpu` — quando precisar de limites do dispositivo, recursos opcionais ou perda de contexto.

## Validação

- Reproduzível: página de teste com o shader isolado sobre um quad e captura fixa.
- Sucesso: a captura confere com a referência e o log de compilação está vazio.
- Falha esperada: remover a guarda de `normalize` com vetor nulo produz pixels NaN detectados na leitura do alvo.
- Limites: compilar o módulo não valida o pipeline inteiro; drivers diferem entre aparelhos.

## Capacidades e verificação

- **Com terminal:** compile e confira os logs de compilação em cada caminho.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o shader e seus uniforms.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o shader exigir extensão ausente sem alternativa.

## Referências

- [Especificação WGSL (W3C)](https://www.w3.org/TR/WGSL/)
- [GLSL ES 3.00 (Khronos)](https://registry.khronos.org/OpenGL/specs/es/3.0/GLSL_ES_Specification_3.00.pdf)
- [Boas práticas de WebGL (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices)
- Origem: EloNext, MIT.
