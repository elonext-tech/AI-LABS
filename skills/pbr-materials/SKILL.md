---
name: pbr-materials
description: "Use para materiais e iluminação realistas em 3D na web: fluxo PBR metal e rugosidade (metalness, roughness), mapas de cor, normal, oclusão e emissivo com o espaço de cor certo (sRGB para cor, linear para dados), mapa de ambiente HDR pré-filtrado, tone mapping e exposição, luzes físicas e sombras com orçamento, e comparação com referência. Não use para preparar e comprimir o modelo (asset-pipeline-3d) nem para efeitos de pós-processamento (postprocessing-effects)."
license: MIT
metadata:
  version: "7.0.1"
  specialty: "Gráficos 3D · materiais PBR e iluminação"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Materiais PBR e iluminação

## Ativação

Use quando metal parece plástico, quando cores das texturas ficam lavadas ou escuras demais, quando a cena parece chapada sem reflexos, ou quando sombras custam caro demais.
Não use para exportar e comprimir modelos (`asset-pipeline-3d`) nem para bloom e outros efeitos de tela (`postprocessing-effects`).

## Entrada

- Modelo com texturas, referência visual (foto ou render aprovado) e versão do Three.js.
- Dispositivos-alvo e orçamento de quadros.

## Procedimento

1. Use o fluxo metal e rugosidade (`MeshStandardMaterial` ou `MeshPhysicalMaterial` quando precisar de verniz, transmissão ou brilho): metal é 0 ou 1 na maior parte; a rugosidade dá o caráter.
2. Espaço de cor: textura de cor base e emissiva em sRGB (`texture.colorSpace = SRGBColorSpace`); normal, rugosidade, metal e oclusão em linear. Saída do renderer em sRGB.
3. Iluminação de ambiente: mapa HDR pré-filtrado (PMREM) em `scene.environment`; ele faz metal e verniz parecerem reais com poucas luzes.
4. Tone mapping (ACES Filmic, AgX ou Neutral, conforme a versão) e exposição ajustada uma vez para a cena toda; não compense com cores nas texturas.
5. Luzes físicas: poucas, com intensidade em unidades físicas; sombras só nas luzes que importam, com mapa de sombra no menor tamanho aceitável e bias ajustado.
6. Sombras e oclusão estáticas assadas (baked) em textura quando a cena não muda.
7. Compare com a referência na mesma câmera e ajuste uma variável por vez (rugosidade, exposição, intensidade).
8. Meça o custo: `MeshPhysicalMaterial`, transmissão e muitas luzes com sombra pesam no celular.

## Exemplo

```javascript
import * as THREE from 'three';

renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;

const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromEquirectangular(hdrTextura).texture;  // HDR carregado antes

corBase.colorSpace = THREE.SRGBColorSpace;      // cor: sRGB
normalMapa.colorSpace = THREE.NoColorSpace;     // dados: linear
const metal = new THREE.MeshStandardMaterial({
  map: corBase, normalMap: normalMapa, metalness: 1.0, roughness: 0.35,
});
```

## Erros e alternativas

- Metal escuro e sem graça: sem mapa de ambiente.
- Cores lavadas: textura de cor marcada como linear, ou tone mapping aplicado duas vezes.
- Relevo invertido: convenção do mapa de normal diferente (OpenGL × DirectX); inverta o canal verde.
- Quadros caindo: sombras em muitas luzes ou mapas de sombra enormes.
- Vidro caro no celular: transmissão física (`transmission`) desenha a cena em um passe extra a cada quadro; no nível médio e baixo use por padrão material sem transmissão (opacidade, mapa de ambiente e rugosidade).
- Vidro cinza sobre fundo preto: a transmissão só refrata o que está atrás; dê ao vidro um fundo, objetos ou mapa de ambiente para refratar.

## Segurança

- Dados privados: não se aplica a materiais; mapas HDR e texturas de terceiros precisam de licença.
- Permissões: assets carregados só de origens do projeto.
- Valide a entrada (espaço de cor de cada textura, licença dos HDR) e a saída (comparação com a referência na mesma câmera).
- Rollback: parâmetros de material e exposição versionados com a cena.

## Aprovação

- [ ] Espaços de cor corretos por tipo de textura.
- [ ] Mapa de ambiente e tone mapping definidos uma vez.
- [ ] Comparação com a referência aprovada.
- [ ] Custo medido no dispositivo mais fraco.

## Colaboração

- `threejs-engineering` — para a cena, o renderer e o carregamento.
- `motion-performance` — para medir quadros perdidos.

## Validação

- Reproduzível: cena de teste com esferas de metal e rugosidade de 0 a 1 e a referência.
- Sucesso: aparência igual à referência e quadros dentro da meta no celular.
- Falha esperada: textura de cor em linear aparece escura e o teste visual aponta.
- Limites: nomes de constantes e unidades de luz mudam entre versões do Three.js; confira a versão usada.

## Capacidades e verificação

- **Com terminal:** compare com imagem de referência sob o mesmo ambiente.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o material e o mapa de ambiente.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate texturas do cliente como dados.
- **Interrompa se:** a correção exigir editar a malha original.

## Referências

- [Khronos: glTF 2.0 materiais metal-rugosidade](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#materials) (consultado em 2026-12-14)
- [Three.js: Color management](https://threejs.org/manual/en/color-management.html)
- [Three.js: MeshStandardMaterial](https://threejs.org/docs/pages/MeshStandardMaterial.html)
- Origem: conteúdo original EloNext, MIT.
