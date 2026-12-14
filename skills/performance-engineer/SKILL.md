---
name: performance-engineer
description: "Use para diagnosticar desempenho de mídia em chamadas WebRTC: quadros perdidos, congelamentos, FPS, jitter, perda de pacotes, limitação por CPU ou banda, medidos com getStats em deltas por intervalo. Não use para páginas lentas ou Core Web Vitals (performance-engineering) nem para falha de conexão ICE (webrtc-engineer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Vídeo · desempenho de mídia em tempo real"
  department: "communication"
  reviewed: "2026-12-14"
---
# Desempenho de mídia em tempo real

## Ativação

Use quando a chamada conecta, mas o vídeo trava, congela, cai de resolução ou o áudio picota.
Não use quando a chamada nem conecta (`webrtc-engineer`) ou quando o problema é a página em si (`performance-engineering`).

## Entrada

- Lado afetado (envio ou recepção), aparelho, navegador, rede, número de participantes e codec negociado.
- Ferramentas: `RTCPeerConnection.getStats()`, `chrome://webrtc-internals` (Chrome) ou `about:webrtc` (Firefox), monitor de CPU do sistema.
- Defina a janela de medida (por exemplo 60 s após estabilizar) e a mesma rede para comparar.

## Procedimento

1. Amostre `getStats()` a cada 1 s. Os contadores são cumulativos: calcule deltas por intervalo e reinicie a base quando `ssrc` ou o id do relatório mudar (renegociação, troca de câmera).
2. Recepção (`inbound-rtp`, `kind: video`): FPS = Δ`framesDecoded`/Δt; perda de quadros = Δ`framesDropped`; congelamentos = Δ`freezeCount` e Δ`totalFreezesDuration`; atraso do buffer = Δ`jitterBufferDelay`/Δ`jitterBufferEmittedCount`; perda = Δ`packetsLost`/(Δ`packetsReceived`+Δ`packetsLost`); `jitter` em segundos.
3. Envio (`outbound-rtp`): `qualityLimitationReason` (`cpu`, `bandwidth`, `none`), `framesPerSecond`, `frameWidth`/`frameHeight`, tempo de codificação = Δ`totalEncodeTime`/Δ`framesEncoded`.
4. Transporte (`candidate-pair` nominado): `currentRoundTripTime` e `availableOutgoingBitrate`.
5. Classifique: CPU (codificação lenta, `qualityLimitationReason: cpu`), rede (perda, jitter, banda baixa) ou renderização (decodifica, mas descarta quadros na tela).
6. Mude uma variável por vez: resolução de captura, `maxBitrate`/`scaleResolutionDownBy` via `RTCRtpSender.setParameters`, codec, número de vídeos renderizados. Compare na mesma rede e duração.

## Exemplo

```js
let prev = new Map();
setInterval(async () => {
  for (const s of (await pc.getStats()).values()) {
    if (s.type !== 'inbound-rtp' || s.kind !== 'video') continue;
    const p = prev.get(s.id);
    if (p) {
      const dt = (s.timestamp - p.timestamp) / 1000;
      console.log({ fps: (s.framesDecoded - p.framesDecoded) / dt,
                    dropped: s.framesDropped - p.framesDropped,
                    freezes: (s.freezeCount ?? 0) - (p.freezeCount ?? 0) });
    }
    prev.set(s.id, s);
  }
}, 1000);
```

## Erros e alternativas

- Campo `undefined`: o navegador não implementa aquela métrica; registre e use as disponíveis (confira a tabela de compatibilidade da MDN).
- Valores negativos: a base não foi reiniciada após mudança de `ssrc`.
- Sem acesso ao outro lado: meça só o lado local e declare a limitação; não infira a causa remota.

## Segurança

- Permissões: câmera e microfone só com consentimento; use vídeo sintético (`--use-fake-device-for-media-stream` no Chrome de teste) sempre que possível.
- Dados privados: não registre SDP completo, IPs de candidatos nem conteúdo de mídia; exporte só números agregados.
- Valide a entrada dos parâmetros enviados (`maxBitrate` positivo, escala ≥ 1) e confira a saída de `setParameters` (promessa rejeitada indica parâmetro inválido).
- Ajustes de codificação devem ser reversíveis; guarde os parâmetros originais do `sender` para restaurar.

## Aprovação

- [ ] Medidas em deltas, mesma duração e rede, antes e depois.
- [ ] Gargalo classificado (CPU, rede ou renderização) com a métrica que o prova.
- [ ] Ganho em FPS, congelamentos ou quadros perdidos maior que a variação entre execuções.
- [ ] Nenhum dado pessoal ou SDP nos registros.

## Colaboração

- `multi-stream-rendering` — quando o gargalo for renderizar muitos vídeos na mesma tela.

## Validação

- Reproduzível: duas abas com mídia sintética 720p30, rede local, 60 s, coleta pelo script acima.
- Sucesso: FPS próximo de 30 e zero congelamentos sem limitação.
- Falha esperada: com limitação de CPU no DevTools, `qualityLimitationReason` passa a `cpu` e o FPS cai.
- Limites: loopback local não representa redes móveis; aparelhos reais podem limitar por temperatura.

## Capacidades e verificação

- **Com terminal:** colete getStats em intervalos durante a chamada de teste.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem acesso ao outro lado, meça só o local e declare.
- **Contexto limitado:** as métricas de mídia.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a conclusão exigir inferir a causa remota sem dados.

## Referências

- [Identificadores de estatísticas WebRTC (W3C)](https://www.w3.org/TR/webrtc-stats/)
- [RTCInboundRtpStreamStats (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/RTCInboundRtpStreamStats)
- [RTCRtpSender.setParameters (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setParameters)
- Origem: EloNext, MIT.
