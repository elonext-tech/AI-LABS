---
name: threejs-engineering
description: "Use para criar ou manter cenas Three.js e React Three Fiber, importar glTF ou diagnosticar iluminação, câmera e recursos GPU."
---

# Cenas e ativos Three.js

## Ferramentas

Versão instalada de Three.js, carregador correspondente, validador glTF e ferramentas de rede e desempenho do navegador.

## Execução

1. Confirme versões e imports no manifesto e lockfile. Use a mesma distribuição para o núcleo e os addons. Confira os pares React e Fiber quando existentes.
2. Valide origem, licença, dimensão real e orientação do ativo. Confira o GLB no validador Khronos e registre recursos externos ou decodificadores necessários.
3. Meça o volume da cena com Box3. Enquadre para os dois eixos considerando o aspecto. Ajuste near, far, luz ambiente e gerenciamento de cores.
4. Renderize somente após mudanças se a cena for estática. Atualize aspecto e projeção ao redimensionar. Reduza textura e sombras antes de sacrificar legibilidade.
5. Remova ouvintes e callbacks ao desmontar. Libere geometria, textura, material e alvos de renderização sob responsabilidade exclusiva da cena.

## Exemplo

Em uma cena que já usa módulos ES e possui `scene`, carregue um ativo autorizado.

```js
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
const model = await new GLTFLoader().loadAsync('/assets/produto.glb');
scene.add(model.scene);
```

Capture falhas no inicializador e mantenha um pôster acessível enquanto o ativo carrega.

## Aprovação

O objeto cabe na tela em retrato e paisagem, tem materiais legíveis e não há crescimento contínuo de renderer.info.memory após três ciclos de abertura e fechamento.

## Falhas e limites

Se ficar escuro, confira iluminação de ambiente e espaços de cor antes de editar a malha. Caso o carregador falhe, examine o erro HTTP e as extensões declaradas no ativo.

Evite descartar recursos compartilhados por outras cenas. A contagem de objetos do renderer não mede sozinha a memória total.

## Referências oficiais

- [Three.js GLTFLoader](https://threejs.org/docs/#examples/en/loaders/GLTFLoader)
- [Descarte de recursos](https://threejs.org/manual/en/cleanup.html)
- [React Three Fiber](https://r3f.docs.pmnd.rs/getting-started/introduction)
- [Validador Khronos](https://github.khronos.org/glTF-Validator/)
