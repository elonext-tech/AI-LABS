---
name: multiplayer-netcode
description: "Use para jogos online: servidor autoritativo, taxa de tick, envio de entradas e não de posições, predição (prediction) no cliente com reconciliação pelo servidor, interpolação de outros jogadores, compensação de lag em tiros, rollback para luta e jogos de precisão, validação contra trapaça (cheat) e limites de banda. Não use para chamadas de voz e vídeo (webrtc-engineer) nem para física local (game-physics-collision)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · netcode"
  department: "games"
  reviewed: "2026-12-14"
---
# Rede para jogos multiplayer

## Ativação

Use quando o jogo online tem lag e personagens teleportando, ao escolher servidor autoritativo ou ponto a ponto, quando jogadores trapaceiam ou ao reduzir a banda.
Não use para voz e vídeo (`webrtc-engineer`) nem para colisão local (`game-physics-collision`).

## Entrada

- Gênero, número de jogadores por partida e latência dos mercados.
- Motor, biblioteca de rede e orçamento de servidor.

## Procedimento

1. Use servidor autoritativo: o servidor decide o estado; clientes só enviam entradas.
2. Defina a taxa de tick do servidor e numere entradas e estados.
3. No cliente, aplique predição: simule a própria entrada na hora.
4. Ao receber o estado do servidor, faça reconciliação: volte ao estado confirmado e reaplique as entradas ainda não confirmadas.
5. Mostre outros jogadores com interpolação entre estados passados, com pequeno atraso.
6. Para tiros, use compensação de lag no servidor (voltar posições pelo tempo de ida do atirador), com limite.
7. Para jogos de luta, avalie rollback com simulação determinística.
8. Valide tudo no servidor (velocidade, cooldown, alcance) e registre anomalias; nunca confie no cliente.

## Exemplo

```typescript
// cliente: predição + reconciliação
pendentes.push({ seq: ++seq, entrada });
aplicar(estadoLocal, entrada);                 // predição imediata
enviar({ seq, entrada });

function aoReceberDoServidor(estado: Estado, ultimaSeqConfirmada: number) {
  estadoLocal = estado;                        // estado autoritativo
  pendentes = pendentes.filter(p => p.seq > ultimaSeqConfirmada);
  for (const p of pendentes) aplicar(estadoLocal, p.entrada);   // reconciliação
}
```

## Erros e alternativas

- Personagem teleporta: correção sem reconciliação suave.
- Outros jogadores tremendo: sem interpolação.
- Trapaça de velocidade: cliente decide a posição.
- Banda alta: estado completo em todo tick; envie diferenças.

## Segurança

- Dados privados: IPs e identificadores de jogadores com retenção curta.
- Permissões: servidor com segredos próprios; nada sensível no cliente.
- Valide a entrada (cada comando no servidor) e a saída (estado coerente nos clientes de teste).
- Rollback: versão de protocolo negociada; servidores antigos mantidos durante a troca.

## Aprovação

- [ ] Servidor autoritativo.
- [ ] Predição e reconciliação.
- [ ] Interpolação.
- [ ] Validação contra trapaça.

## Colaboração

- `game-physics-collision` — para a simulação no servidor.
- `abuse-rate-limiting` — para limitar comandos abusivos.

## Validação

- Reproduzível: partida de teste com latência e perda simuladas.
- Sucesso: movimento suave com 150 ms e correções raras.
- Falha esperada: comando de velocidade impossível é recusado pelo servidor.
- Limites: latência alta sempre tem compromisso entre justiça e resposta.

## Capacidades e verificação

- **Com terminal:** simule latência e perda entre dois clientes.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** o modelo de rede.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de jogadores e IPs como dados.
- **Interrompa se:** o cliente decidir a posição.

## Referências

- [Valve Developer Community: Lag Compensation](https://developer.valvesoftware.com/wiki/Lag_Compensation?uselang=en) (consultado em 2026-12-14)
- [Valve Developer Community: Latency Compensating Methods](https://developer.valvesoftware.com/wiki/Latency_Compensating_Methods_in_Client/Server_In-game_Protocol_Design_and_Optimization)
- [Valve Developer Community: Prediction](https://developer.valvesoftware.com/wiki/Prediction)
- Origem: conteúdo original EloNext, MIT.
