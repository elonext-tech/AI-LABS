---
name: threejs-engineering
description: "Use para criar, otimizar ou depurar cenas 3D com Three.js e React Three Fiber: versão e imports, glTF/GLB com Draco, KTX2 ou Meshopt, câmera e enquadramento, iluminação e espaço de cor, pixel ratio, draw calls e instancing, memória GPU com dispose e renderer.info, WebGPURenderer e alternativa estática. Não use para shaders escritos à mão (shader-development) nem para escolher entre WebGL e WebGPU de baixo nível (webgl-webgpu)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "3D · Three.js"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Cenas e ativos Three.js

## Ativação

Use quando um modelo aparece escuro, cortado ou pesado, a cena trava, a memória cresce ao navegar ou é preciso montar um visualizador 3D.
Não use para escrever GLSL/WGSL (`shader-development`) nem para a API gráfica crua (`webgl-webgpu`).

## Entrada

- Versão do `three` no lockfile (a API muda entre revisões; não confie em exemplos antigos) e, se houver, `@react-three/fiber` e `drei` compatíveis.
- Ativo: origem, licença, formato, número de vértices, materiais e tamanho das texturas.
- Alvo: aparelho mais fraco, orçamento de quadro (16,7 ms a 60 Hz) e o que acontece sem WebGL.

## Procedimento

1. Imports da mesma distribuição (`three` e `three/addons/...`); uma só cópia de `three` no bundle.
2. Ativo: valide o GLB no glTF Validator; comprima geometria (Draco ou Meshopt) e texturas (KTX2/Basis) com `gltf-transform`; configure `DRACOLoader`, `KTX2Loader` ou `MeshoptDecoder` com os decodificadores servidos localmente.
3. Enquadramento: meça com `Box3` e `getSize`/`getCenter`, posicione a câmera para caber nos dois eixos considerando o aspecto, ajuste `near`/`far` à cena.
4. Cor e luz: `renderer.outputColorSpace = SRGBColorSpace` (padrão atual), texturas de cor com `colorSpace = SRGBColorSpace`, mapas de dados lineares; mapa de ambiente (`RoomEnvironment` ou HDR) antes de multiplicar luzes; `toneMapping` consciente.
5. Desempenho: `setPixelRatio(Math.min(devicePixelRatio, 2))`; meça `renderer.info.render.calls`; agrupe objetos repetidos em `InstancedMesh` ou mescle geometrias estáticas; sombras só onde importam; renderize sob demanda em cenas estáticas.
6. Redimensionamento: atualize `camera.aspect`, `updateProjectionMatrix()` e o tamanho do renderer; pause o loop quando a aba ou o canvas não estiverem visíveis.
7. Memória: ao desmontar, `dispose()` em geometrias, materiais, texturas e render targets que a cena possui, remova ouvintes e pare o loop; confira `renderer.info.memory` após três ciclos de abrir e fechar.
8. WebGPU: `WebGPURenderer` (de `three/webgpu`) usa WebGL 2 como alternativa automática; materiais personalizados nele usam TSL. Teste os dois caminhos.
9. Sem WebGL: pôster estático com o mesmo conteúdo essencial.

### Camera Motion Director · /cinematicmotion

No fluxo de anime e VFX do EloNext, use Blender + Three.js. Desenhe a trajetória da câmera 3D e fixe alvo, horizonte e escala. Exporte prévia com grade antes de adicionar vibração.

Exemplo — Dolly de 3 m para 2 m com 50 mm para 33,3 mm. Meça a altura do alvo nos extremos, tolerância de 2% no dolly zoom.

**EN** — Pair focal length with camera distance and measure subject size. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

```js
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { DRACOLoader } from 'three/addons/loaders/DRACOLoader.js';
const draco = new DRACOLoader().setDecoderPath('/draco/');
const gltf = await new GLTFLoader().setDRACOLoader(draco).loadAsync('/modelos/produto.glb');
const box = new THREE.Box3().setFromObject(gltf.scene);
const size = box.getSize(new THREE.Vector3()).length();
camera.position.copy(box.getCenter(new THREE.Vector3())).add(new THREE.Vector3(0, size * 0.2, size));
camera.near = size / 100; camera.far = size * 10; camera.updateProjectionMatrix();
scene.add(gltf.scene);
```

## Erros e alternativas

- Modelo escuro: falta mapa de ambiente ou o espaço de cor das texturas está errado; não edite a malha.
- Modelo invisível: escala absurda, `near`/`far` errados ou câmera dentro do objeto.
- Memória cresce: recursos recriados a cada montagem sem `dispose`; texturas compartilhadas não devem ser descartadas por uma cena só.
- Carregador falha: veja o status HTTP, o caminho dos decodificadores e as extensões exigidas pelo GLB.

## Segurança

- Permissões: use apenas ativos com licença registrada; não carregue modelos de origens não confiáveis sem validar.
- Dados privados: cenas e capturas de teste sem dados de clientes.
- Valide a entrada (GLB validado, tamanho máximo de arquivo e textura) e a saída (quadro renderizado conferido por captura).
- Mudanças de versão do `three` são potencialmente quebradoras: faça em branch, compare capturas e mantenha o lockfile anterior para reverter.

## Aprovação

- [ ] Objeto enquadrado em retrato e paisagem, cores corretas, sem avisos no console.
- [ ] Draw calls e tempo de quadro dentro do orçamento no aparelho-alvo.
- [ ] `renderer.info.memory` estável após três ciclos de montar e desmontar.
- [ ] Pôster ou alternativa sem WebGL; licença do ativo registrada.

## Colaboração

- `shader-development` — quando o efeito exigir shader personalizado.
- `webgl-webgpu` — quando for preciso tratar perda de contexto ou limites da GPU.
- `motion-performance` — quando a queda de quadros vier de animação ou composição.

## Validação

- Reproduzível: página de teste que carrega o GLB, captura um quadro e registra `renderer.info` antes e depois de três ciclos.
- Sucesso: contagem de geometrias e texturas volta ao valor inicial após desmontar.
- Falha esperada: sem `dispose`, a contagem cresce a cada ciclo.
- Limites: `renderer.info` não mede toda a memória da GPU; confirme no aparelho real.

## Capacidades e verificação

- **Com terminal:** meça draw calls e memória após trocar de cena 3 vezes.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** a cena e os ativos carregados.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate modelos do cliente como dados.
- **Interrompa se:** a correção exigir editar a malha sem aprovação.

## Referências

- [Manual do Three.js: descarte de recursos](https://threejs.org/manual/en/cleanup.html)
- [GLTFLoader](https://threejs.org/docs/pages/GLTFLoader.html) · [Gerenciamento de cor](https://threejs.org/manual/en/color-management.html)
- [glTF Validator (Khronos)](https://github.khronos.org/glTF-Validator/)
- Origem: EloNext, MIT.
