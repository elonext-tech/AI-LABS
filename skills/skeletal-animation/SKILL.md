---
name: skeletal-animation
description: "Use para personagens e objetos animados por esqueleto na web: SkinnedMesh e esqueleto do glTF, AnimationMixer com clips e ações, transições por crossfade, camadas e pesos, máquina de estados (parado, andar, correr), retarget entre esqueletos diferentes, root motion, morph targets para rosto e otimização de clips. Não use para animação de interface (gsap-motion) nem para preparar o arquivo do modelo (asset-pipeline-3d)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos 3D · animação esquelética"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Animação esquelética

## Ativação

Use quando um personagem precisa andar, correr e parar com transições suaves, quando animações importadas ficam tortas ou deslizam no chão, quando um rosto precisa de expressões ou quando muitos personagens pesam na cena.
Não use para animar elementos da interface (`gsap-motion`) nem para exportar e comprimir o modelo (`asset-pipeline-3d`).

## Entrada

- Modelo com esqueleto (SkinnedMesh) e clips em glTF, origem das animações e licença.
- Estados que o personagem terá e como mudam (entrada do usuário, IA, rolagem).

## Procedimento

1. Confira o esqueleto e os clips no visualizador: nomes de ossos, escala e pose de repouso iguais aos das animações.
2. Um `AnimationMixer` por personagem; crie uma ação por clip e atualize o mixer com o delta de tempo do relógio a cada quadro.
3. Máquina de estados explícita (parado, andar, correr, pular) com transições permitidas; a troca usa crossfade de 0,2 a 0,4 s.
4. Velocidade sincronizada: ajuste `timeScale` ao deslocamento real para os pés não deslizarem, ou use root motion e mova o objeto pelo osso raiz.
5. Camadas: animações parciais (acenar só com o braço) com pesos e máscara de ossos; aditivas para respiração ou mira.
6. Retarget quando os esqueletos diferem (ex.: Mixamo para outro rig): mapeie ossos e corrija a pose de repouso; teste em cada clip.
7. Morph targets para rosto e detalhes; limite a quantidade ativa por quadro.
8. Desempenho: remova trilhas sem mudança, reduza amostragem de clips, pause mixers fora da tela e use instâncias ou animação assada para multidões.

## Exemplo

```javascript
const mixer = new THREE.AnimationMixer(personagem);
const acoes = Object.fromEntries(gltf.animations.map(c => [c.name, mixer.clipAction(c)]));
let atual = acoes.Parado; atual.play();

function trocar(nome, duracao = 0.3) {
  const proxima = acoes[nome];
  if (!proxima || proxima === atual) return;
  proxima.reset().setEffectiveWeight(1).play();
  atual.crossFadeTo(proxima, duracao, false);
  atual = proxima;
}

const relogio = new THREE.Clock();
renderer.setAnimationLoop(() => {
  mixer.update(relogio.getDelta());
  renderer.render(cena, camera);
});
```

## Erros e alternativas

- Personagem em T ou torto: retarget sem corrigir a pose de repouso.
- Pés deslizando: velocidade do clip diferente do movimento.
- Salto brusco entre animações: troca sem crossfade ou clip sem `reset()`.
- Muitos personagens derrubam os quadros: mixers rodando fora da tela.

## Segurança

- Dados privados: não se aplica; animações capturadas de pessoas reais precisam de autorização e licença.
- Permissões: assets só de origens do projeto.
- Valide a entrada (nomes de ossos, licença dos clips) e a saída (transições revisadas em cada par de estados).
- Rollback: clips e máquina de estados versionados; volte ao conjunto anterior sem mudar o modelo.

## Aprovação

- [ ] Esqueleto e pose de repouso conferidos.
- [ ] Máquina de estados com todas as transições testadas.
- [ ] Pés sem deslizar nas velocidades usadas.
- [ ] Mixers parados fora da tela.

## Colaboração

- `threejs-engineering` — para a cena, o loop e o carregamento.
- `asset-pipeline-3d` — para limpar e comprimir clips e malhas.

## Validação

- Reproduzível: cena de teste que percorre todos os estados em sequência.
- Sucesso: transições sem salto e quadros dentro da meta com o número previsto de personagens.
- Falha esperada: clip com osso inexistente gera aviso no carregamento e é corrigido.
- Limites: retarget automático varia entre ferramentas; confira cada clip.

## Capacidades e verificação

- **Com terminal:** teste crossfade e loop com o modelo real.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o modelo e as animações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate modelos e animações licenciados como dados.
- **Interrompa se:** a animação exigir redistribuir modelo sem licença.

## Referências

- [Three.js: AnimationMixer](https://threejs.org/docs/pages/AnimationMixer.html) (consultado em 2026-12-14)
- [Three.js: AnimationAction](https://threejs.org/docs/pages/AnimationAction.html)
- [Khronos: glTF 2.0 skins e animations](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html#skins)
- Origem: conteúdo original EloNext, MIT.
