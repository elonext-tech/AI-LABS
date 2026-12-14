---
name: game-ai-behavior
description: "Use para comportamento de inimigos e NPCs: máquina de estados para comportamentos simples, árvore de comportamento (behavior tree) para comportamentos compostos, IA por utilidade para escolhas com vários fatores, busca de caminho A* e navmesh, percepção (visão, audição, memória), patrulha e perseguição, custo por quadro limitado e ferramentas de depuração visual. Não use para modelos de linguagem (prompt-engineering) nem para geração de fases (procedural-content-generation)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · IA de jogos"
  department: "games"
  reviewed: "2026-12-14"
---
# Comportamento de NPCs e IA de jogos

## Ativação

Use quando inimigos parecem burros ou travam nas paredes, ao criar NPCs que patrulham e perseguem, ao escolher entre máquina de estados e árvore de comportamento ou quando a IA pesa no FPS.
Não use para LLMs e prompts (`prompt-engineering`) nem para gerar mapas (`procedural-content-generation`).

## Entrada

- Tipos de NPC, quantidade simultânea e motor.
- Comportamentos desejados e problemas atuais.

## Procedimento

1. Comece pela máquina de estados (patrulha, alerta, perseguição, ataque, fuga) com transições claras.
2. Quando os estados explodem, passe para árvore de comportamento com sequências, seletores e decoradores.
3. Para escolhas com vários fatores (vida, distância, munição), use IA por utilidade com pontuações.
4. Busque caminho com A* em grade ou navmesh; recalcule só quando o alvo muda o suficiente.
5. Dê percepção limitada (campo de visão, audição, memória da última posição) para o NPC parecer justo.
6. Distribua o custo: atualize IA de longe com menos frequência e limite buscas por quadro.
7. Crie depuração visual: estado atual, caminho, cone de visão.
8. Ajuste com playtest: IA divertida importa mais que IA perfeita.

## Exemplo

```javascript
const transicoes = {
  patrulha:  (npc) => npc.vendoJogador ? 'perseguir' : 'patrulha',
  perseguir: (npc) => !npc.vendoJogador && npc.tempoSemVer > 3 ? 'procurar'
                      : npc.distancia < 1.5 ? 'atacar' : 'perseguir',
  procurar:  (npc) => npc.vendoJogador ? 'perseguir' : npc.tempoProcurando > 5 ? 'patrulha' : 'procurar',
  atacar:    (npc) => npc.distancia > 2 ? 'perseguir' : 'atacar',
};
const proximo = transicoes[npc.estado];
npc.estado = proximo(npc);
```

## Erros e alternativas

- NPC preso na parede: caminho calculado sem navmesh atualizada.
- FPS cai com 50 inimigos: busca de caminho em todo quadro.
- Inimigo onisciente: sem percepção limitada.
- Estados emaranhados: mude para árvore de comportamento.

## Segurança

- Dados privados: não se aplica.
- Permissões: nenhuma além do motor.
- Valide a entrada (navmesh e parâmetros) e a saída (cenários de teste com comportamento esperado).
- Rollback: parâmetros de IA em dados versionados.

## Aprovação

- [ ] Modelo de decisão escolhido.
- [ ] Busca de caminho testada.
- [ ] Percepção limitada.
- [ ] Custo por quadro medido.

## Colaboração

- `game-performance-profiling` — para o custo da IA.
- `ecs-architecture` — para muitos NPCs.

## Validação

- Reproduzível: cenário de teste com semente fixa e posições conhecidas.
- Sucesso: NPC chega ao alvo e muda de estado como previsto.
- Falha esperada: alvo inalcançável gera desistência, não travamento.
- Limites: diversão depende de playtest.

## Capacidades e verificação

- **Com terminal:** rode com 50 inimigos e meça o tempo de IA.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** os estados e a navegação.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a IA precisar de percepção onisciente.

## Referências

- [Unreal Engine: Behavior Tree Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/behavior-tree-in-unreal-engine---overview) (consultado em 2026-12-14)
- [Unreal Engine: Navigation System](https://dev.epicgames.com/documentation/unreal-engine/navigation-system-in-unreal-engine)
- [Godot Docs: Using NavigationAgents](https://docs.godotengine.org/en/stable/tutorials/navigation/navigation_using_navigationagents.html)
- Origem: conteúdo original EloNext, MIT.
