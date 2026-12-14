---
name: unreal-engineering
description: "Use para projetos Unreal Engine: gameplay framework (GameMode, PlayerController, Pawn, Actor, componentes), divisão entre C++ para sistemas e Blueprint para conteúdo, UPROPERTY e UFUNCTION expostos com cuidado, Blueprints pequenos e sem lógica pesada no Tick, Unreal Insights para medir, e empacotar (packaging) por plataforma com configuração versionada. Não use para comportamento de NPC (game-ai-behavior) nem para orçamento de quadro geral (game-performance-profiling)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · Unreal"
  department: "games"
  reviewed: "2026-12-14"
---
# Engenharia com Unreal Engine

## Ativação

Use quando os Blueprints viraram espaguete, ao decidir o que fica em C++ e o que fica em Blueprint, ao organizar o gameplay framework ou ao empacotar o projeto.
Não use para árvores de comportamento de NPC (`game-ai-behavior`) nem para metas de FPS em geral (`game-performance-profiling`).

## Entrada

- Versão do Unreal, plataformas e tamanho da equipe.
- Estrutura atual de classes e Blueprints.

## Procedimento

1. Use o gameplay framework: GameMode para regras, PlayerController para entrada, Pawn ou Character para o corpo, Actor e componentes para o resto.
2. Coloque sistemas, cálculos e o que roda muito em C++; conteúdo, ajustes e montagem em Blueprint.
3. Exponha ao Blueprint só o necessário com UPROPERTY e UFUNCTION, com categorias e limites.
4. Mantenha cada Blueprint pequeno; extraia funções e componentes; nada pesado no Tick.
5. Prefira eventos e timers a checagens em todo quadro.
6. Meça com Unreal Insights e stat commands no hardware-alvo antes de otimizar.
7. Versione a configuração de empacotar (packaging) e gere builds no CI.
8. Use controle de versão com bloqueio de arquivos binários (assets) para evitar conflitos.

## Exemplo

```cpp
UCLASS()
class AMoeda : public AActor {
    GENERATED_BODY()
public:
    UPROPERTY(EditDefaultsOnly, Category = "Moeda", meta = (ClampMin = "1"))
    int32 Valor = 10;

    UFUNCTION(BlueprintCallable, Category = "Moeda")
    void Coletar(APawn* Quem);
};
```

## Erros e alternativas

- Blueprint espaguete: lógica de sistema em Blueprint; leve para C++.
- Queda de FPS: lógica no Tick de centenas de atores.
- Conflito em asset binário: falta bloqueio de arquivo.
- Build quebra só no empacotamento: referências carregadas só no editor.

## Segurança

- Dados privados: chaves de serviço fora do projeto empacotado.
- Permissões: plugins do marketplace revisados antes de entrar.
- Valide a entrada (versão e plugins) e a saída (pacote testado em cada plataforma).
- Rollback: builds versionadas e projeto com controle de versão.

## Aprovação

- [ ] Gameplay framework respeitado.
- [ ] Divisão C++ e Blueprint.
- [ ] Tick sob controle.
- [ ] Empacotamento no CI.

## Colaboração

- `game-performance-profiling` — para orçamento de quadro.
- `game-ai-behavior` — para NPCs.

## Validação

- Reproduzível: empacotamento pelo CI a partir do repositório.
- Sucesso: build roda nas plataformas-alvo dentro da meta.
- Falha esperada: valor fora do ClampMin é recusado no editor.
- Limites: APIs mudam entre versões do Unreal.

## Capacidades e verificação

- **Com terminal:** empacote a build e rode fora do editor.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** classes do gameplay framework.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a lógica de sistema ficar em Blueprint espaguete.

## Referências

- [Unreal Engine: Balancing Blueprint and C++](https://dev.epicgames.com/documentation/en-us/unreal-engine/balancing-blueprint-and-cplusplus?application_version=4.27) (consultado em 2026-12-14)
- [Unreal Engine: Blueprint Best Practices](https://dev.epicgames.com/documentation/en-us/unreal-engine/blueprint-best-practices-in-unreal-engine)
- [Unreal Engine: Packaging Your Project](https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project)
- Origem: conteúdo original EloNext, MIT.
