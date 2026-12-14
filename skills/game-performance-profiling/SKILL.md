---
name: game-performance-profiling
description: "Use para manter o jogo fluido: orçamento de quadro (16,6 ms a 60 fps), medir com profiler no aparelho mínimo (min spec), separar CPU e GPU, reduzir draw call com batching e atlas, LOD e culling, pool de objetos contra picos de coleta de lixo (garbage collection), carregamento assíncrono e metas por plataforma. Não use para desempenho de páginas web (performance-engineering) nem para animações de interface (motion-performance)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · desempenho de jogos"
  department: "games"
  reviewed: "2026-12-14"
---
# Desempenho e profiling de jogos

## Ativação

Use quando o jogo cai de 60 para 30 fps, quando engasga ao aparecerem muitos inimigos, ao definir o aparelho mínimo ou quando a memória cresce durante a partida.
Não use para Core Web Vitals (`performance-engineering`) nem para animações de site (`motion-performance`).

## Entrada

- Motor, plataformas e aparelho mínimo.
- Cenas e momentos onde o desempenho cai.

## Procedimento

1. Defina o orçamento de quadro por plataforma (16,6 ms a 60 fps, 33,3 ms a 30 fps) e o aparelho mínimo.
2. Meça com o profiler do motor no aparelho real, em build de release, nas cenas piores.
3. Descubra se o gargalo é CPU ou GPU antes de mexer.
4. Na GPU: reduza draw call com batching, atlas e instancing; LOD e culling para o que está longe ou fora da tela.
5. Na CPU: tire trabalho do quadro (eventos, timers), distribua IA e física, use estruturas eficientes.
6. Evite alocação no quadro: pool de objetos para projéteis e efeitos, sem criar lixo em loops.
7. Carregue de forma assíncrona e fora da ação.
8. Compare antes e depois com a mesma cena e o mesmo aparelho.

## Exemplo

```csharp
public class PoolDeProjeteis {
    readonly Stack<Projetil> livres = new();
    readonly Projetil modelo;
    public PoolDeProjeteis(Projetil modelo, int inicial) {
        this.modelo = modelo;
        for (int i = 0; i < inicial; i++) livres.Push(Object.Instantiate(modelo));
    }
    public Projetil Pegar() => livres.Count > 0 ? livres.Pop() : Object.Instantiate(modelo);
    public void Devolver(Projetil p) { p.gameObject.SetActive(false); livres.Push(p); }
}
```

## Erros e alternativas

- Engasgos periódicos: coleta de lixo por alocação no quadro; use pool.
- GPU no limite: milhares de draw calls; agrupe.
- Otimizou e nada mudou: gargalo era o outro processador.
- Bom no PC, ruim no celular: nunca medido no aparelho mínimo.

## Segurança

- Dados privados: relatórios de desempenho sem identificar jogadores.
- Permissões: não se aplica.
- Valide a entrada (cena e aparelho de teste) e a saída (tempo de quadro p95 dentro do orçamento).
- Rollback: otimizações em commits separados para reverter uma a uma.

## Aprovação

- [ ] Orçamento e aparelho mínimo definidos.
- [ ] Profiler no aparelho real.
- [ ] Gargalo identificado.
- [ ] Comparação antes e depois.

## Colaboração

- `game-loop` — para o passo fixo e o tempo do quadro.
- `mobile-performance` — para limites térmicos e de bateria.

## Validação

- Reproduzível: cena de teste gravada e repetida no mesmo aparelho.
- Sucesso: p95 do tempo de quadro dentro do orçamento.
- Falha esperada: pico de coleta de lixo aparece no profiler sem pool.
- Limites: térmica do celular muda resultados ao longo do tempo.

## Capacidades e verificação

- **Com terminal:** meça com profiler no aparelho mínimo.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem aparelho mínimo, declare o perfil usado.
- **Contexto limitado:** o quadro e o gargalo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a otimização vier sem medição.

## Referências

- [Unity Manual: Garbage collector overview](https://docs.unity3d.com/Manual/performance-garbage-collector.html) (consultado em 2026-12-14)
- [Unity Manual: Garbage collection best practices](https://docs.unity3d.com/Manual/performance-garbage-collection-best-practices.html)
- [PixiJS: Performance Tips](https://pixijs.com/8.x/guides/concepts/performance-tips)
- Origem: conteúdo original EloNext, MIT.
