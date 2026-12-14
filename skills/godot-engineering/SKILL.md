---
name: godot-engineering
description: "Use para jogos no Godot: árvore de cena com nó de responsabilidade única, cena reutilizável como componente, sinal para comunicação de baixo para cima, autoload só para estado global de verdade, GDScript tipado, _physics_process para movimento e física, Resource para dados, e exportar para desktop, web e celular com predefinições versionadas. Não use para salvar progresso (game-save-systems) nem para mapeamento de controles (game-input-controls)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · Godot"
  department: "games"
  reviewed: "2026-12-14"
---
# Engenharia com Godot

## Ativação

Use ao começar um jogo no Godot, quando cenas ficam acopladas, ao decidir entre sinal e chamada direta ou ao exportar para web e celular.
Não use para formato e versão do save (`game-save-systems`) nem para remapear controles (`game-input-controls`).

## Entrada

- Versão do Godot, tipo de jogo (2D, 3D) e plataformas.
- Estrutura atual de cenas e scripts.

## Procedimento

1. Monte cada parte do jogo como cena própria (jogador, inimigo, HUD) e instancie; uma cena não deve depender de onde foi colocada.
2. Comunique de baixo para cima com sinal (signal) e de cima para baixo com chamada direta; evite caminhos longos de nó.
3. Use autoload só para estado realmente global (configurações, troca de cena); o resto fica nas cenas.
4. Escreva GDScript tipado para pegar erros cedo e ganhar desempenho.
5. Movimento e física em _physics_process; visual e interface em _process.
6. Guarde dados de design em Resource (.tres), editáveis no inspetor.
7. Versione as predefinições de exportar (export) e teste cada plataforma cedo.
8. Para web, confira tamanho do pacote, threads e áudio após interação.

## Exemplo

```gdscript
extends CharacterBody2D
signal vida_mudou(valor: int)

@export var velocidade: float = 220.0
var vida: int = 3

func _physics_process(delta: float) -> void:
    var direcao := Input.get_vector("esquerda", "direita", "cima", "baixo")
    velocity = direcao * velocidade
    move_and_slide()

func receber_dano(valor: int) -> void:
    vida -= valor
    vida_mudou.emit(vida)
```

## Erros e alternativas

- Cena quebra quando movida: usa get_node com caminho absoluto; use sinal.
- Autoload gigante: estado de fase em global; devolva às cenas.
- Física tremendo: movimento em _process.
- Export para web sem som: áudio antes de interação do usuário.

## Segurança

- Dados privados: nenhuma chave de serviço no projeto exportado.
- Permissões: plugins do editor revisados.
- Valide a entrada (versão do Godot fixada) e a saída (export testado em cada plataforma).
- Rollback: projeto versionado; predefinições de export no repositório.

## Aprovação

- [ ] Cenas independentes.
- [ ] Sinais para cima.
- [ ] Física no passo fixo.
- [ ] Export testado por plataforma.

## Colaboração

- `game-save-systems` — para salvar o progresso.
- `game-input-controls` — para ações e remapeamento.

## Validação

- Reproduzível: export a partir do repositório na versão fixada.
- Sucesso: cada cena roda sozinha e o jogo exporta para as plataformas-alvo.
- Falha esperada: script tipado acusa tipo errado no editor.
- Limites: recursos variam entre Godot 3 e 4.

## Capacidades e verificação

- **Com terminal:** rode a cena isolada e confira sinais.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** a árvore de cena.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a solução exigir caminho absoluto entre cenas.

## Referências

- [Godot Docs: Scene organization](https://docs.godotengine.org/en/stable/tutorials/best_practices/scene_organization.html) (consultado em 2026-12-14)
- [Godot Docs: Autoloads versus regular nodes](https://docs.godotengine.org/en/stable/tutorials/best_practices/autoloads_versus_regular_nodes.html)
- [Godot Docs: Physics introduction](https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html)
- Origem: conteúdo original EloNext, MIT.
