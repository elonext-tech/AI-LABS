---
name: game-physics-collision
description: "Use para física e colisão de jogos: passo fixo (fixed timestep) para estabilidade, broadphase e formas simples (AABB, círculo, cápsula), colisão contínua contra tunelamento (tunneling) de objetos rápidos, camada e máscara de colisão, trigger para áreas, corpo rígido (rigidbody) cinemático ou dinâmico, e física de personagem separada da física de objetos. Não use para o loop de tempo em si (game-loop) nem para a rede de jogos online (multiplayer-netcode)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · física e colisão"
  department: "games"
  reviewed: "2026-12-14"
---
# Física e colisão em jogos

## Ativação

Use quando o personagem atravessa paredes, quando objetos tremem ou explodem, ao configurar camadas de colisão ou ao escolher entre física própria e motor de física.
Não use para acumulador e interpolação (`game-loop`) nem para sincronizar física entre jogadores (`multiplayer-netcode`).

## Entrada

- Motor ou biblioteca de física, tipo de jogo (2D, 3D) e escala dos objetos.
- Casos que falham (velocidade, tamanho, quantidade).

## Procedimento

1. Rode a física em passo fixo e interpole a renderização.
2. Use formas de colisão simples (AABB, círculo, cápsula) em vez da malha visual.
3. Deixe a broadphase (grade, árvore ou sweep and prune) descartar pares distantes antes do teste exato.
4. Ative colisão contínua só em objetos rápidos e pequenos para evitar tunelamento.
5. Defina camada e máscara: o que colide com o quê (jogador, inimigo, projétil, cenário).
6. Use trigger para áreas que detectam entrada sem empurrar.
7. Personagem jogável costuma ser cinemático com controle próprio; objetos soltos são corpo rígido dinâmico.
8. Mantenha escala realista (unidades em metros) e massas em proporção para o solver ficar estável.

## Exemplo

```javascript
function colideAABB(a, b) {
  return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
}
// passo fixo: física a 60 Hz, independente da taxa de quadros
const PASSO = 1 / 60;
function atualizarFisica(acumulado, mundo) {
  while (acumulado >= PASSO) { mundo.passo(PASSO); acumulado -= PASSO; }
  return acumulado;
}
```

## Erros e alternativas

- Atravessa paredes: objeto rápido e fino sem colisão contínua.
- Objetos tremendo: escala ou massas desproporcionais.
- Tudo colide com tudo: faltou camada e máscara.
- Física diferente em cada PC: passo variável.

## Segurança

- Dados privados: não se aplica.
- Permissões: nenhuma além do motor.
- Valide a entrada (escala, massas, camadas) e a saída (cenas de teste sem atravessar ou tremer).
- Rollback: configuração de física versionada.

## Aprovação

- [ ] Passo fixo.
- [ ] Formas simples.
- [ ] Colisão contínua onde precisa.
- [ ] Camadas definidas.

## Colaboração

- `game-loop` — para o passo fixo e a interpolação.
- `game-performance-profiling` — para custo da física.

## Validação

- Reproduzível: cena de teste com projétil rápido e parede fina.
- Sucesso: nenhum atravessamento e pilha de caixas estável.
- Falha esperada: sem colisão contínua o teste do projétil falha.
- Limites: solvers diferem entre motores.

## Capacidades e verificação

- **Com terminal:** rode a cena com objeto rápido e passo fixo.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** corpos, camadas e passo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a física depender de passo variável.

## Referências

- [Godot Docs: Physics introduction](https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html) (consultado em 2026-12-14)
- [Unity Manual: Continuous collision detection (CCD)](https://docs.unity3d.com/6000.1/Documentation/Manual/ContinuousCollisionDetection.html)
- [Godot Docs: Troubleshooting physics issues](https://docs.godotengine.org/en/stable/tutorials/physics/troubleshooting_physics_issues.html)
- Origem: conteúdo original EloNext, MIT.
