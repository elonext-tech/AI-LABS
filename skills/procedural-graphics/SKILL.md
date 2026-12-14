---
name: procedural-graphics
description: "Use para gerar gráficos por regras e ruído em vez de desenhar à mão: gerador aleatório com semente para resultados determinísticos, ruído simplex ou Perlin em camadas (fbm) para terrenos e texturas, distribuição de objetos com instâncias, níveis de detalhe (LOD), geração em worker ou na GPU, limites de tempo e memória e arte generativa em canvas. Não use para sistemas de partículas (particle-systems) nem para shaders em geral (shader-development)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos · geração procedural"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Gráficos procedurais

## Ativação

Use quando é preciso gerar terreno, vegetação, padrões ou cenas a partir de regras, quando o mesmo resultado precisa se repetir para todos, quando a geração trava a página ou quando milhares de objetos repetidos pesam.
Não use para fumaça, faíscas e efeitos de partículas (`particle-systems`) nem para shaders de material (`shader-development`).

## Entrada

- O que será gerado, tamanho do mundo ou da imagem e quem precisa ver o mesmo resultado.
- Dispositivos-alvo e orçamento de tempo de geração e de memória.

## Procedimento

1. Gerador aleatório com semente (ex.: mulberry32 ou PCG) em vez de `Math.random()`; guarde a semente com o resultado para reproduzir.
2. Ruído coerente (simplex ou Perlin) para variações suaves; some oitavas (fbm) com frequência dobrando e amplitude caindo para detalhe natural.
3. Separe parâmetros do algoritmo (escala, oitavas, limiares) e exponha poucos controles; registre presets aprovados.
4. Distribuição de objetos por regras (altura, inclinação, distância mínima com amostragem de Poisson) para não amontoar.
5. Objetos repetidos com instâncias (`InstancedMesh`) e níveis de detalhe por distância.
6. Geração por blocos (chunks) sob demanda e em worker; nada de gerar o mundo inteiro na thread principal.
7. Na GPU quando o volume é grande: ruído no shader ou compute (WebGPU), com resultado conferido contra a versão na CPU.
8. Teste de determinismo: mesma semente gera o mesmo resultado em navegadores diferentes; cuidado com diferenças de ponto flutuante na GPU.

## Exemplo

```javascript
function mulberry32(semente) {
  return function () {
    semente |= 0; semente = (semente + 0x6D2B79F5) | 0;
    let t = Math.imul(semente ^ (semente >>> 15), 1 | semente);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// altura do terreno por fbm sobre um ruído 2D (ruido2d vem de biblioteca revisada)
function altura(x, z, { oitavas = 5, escala = 0.004, persistencia = 0.5 } = {}) {
  let soma = 0, amplitude = 1, frequencia = escala, total = 0;
  for (let i = 0; i < oitavas; i++) {
    soma += amplitude * ruido2d(x * frequencia, z * frequencia);
    total += amplitude; amplitude *= persistencia; frequencia *= 2;
  }
  return soma / total;
}
```

## Erros e alternativas

- Resultado diferente a cada visita: `Math.random()` sem semente.
- Terreno artificial: uma oitava só ou escala errada.
- Página congela ao gerar: geração inteira na thread principal.
- Objetos sobrepostos: distribuição puramente aleatória sem distância mínima.

## Segurança

- Dados privados: não se aplica; sementes derivadas de dados de usuários não devem revelar esses dados.
- Permissões: bibliotecas de ruído revisadas e com licença compatível.
- Valide a entrada (parâmetros dentro de limites que não estouram memória) e a saída (determinismo pela semente).
- Rollback: semente e parâmetros versionados reproduzem qualquer versão aprovada.

## Aprovação

- [ ] Gerador com semente e resultado reproduzível.
- [ ] Geração fora da thread principal.
- [ ] Instâncias e LOD para objetos repetidos.
- [ ] Limites de parâmetros definidos.

## Colaboração

- `threejs-engineering` — para cena, instâncias e câmera.
- `shader-development` — quando a geração vai para a GPU.

## Validação

- Reproduzível: semente fixa gera o mesmo hash do resultado em dois navegadores.
- Sucesso: geração de um bloco abaixo do orçamento de tempo e sem travar a interface.
- Falha esperada: parâmetro fora do limite é recusado antes de gerar.
- Limites: resultados na GPU podem variar levemente entre fabricantes.

## Capacidades e verificação

- **Com terminal:** gere com semente fixa e compare saídas.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o gerador e a semente.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a geração depender de aleatoriedade sem semente.

## Referências

- [Three.js: InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html) (consultado em 2026-12-14)
- [MDN: Web Workers API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API)
- [W3C: WebGPU](https://www.w3.org/TR/webgpu/)
- Origem: conteúdo original EloNext, MIT.
