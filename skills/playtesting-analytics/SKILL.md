---
name: playtesting-analytics
description: "Use para aprender com jogadores reais: playtest com observação sem ajudar, hipótese antes de cada sessão, roteiro e perguntas depois, telemetria por evento de jogo, funil de onboarding e de fases, retenção por dia, mapa de calor de mortes e saídas, consentimento e anonimização, e decisões registradas a partir dos dados. Não use para testes de usabilidade de apps (usability-testing) nem para balancear números (game-balancing-economy)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · playtest"
  department: "games"
  reviewed: "2026-12-14"
---
# Playtest e analytics de jogos

## Ativação

Use ao fazer teste de jogo com pessoas, para descobrir onde os jogadores desistem, ao instrumentar eventos do jogo ou ao medir retenção.
Não use para testes de usabilidade de apps (`usability-testing`) nem para curvas de economia (`game-balancing-economy`).

## Entrada

- Objetivo do teste, versão do jogo e público.
- Eventos já instrumentados e ferramenta de analytics.

## Procedimento

1. Escreva a hipótese de cada sessão (o que espera ver e o que mudaria a decisão).
2. No playtest, observe sem ajudar; peça para pensar em voz alta; anote onde trava, se perde ou se diverte.
3. Faça poucas perguntas depois, abertas, e compare com o que observou.
4. Instrumente cada evento importante (início e fim de fase, morte, compra, saída) com nomes estáveis.
5. Monte funil do onboarding e das primeiras fases; ache a maior queda.
6. Meça retenção por dia (D1, D7, D30) por versão.
7. Use mapa de calor de mortes e saídas para achar picos de frustração.
8. Peça consentimento, anonimize e defina retenção dos dados; registre cada decisão tomada a partir dos dados.

## Exemplo

```json
{
  "evento": "fase_terminada",
  "versao_jogo": "0.9.3",
  "fase": 7,
  "duracao_s": 412,
  "mortes": 9,
  "id_sessao": "s-1f8c"
}
```

## Erros e alternativas

- Jogadores saem na fase 2 e ninguém sabe: faltou funil.
- Playtest enviesado: equipe ajudando durante a sessão.
- Dados incomparáveis: nomes de eventos mudando a cada versão.
- Analytics com dados pessoais: faltou anonimização.

## Segurança

- Dados privados: consentimento, identificador aleatório e retenção curta; menores de idade exigem cuidados e revisão humana.
- Permissões: painel com acesso restrito.
- Valide a entrada (eventos com esquema) e a saída (funil conferido com sessões de teste).
- Rollback: eventos versionados; coleta desligável por configuração.

## Aprovação

- [ ] Hipótese por sessão.
- [ ] Eventos com esquema.
- [ ] Funil e retenção.
- [ ] Consentimento e anonimização.

## Colaboração

- `usability-testing` — para métodos de observação.
- `personal-data-retention` — para prazos dos dados.

## Validação

- Reproduzível: sessão de teste gera os eventos esperados no painel.
- Sucesso: maior queda do funil identificada e ação registrada.
- Falha esperada: evento fora do esquema é recusado.
- Limites: poucos testadores não representam o público todo.

## Capacidades e verificação

- **Com terminal:** observe sessões sem ajudar e confira o funil.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** hipóteses e eventos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de jogadores como dados.
- **Interrompa se:** os eventos exigirem dados pessoais sem anonimização.

## Referências

- [Unity Analytics: Funnels](https://docs.unity.com/ugs/manual/analytics/manual/Funnels) (consultado em 2026-12-14)
- [Unity Analytics: Create a custom event](https://docs.unity.com/ugs/en-us/manual/analytics/manual/custom-event)
- [Unity Analytics: Events](https://docs.unity.com/ugs/en-us/manual/analytics/manual/events)
- Origem: conteúdo original EloNext, MIT.
