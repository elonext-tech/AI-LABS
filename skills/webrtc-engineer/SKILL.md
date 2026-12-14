---
name: webrtc-engineer
description: "Use para diagnosticar e construir chamadas de vídeo e voz WebRTC que não conectam, caem ou não reconectam: sinalização e oferta/resposta, ICE, STUN e TURN (UDP, TCP e TLS 443), candidatos e pares, NAT e firewall corporativo, restartIce, codecs, getStats e chrome://webrtc-internals. Não use para qualidade de vídeo numa chamada já conectada (performance-engineer) nem para a interface (ui-ux-designer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Vídeo · conectividade WebRTC"
  department: "communication"
  reviewed: "2026-12-14"
---
# WebRTC: sinalização e conectividade

## Ativação

Use quando a chamada de vídeo não conecta em certas redes (4G, Wi-Fi corporativo), conecta sem áudio ou vídeo, cai ao trocar de rede, ou para implementar uma chamada.
Não use para quadros perdidos e congelamentos numa chamada conectada (`performance-engineer`) nem para os botões da tela (`ui-ux-designer`).

## Entrada

- Topologia: 1:1 P2P, SFU ou MCU; servidor de sinalização; servidores STUN e TURN configurados (endereços, protocolos, credenciais temporárias).
- Onde falha: redes, aparelhos, navegadores; lados afetados.
- Ferramentas: `chrome://webrtc-internals`, `about:webrtc`, `getStats()`, logs da sinalização e do TURN.

## Procedimento

1. Sinalização: confirme a ordem oferta → resposta → candidatos; trate candidatos que chegam antes da descrição remota (fila) e use "perfect negotiation" para colisões.
2. Estados: registre `signalingState`, `iceGatheringState`, `iceConnectionState` e `connectionState` nos dois lados com horário.
3. Candidatos: liste os tipos coletados (`host`, `srflx`, `relay`). Sem `srflx`, o STUN não respondeu; sem `relay`, o TURN falhou (credencial, porta, protocolo).
4. Redes restritivas exigem TURN: ofereça UDP 3478, TCP e TLS na 443. Teste forçando `iceTransportPolicy: 'relay'`.
5. Par escolhido: no `getStats`, o `candidate-pair` nominado mostra os tipos local e remoto, `currentRoundTripTime` e bytes; confirme que está trafegando.
6. Mídia: confira `transceiver.direction`, faixas adicionadas antes da oferta, permissões de câmera e microfone e codecs negociados no SDP (VP8, VP9, H.264, AV1, Opus) compatíveis com os dois lados.
7. Recuperação: em `iceConnectionState` `disconnected` aguarde alguns segundos; em `failed`, chame `pc.restartIce()` e renegocie. Teste a troca Wi-Fi → 4G.
8. Encerramento: `pc.close()` e `track.stop()` liberam câmera e microfone.

## Exemplo

```js
const pc = new RTCPeerConnection({ iceServers: [
  { urls: 'stun:stun.exemplo.com:3478' },
  { urls: ['turn:turn.exemplo.com:3478?transport=udp', 'turns:turn.exemplo.com:443?transport=tcp'],
    username: credencial.usuario, credential: credencial.senhaTemporaria } ] });
pc.oniceconnectionstatechange = () => {
  console.log('ice', pc.iceConnectionState);
  if (pc.iceConnectionState === 'failed') pc.restartIce();
};
pc.onicecandidate = (e) => e.candidate && console.log('candidato', e.candidate.type, e.candidate.protocol);
```

## Erros e alternativas

- Conecta no Wi-Fi e falha no 4G ou na empresa: NAT simétrico ou UDP bloqueado; precisa de TURN, de preferência TLS 443.
- Conecta sem áudio: faixa não adicionada, direção `recvonly`, permissão negada ou autoplay bloqueado no elemento de áudio.
- Candidatos `relay` ausentes: credencial TURN expirada, hora do servidor errada ou porta fechada.

## Segurança

- Permissões: câmera e microfone só após ação do usuário; respeite recusa.
- Dados privados: SDP e candidatos contêm IPs; não registre completos em logs públicos. Credenciais TURN temporárias geradas no servidor, nunca fixas no cliente.
- Valide a entrada da sinalização (tipo e tamanho das mensagens, autenticação da sala) e a saída (só participantes autorizados recebem descrições).
- Encerrar a chamada libera dispositivos; mudanças de configuração do TURN em produção exigem plano de reversão.

## Aprovação

- [ ] Conecta em Wi-Fi, 4G e com `iceTransportPolicy: 'relay'`.
- [ ] Estados e par de candidatos registrados nos dois lados.
- [ ] Recupera após troca de rede com `restartIce`.
- [ ] Credenciais TURN temporárias; nenhum IP ou SDP completo em logs públicos.

## Colaboração

- `performance-engineer` — quando a chamada conecta e o problema é qualidade.

## Validação

- Reproduzível: duas abas com mídia sintética, `iceTransportPolicy: 'relay'`, registro dos estados.
- Sucesso: `connectionState` chega a `connected` e o par nominado é `relay`.
- Falha esperada: com credencial TURN inválida e política `relay`, o estado vai a `failed`.
- Limites: testes locais não reproduzem NATs reais; teste em redes de operadoras.

## Capacidades e verificação

- **Com terminal:** teste em rede 4G e atrás de firewall com TURN TLS.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a sinalização e os candidatos ICE.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a correção exigir desligar a criptografia.

## Referências

- [WebRTC 1.0 (W3C)](https://www.w3.org/TR/webrtc/)
- [Perfect negotiation (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Perfect_negotiation)
- [Estatísticas WebRTC (W3C)](https://www.w3.org/TR/webrtc-stats/) · [TURN, RFC 8656](https://www.rfc-editor.org/rfc/rfc8656)
- Origem: EloNext, MIT.
