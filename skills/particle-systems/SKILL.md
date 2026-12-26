---
name: particle-systems
description: "Use para sistemas de partículas na web (fumaça, faíscas, poeira, chuva, confete): orçamento de partículas por dispositivo, Points ou InstancedMesh, atualização em shader ou compute na GPU em vez de laço na CPU, pool sem criar objetos por quadro, emissão, vida e cor por curvas, transparência e blending aditivo, ordenação, texturas em atlas e pausa fora da tela. Não use para geração procedural de cenas (procedural-graphics) nem para efeitos de tela inteira (postprocessing-effects)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos · sistemas de partículas"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Sistemas de partículas

## Ativação

Use quando a cena precisa de fumaça, fogo, faíscas, chuva ou confete, quando milhares de partículas travam a página, quando partículas transparentes aparecem na ordem errada ou quando o coletor de lixo causa engasgos.
Não use para gerar terrenos e cenários por regras (`procedural-graphics`) nem para bloom e efeitos de tela (`postprocessing-effects`).

## Entrada

- Efeito desejado com referência, quantidade aparente e duração.
- Dispositivos-alvo, meta de quadros e motor usado (Three.js, canvas).

## Procedimento

1. Orçamento: comece com o mínimo que parece certo e defina máximos por perfil de dispositivo (ex.: 2 mil no celular, 20 mil no computador).
2. Representação: `Points` para pontos simples; `InstancedMesh` para formas ou orientação; uma única chamada de desenho por sistema.
3. Atualização na GPU: posição calculada no shader a partir do tempo e de atributos iniciais, ou compute shader em WebGPU; laço na CPU só para poucos elementos.
4. Pool fixo: reutilize partículas mortas; nada de `new` por quadro.
5. Comportamento por curvas: emissão, vida, tamanho, cor e opacidade em função da idade; aleatoriedade com semente quando precisa repetir.
6. Transparência: blending aditivo para luz (faíscas, fogo) dispensa ordenação; para fumaça com blending normal, ordene por profundidade ou aceite artefatos leves; `depthWrite` desligado.
7. Texturas pequenas em atlas, com mipmaps; evite overdraw de partículas grandes cobrindo a tela.
8. Pause e oculte sistemas fora da tela ou com a aba oculta; respeite `prefers-reduced-motion` para efeitos decorativos.

### Particle Physics Designer · /particlephysics

No fluxo de anime e VFX do EloNext, use Blender. Fixe a semente e a unidade em metros. Calcule o passo pelo raio da menor colisão e armazene a simulação.

Exemplo — Faísca de 2 m/s contra uma placa. Duplique os subpassos e compare o ponto de contato, com desvio inferior a um raio.

**EN** — Double substeps and compare the first contact to the particle radius. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

```javascript
// faíscas: posição calculada no shader a partir do tempo, sem laço na CPU
const N = perfil === 'baixo' ? 2000 : 15000;
const inicio = new Float32Array(N * 3), velocidade = new Float32Array(N * 3);
for (let i = 0; i < N; i++) {
  velocidade.set([(aleatorio() - 0.5) * 2, aleatorio() * 4, (aleatorio() - 0.5) * 2], i * 3);
}
const geo = new THREE.BufferGeometry();
geo.setAttribute('position', new THREE.BufferAttribute(inicio, 3));
geo.setAttribute('velocidade', new THREE.BufferAttribute(velocidade, 3));
const mat = new THREE.ShaderMaterial({
  uniforms: { tempo: { value: 0 } }, transparent: true, depthWrite: false,
  blending: THREE.AdditiveBlending, vertexShader, fragmentShader,
});
const faiscas = new THREE.Points(geo, mat);
renderer.setAnimationLoop((t) => { mat.uniforms.tempo.value = t / 1000; renderer.render(cena, camera); });
```

## Erros e alternativas

- Quadros caindo com poucas mil partículas: atualização na CPU e reenvio do buffer a cada quadro.
- Engasgos periódicos: objetos criados por quadro e coletor de lixo.
- Fumaça com quadrados escuros: blending e ordenação errados.
- Tela toda lenta com partículas grandes: overdraw.

## Segurança

- Dados privados: não se aplica.
- Permissões: texturas e bibliotecas revisadas e da própria origem.
- Valide a entrada (quantidade dentro do orçamento do perfil) e a saída (tempo de quadro medido no dispositivo mais fraco).
- Rollback: perfil baixo ou efeito desligado como alternativa sem quebrar a cena.

## Aprovação

- [ ] Orçamento por perfil definido e medido.
- [ ] Atualização na GPU e pool sem alocação por quadro.
- [ ] Blending e ordenação corretos.
- [ ] Pausa fora da tela e movimento reduzido.

## Colaboração

- `shader-development` — para o shader de atualização e aparência.
- `motion-performance` — para medir tempo de quadro e coletor de lixo.

## Validação

- Reproduzível: cena de teste com o máximo de partículas de cada perfil.
- Sucesso: meta de quadros cumprida e nenhuma alocação por quadro no perfil de memória.
- Falha esperada: perfil baixo forçado reduz a quantidade e mantém os quadros.
- Limites: compute shaders exigem WebGPU; mantenha a versão em vertex shader como alternativa.

## Capacidades e verificação

- **Com terminal:** meça tempo de quadro com o número máximo de partículas.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o emissor e o orçamento.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o efeito exigir mais partículas que o orçamento do aparelho.

## Referências

- [Three.js: Points](https://threejs.org/docs/pages/Points.html) (consultado em 2026-12-14)
- [Three.js: InstancedMesh](https://threejs.org/docs/pages/InstancedMesh.html)
- [W3C: WebGPU (compute)](https://www.w3.org/TR/webgpu/)
- Origem: conteúdo original EloNext, MIT.
