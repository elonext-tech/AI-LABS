---
name: unity-engineering
description: "Use para projetos Unity organizados e rápidos: MonoBehaviour pequenos com responsabilidade única, menos lógica em Update, prefab e variantes, ScriptableObject para dados e configuração, assembly definition para compilar rápido e separar camadas, Addressables para carregar sob demanda, cena por contexto, Profiler antes de otimizar e versão do editor fixada. Não use para arquitetura ECS pura (ecs-architecture) nem para medição detalhada de desempenho (game-performance-profiling)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · Unity"
  department: "games"
  reviewed: "2026-12-14"
---
# Engenharia com Unity

## Ativação

Use quando o projeto Unity fica lento para compilar ou rodar, quando scripts no Update se espalham, ao organizar cenas e prefabs ou ao separar dados de comportamento.
Não use para Entities e DOTS (`ecs-architecture`) nem para orçamento de quadro e engasgos (`game-performance-profiling`).

## Entrada

- Versão do Unity, plataformas-alvo e estrutura atual do projeto.
- Principais problemas (compilação, desempenho, organização).

## Procedimento

1. Fixe a versão do editor e dos pacotes no projeto; atualize de propósito, com branch e teste.
2. Mantenha cada MonoBehaviour pequeno e com uma responsabilidade; prefira eventos a buscar objetos em todo quadro.
3. Tire do Update o que não precisa rodar todo quadro (timers, eventos, corrotinas).
4. Use prefab e variantes para objetos reutilizados; evite cópias soltas na cena.
5. Guarde dados de design (armas, inimigos, fases) em ScriptableObject, separados do código.
6. Divida o código em assembly definition por camada (núcleo, jogo, editor, testes) para compilar rápido.
7. Carregue conteúdo grande com Addressables, sob demanda, e libere quando sair da cena.
8. Meça no Profiler, no aparelho-alvo, antes de qualquer otimização.

## Exemplo

```csharp
[CreateAssetMenu(menuName = "Jogo/Inimigo")]
public class DadosInimigo : ScriptableObject {
    public int vida = 30;
    public float velocidade = 3.5f;
}

public class Inimigo : MonoBehaviour {
    [SerializeField] DadosInimigo dados;
    int vidaAtual;
    void OnEnable() => vidaAtual = dados.vida;
    public void ReceberDano(int valor) {
        vidaAtual -= valor;
        if (vidaAtual <= 0) gameObject.SetActive(false); // devolve ao pool
    }
}
```

## Erros e alternativas

- Compilação de 40 s a cada mudança: tudo num assembly; divida.
- FindObjectOfType no Update: busque uma vez ou use eventos.
- Valores de design no código: mova para ScriptableObject.
- Memória cresce entre cenas: Addressables carregados e nunca liberados.

## Segurança

- Dados privados: nenhuma chave de serviço no projeto; use configuração do servidor.
- Permissões: pacotes de terceiros revisados antes de entrar.
- Valide a entrada (versão e pacotes fixados) e a saída (build no aparelho-alvo medido).
- Rollback: projeto versionado com Git LFS para arquivos grandes; atualização do editor em branch.

## Aprovação

- [ ] Versão fixada.
- [ ] Dados em ScriptableObject.
- [ ] Assemblies separados.
- [ ] Profiler antes de otimizar.

## Colaboração

- `game-performance-profiling` — para medir antes de otimizar.
- `ecs-architecture` — quando há milhares de entidades.

## Validação

- Reproduzível: build limpa a partir do repositório na versão fixada.
- Sucesso: compilação e quadro dentro da meta no aparelho-alvo.
- Falha esperada: script que depende de objeto inexistente falha no teste de cena.
- Limites: comportamento muda entre versões do editor.

## Capacidades e verificação

- **Com terminal:** compile e meça o tempo de recompilação após dividir assemblies.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** scripts e assemblies.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a mudança exigir lógica pesada no Update.

## Referências

- [Unity Manual: ScriptableObject](https://docs.unity3d.com/Manual/class-ScriptableObject.html) (consultado em 2026-12-14)
- [Unity Manual: Assembly definitions](https://docs.unity3d.com/Manual/assembly-definitions-intro.html)
- [Unity Manual: Garbage collector overview](https://docs.unity3d.com/Manual/performance-garbage-collector.html)
- Origem: conteúdo original EloNext, MIT.
