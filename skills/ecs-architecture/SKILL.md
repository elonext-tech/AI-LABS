---
name: ecs-architecture
description: "Use para arquitetura Entity Component System em jogos e simulações: entidade como identificador, componente só com dados, sistema com a lógica sobre uma consulta (query), composição no lugar de herança, dados contíguos para aproveitar cache, arquétipos, ordem explícita dos sistemas, eventos entre sistemas e quando não usar ECS; vale a pena com milhares de unidades na tela. Não use para o loop de tempo (game-loop) nem para medição de desempenho (game-performance-profiling)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · ECS"
  department: "games"
  reviewed: "2026-12-14"
---
# Arquitetura ECS

## Ativação

Use quando a herança de classes do jogo ficou impossível de manter, quando há milhares de unidades na tela ou ao avaliar Unity Entities, Bevy ou um ECS próprio.
Não use para passo fixo e interpolação (`game-loop`) nem para encontrar gargalos (`game-performance-profiling`).

## Entrada

- Quantidade de entidades, tipos de comportamento e motor.
- Problemas atuais de organização ou desempenho.

## Procedimento

1. Confirme a necessidade: ECS compensa com muitas entidades parecidas ou muita combinação de comportamentos; jogos pequenos vão bem com objetos simples.
2. Entidade é só um identificador; componente guarda só dados, sem métodos de jogo.
3. Sistema contém a lógica e roda sobre uma consulta (query) de componentes.
4. Monte comportamentos por composição (Posição + Velocidade + Vida) em vez de herança.
5. Mantenha dados contíguos por arquétipo para aproveitar o cache do processador.
6. Defina a ordem dos sistemas de forma explícita (entrada, física, regras, renderização).
7. Faça mudanças estruturais (criar, remover, trocar componentes) em lote, fora da iteração.
8. Use eventos ou componentes-marcador para comunicação entre sistemas.

## Exemplo

```typescript
type Entidade = number;
const posicao = new Map<Entidade, { x: number; y: number }>();
const velocidade = new Map<Entidade, { vx: number; vy: number }>();

function sistemaMovimento(dt: number) {
  for (const [e, v] of velocidade) {          // consulta: Posição + Velocidade
    const p = posicao.get(e);
    if (p) { p.x += v.vx * dt; p.y += v.vy * dt; }
  }
}
```

## Erros e alternativas

- Classe Inimigo com 12 níveis de herança: troque por composição.
- Bugs de ordem: sistemas sem ordem definida.
- Erro ao remover durante a iteração: mudanças estruturais em lote.
- ECS num jogo de 20 objetos: complexidade sem ganho.

## Segurança

- Dados privados: não se aplica ao modelo; logs de depuração sem dados de jogadores.
- Permissões: nenhuma além do motor.
- Valide a entrada (componentes de cada arquétipo) e a saída (resultado igual ao modelo antigo em testes).
- Rollback: migração por sistema, com o modelo antigo em paralelo até os testes passarem.

## Aprovação

- [ ] Necessidade confirmada.
- [ ] Componentes só com dados.
- [ ] Ordem dos sistemas explícita.
- [ ] Mudanças estruturais em lote.

## Colaboração

- `game-loop` — para o passo de tempo dos sistemas.
- `game-performance-profiling` — para medir o ganho.

## Validação

- Reproduzível: cena de teste com N entidades e semente fixa.
- Sucesso: mesmo resultado do modelo antigo com tempo menor.
- Falha esperada: sistema que remove entidade durante a iteração é pego no teste.
- Limites: ganho depende do motor e do padrão de acesso.

## Capacidades e verificação

- **Com terminal:** rode os sistemas numa cena de teste e confira a ordem.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** componentes e sistemas afetados.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o ECS não trouxer ganho para o tamanho do jogo.

## Referências

- [Bevy: bevy_ecs crate documentation](https://docs.rs/bevy_ecs/latest/bevy_ecs/) (consultado em 2026-12-14)
- [Bevy: Query](https://docs.rs/bevy/latest/bevy/ecs/system/struct.Query.html)
- [Bevy: ecs::system module](https://docs.rs/bevy/latest/bevy/ecs/system/index.html)
- Origem: conteúdo original EloNext, MIT.
