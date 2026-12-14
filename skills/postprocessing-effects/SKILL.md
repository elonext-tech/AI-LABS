---
name: postprocessing-effects
description: "Use para efeitos de pós-processamento em cenas 3D na web: EffectComposer e passes, ordem correta (render, efeitos, tone mapping e saída em sRGB), bloom seletivo, profundidade de campo, oclusão de ambiente, vinheta e granulação, antialiasing (FXAA, SMAA ou MSAA), resolução reduzida, orçamento por dispositivo e desligamento progressivo. Não use para materiais e iluminação (pbr-materials) nem para escrever shaders do zero (shader-development)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos 3D · pós-processamento"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Efeitos de pós-processamento

## Ativação

Use quando a cena precisa de bloom, profundidade de campo, oclusão ou acabamento cinematográfico, quando os efeitos derrubam os quadros no celular, quando as cores mudam ao ligar o composer ou quando as bordas ficam serrilhadas.
Não use para ajustar materiais e luzes (`pbr-materials`) nem para escrever shaders próprios (`shader-development`).

## Entrada

- Referência visual do efeito, versão do Three.js e biblioteca de pós-processamento usada.
- Dispositivos-alvo e meta de quadros.

## Procedimento

1. Justifique cada efeito pela referência; cada passe custa uma leitura e escrita da tela inteira.
2. Monte a cadeia: passe de render, efeitos, e por último tone mapping e conversão para sRGB (passe de saída), para que as cores fiquem iguais às da cena sem composer.
3. Bloom seletivo: limiar alto ou camada só com emissivos, para não deixar a cena toda leitosa.
4. Antialiasing: com composer, o MSAA do canvas não se aplica; use render target com amostras (WebGL 2) ou FXAA ou SMAA no fim.
5. Resolução: rode efeitos caros (bloom, oclusão, profundidade de campo) em meia resolução; limite o `pixelRatio` a 2.
6. Orçamento por dispositivo: perfis (alto, médio, baixo) escolhidos pela medição do tempo de quadro; desligue efeitos em cascata quando cair abaixo da meta.
7. Combine efeitos compatíveis em um passe quando a biblioteca permitir (como a do pmndrs), reduzindo passes.
8. Meça antes e depois com o mesmo ângulo de câmera e registre o custo de cada efeito.

## Exemplo

```javascript
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(cena, camera));
const meia = new THREE.Vector2(innerWidth / 2, innerHeight / 2);
const bloom = new UnrealBloomPass(meia, 0.6, 0.4, 0.85);   // força, raio, limiar alto
composer.addPass(bloom);
composer.addPass(new OutputPass());                         // tone mapping e sRGB no fim

function ajustarQualidade(msPorQuadro) {
  bloom.enabled = msPorQuadro < 14;                         // desliga se passar do orçamento
}
```

## Erros e alternativas

- Cores diferentes ao ligar o composer: falta o passe de saída ou tone mapping aplicado duas vezes.
- Bordas serrilhadas: MSAA do canvas perdido; adicione FXAA ou SMAA.
- Cena toda brilhando: limiar do bloom baixo.
- Celular a 20 quadros: efeitos em resolução cheia.

## Segurança

- Dados privados: não se aplica.
- Permissões: bibliotecas de efeitos instaladas e revisadas pelo projeto.
- Valide a entrada (efeitos ligados à referência) e a saída (tempo de quadro por perfil de dispositivo).
- Rollback: cada efeito com chave para desligar; a cena sem composer continua funcionando.

## Aprovação

- [ ] Cada efeito justificado e com custo medido.
- [ ] Cores iguais com e sem composer.
- [ ] Antialiasing resolvido.
- [ ] Perfis de qualidade por dispositivo.

## Colaboração

- `threejs-engineering` — para o renderer e o loop.
- `motion-performance` — para medir o tempo de quadro.

## Validação

- Reproduzível: cena de teste com câmera fixa e perfis alto, médio e baixo.
- Sucesso: meta de quadros cumprida em cada perfil e aparência aprovada.
- Falha esperada: forçar tempo de quadro alto desliga o bloom automaticamente.
- Limites: nomes de passes e recursos mudam entre versões do Three.js e da biblioteca.

## Capacidades e verificação

- **Com terminal:** meça o custo de cada passe no mesmo ângulo.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** a cadeia de passes.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o efeito derrubar o celular abaixo da meta.

## Referências

- [Three.js: How to use post-processing](https://threejs.org/manual/en/post-processing.html) (consultado em 2026-12-14)
- [Three.js: EffectComposer](https://threejs.org/docs/pages/EffectComposer.html)
- [pmndrs: postprocessing](https://github.com/pmndrs/postprocessing)
- Origem: conteúdo original EloNext, MIT.
