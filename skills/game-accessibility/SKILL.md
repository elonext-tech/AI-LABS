---
name: game-accessibility
description: "Use para tornar jogos jogáveis por mais pessoas: remapear todos os controles, legenda com quem fala e sons importantes, tamanho do texto ajustável, modos para daltonismo sem depender só de cor, opções de dificuldade e assistência, redução de movimento e tremor de câmera, indicação visual de áudio, e as diretrizes de acessibilidade de jogos como referência. Não use para acessibilidade de sites e apps (accessibility-engineering) nem para remapear controles em si (game-input-controls)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · acessibilidade em jogos"
  department: "games"
  reviewed: "2026-12-14"
---
# Acessibilidade em jogos

## Ativação

Use quando o jogo é inacessível para quem é daltônico, surdo ou tem pouca mobilidade, ao adicionar legendas e opções de acessibilidade ou antes de lançar.
Não use para WCAG em sites e apps (`accessibility-engineering`) nem para implementar mapeamento de botões (`game-input-controls`).

## Entrada

- Gênero, plataformas e opções atuais.
- Público e requisitos das lojas e plataformas.

## Procedimento

1. Use as diretrizes de acessibilidade de jogos (Game Accessibility Guidelines, Xbox Accessibility Guidelines) como checklist, começando pelo nível básico.
2. Permita remapear todos os controles e jogar sem apertar e segurar ao mesmo tempo.
3. Legenda para falas, com quem fala, e para sons importantes; tamanho e fundo ajustáveis.
4. Ofereça tamanho do texto da interface ajustável.
5. Nunca dependa só de cor (color): some forma, ícone ou padrão; ofereça modos para daltonismo.
6. Ofereça dificuldade e assistências (mais tempo, mira, pular trecho) sem punir quem usa.
7. Permita reduzir movimento: tremor de câmera, flashes, desfoque de movimento.
8. Mostre indicação visual para sons de jogo (direção de passos, alerta); teste com pessoas com deficiência.

## Exemplo

```json
{
  "acessibilidade": {
    "legendas": { "ativas": true, "tamanho": "grande", "fundo": 0.7, "falante": true },
    "texto_interface": 1.25,
    "modo_daltonismo": "deuteranopia",
    "reduzir_movimento": { "tremor_camera": false, "flashes": false },
    "dificuldade": { "tempo_extra": true, "pular_quebra_cabeca": true },
    "indicacao_visual_de_audio": true
  }
}
```

## Erros e alternativas

- Inimigo marcado só em vermelho: depende só de cor.
- Legenda minúscula: sem tamanho ajustável.
- Náusea: tremor de câmera sem opção.
- Segurar botão por 5 s: sem alternativa de alternar.

## Segurança

- Dados privados: preferências de acessibilidade salvas sem expor condição de saúde.
- Permissões: não se aplica.
- Valide a entrada (checklist por nível) e a saída (teste com pessoas com deficiência).
- Rollback: opções podem ser restauradas ao padrão.

## Aprovação

- [ ] Checklist das diretrizes.
- [ ] Remapear e legendas.
- [ ] Daltonismo e texto.
- [ ] Teste com pessoas.

## Colaboração

- `accessibility-engineering` — para menus fora do jogo e site.
- `mobile-accessibility` — para versões de celular.

## Validação

- Reproduzível: checklist aplicado a cada build de lançamento.
- Sucesso: itens básicos atendidos e teste com pessoas sem bloqueios.
- Falha esperada: informação só por cor aparece na revisão.
- Limites: necessidades variam; diretrizes não cobrem tudo.

## Capacidades e verificação

- **Com terminal:** teste cada opção com uma pessoa jogando.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** controles, legendas e opções.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate preferências do jogador como dados.
- **Interrompa se:** a opção exigir remover informação essencial.

## Referências

- [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/) (consultado em 2026-12-14)
- [Xbox Accessibility Guidelines](https://learn.microsoft.com/en-us/xbox/accessibility/guidelines)
- [Game Accessibility Guidelines: Full list](https://gameaccessibilityguidelines.com/full-list/)
- Origem: conteúdo original EloNext, MIT.
