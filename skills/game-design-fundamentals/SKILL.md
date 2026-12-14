---
name: game-design-fundamentals
description: "Use para dar forma a um jogo antes e durante a produção: loop principal (core loop) em segundos, minutos e sessões, mecânicas e regras, objetivo e recompensa claros, pilares de experiência, documento de design curto e vivo, protótipo jogável cedo, escopo cortado ao que a equipe entrega, e decisões validadas com playtest. Não use para regras de interface (game-ui-hud) nem para números de economia (game-balancing-economy)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · design de jogos"
  department: "games"
  reviewed: "2026-12-14"
---
# Fundamentos de design de jogos

## Ativação

Use quando há uma ideia de jogo sem plano, quando o jogo perde a graça depois de alguns minutos, ao escrever o documento de design ou quando o escopo não cabe no prazo.
Não use para HUD e menus (`game-ui-hud`) nem para curvas e economia (`game-balancing-economy`).

## Entrada

- Ideia, público, plataforma e prazo.
- Equipe, ferramentas e referências de jogos parecidos.

## Procedimento

1. Escreva 3 a 5 pilares de experiência (o que a pessoa deve sentir); toda decisão é conferida contra eles.
2. Descreva o loop principal (core loop): o que a pessoa faz a cada poucos segundos, o que conquista em minutos e por que volta na próxima sessão.
3. Liste mecânicas e regras com entrada, resultado e feedback; corte as que não servem aos pilares.
4. Deixe objetivo e recompensa claros em cada etapa; a pessoa precisa saber o que fazer e por quê.
5. Mantenha um documento de design curto e vivo (uma página por sistema), versionado com o projeto.
6. Faça um protótipo jogável cinza em dias, antes de arte e conteúdo; teste se o loop é divertido.
7. Corte o escopo: liste o mínimo que entrega a experiência e deixe o resto num backlog.
8. Valide com playtest e mude o design pelo que as pessoas fazem, não pelo que dizem.

## Exemplo

```markdown
# Loop principal: Coletor de Cristais
- Segundos: pular entre plataformas e pegar cristais (feedback: som + número subindo)
- Minutos: completar a fase antes do tempo para abrir a próxima
- Sessões: trocar cristais por habilidades que abrem caminhos novos
Pilares: movimento preciso · descoberta · tentativas rápidas
Fora do escopo da v1: multiplayer, editor de fases
```

## Erros e alternativas

- Jogo sem graça depois de 10 minutos: loop sem progressão entre sessões.
- Projeto nunca termina: escopo maior que a equipe; corte.
- Documento de 80 páginas que ninguém lê: troque por páginas curtas por sistema.
- Arte pronta e mecânica ruim: faltou protótipo cinza.

## Segurança

- Dados privados: playtests com consentimento e sem identificar pessoas nos relatórios.
- Permissões: documento editável pela equipe, com histórico.
- Valide a entrada (pilares e público) e a saída (protótipo testado com pessoas).
- Rollback: decisões no histórico do documento; protótipos antigos guardados.

## Aprovação

- [ ] Pilares escritos.
- [ ] Loop principal descrito.
- [ ] Protótipo jogável testado.
- [ ] Escopo da versão definido.

## Colaboração

- `requirements-engineering` — para transformar o design em requisitos.
- `playtesting-analytics` — para validar com jogadores.

## Validação

- Reproduzível: mesmo protótipo testado com pessoas novas a cada iteração.
- Sucesso: pessoas entendem o objetivo e querem jogar de novo.
- Falha esperada: mecânica que contraria os pilares é cortada.
- Limites: diversão só se confirma com playtest.

## Capacidades e verificação

- **Com terminal:** teste o protótipo cinza com jogadores.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o loop e o escopo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o escopo passar da equipe.

## Referências

- [Unity Learn: Fill out a game design document](https://learn.unity.com/tutorial/fill-out-a-game-design-document?version=2022.3) (consultado em 2026-12-14)
- [MDN: Anatomy of a video game](https://developer.mozilla.org/en-US/docs/Games/Anatomy)
- [Unity Learn: Planning a game](https://learn.unity.com/pathway/game-development/unit/planning-a-game?version=6.3)
- Origem: conteúdo original EloNext, MIT.
