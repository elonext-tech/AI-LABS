---
name: simulcast-bandwidth
description: "Use para controlar o vídeo enviado em chamadas WebRTC: simulcast com duas ou três camadas, SVC com scalabilityMode, maxBitrate e resolução por camada, degradationPreference (resolução ou quadros), estimativa de banda e controle de congestionamento, e limites para quem tem internet ruim não derrubar a qualidade de todos. Não use para renderizar a grade (multi-stream-rendering) nem para escolher o servidor de mídia (sfu-media-servers)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · simulcast e banda"
  department: "communication"
  reviewed: "2026-12-14"
---
# Simulcast, SVC e controle de banda

## Ativação

Use quando quem tem internet ruim derruba a qualidade de todos, ao configurar simulcast ou SVC, ao limitar a banda de envio da câmera ou quando o vídeo congela com rede oscilando.
Não use para os tiles na tela (`multi-stream-rendering`) nem para a escolha do SFU (`sfu-media-servers`).

## Entrada

- Tipo de chamada (um a um, grupo, palestra) e conteúdo (rosto, tela).
- Codecs suportados e estatísticas de envio.

## Procedimento

1. Com SFU em grupo, envie simulcast (ex.: 3 camadas) ou SVC, para cada pessoa receber a camada que aguenta.
2. Defina maxBitrate e scaleResolutionDownBy por camada; não deixe a camada alta sem teto.
3. Com VP9 ou AV1, avalie SVC via scalabilityMode (ex.: L1T3, L3T3) em vez de simulcast.
4. Escolha degradationPreference: maintain-framerate para pessoas, maintain-resolution para tela com texto.
5. Confie na estimativa de banda do navegador e no controle de congestionamento; não force taxa fixa alta.
6. Desligue camadas que ninguém assiste (o SFU informa) para economizar CPU e banda.
7. Meça por camada com getStats: qualityLimitationReason, bytesSent e quadros codificados.
8. Teste com rede limitada e perda simulada antes de mudar valores em produção.

## Exemplo

```javascript
pc.addTransceiver(cameraTrack, {
  direction: 'sendonly',
  sendEncodings: [
    { rid: 'q', scaleResolutionDownBy: 4, maxBitrate: 150_000 },
    { rid: 'h', scaleResolutionDownBy: 2, maxBitrate: 500_000 },
    { rid: 'f', maxBitrate: 1_500_000 }
  ]
});
```

## Erros e alternativas

- Todos ruins por causa de um: sem simulcast, o SFU só tem uma camada.
- Texto da tela borrado: degradação por resolução; mantenha a resolução para tela.
- CPU no máximo: três camadas em aparelho fraco; reduza camadas.
- Congela em rede móvel: maxBitrate alto demais na camada única.

## Segurança

- Dados privados: estatísticas sem identificar a pessoa.
- Permissões: nenhuma além da câmera já concedida.
- Valide a entrada (parâmetros aceitos em getParameters) e a saída (camadas ativas em getStats).
- Rollback: perfil de codificação anterior mantido por configuração.

## Aprovação

- [ ] Camadas com teto.
- [ ] Preferência de degradação por conteúdo.
- [ ] Camadas sem assinante desligadas.
- [ ] Teste com rede limitada.

## Colaboração

- `multi-stream-rendering` — para pedir a camada pelo tamanho do tile.
- `performance-engineer` — para medir limitação por CPU ou banda.

## Validação

- Reproduzível: chamada de teste com perfis de rede fixos.
- Sucesso: participante com rede ruim recebe camada baixa sem afetar os outros.
- Falha esperada: sem simulcast, o teste mostra todos limitados.
- Limites: suporte a SVC varia por navegador e codec.

## Capacidades e verificação

- **Com terminal:** compare camadas recebidas com rede limitada.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os encodings e o SFU.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a configuração derrubar aparelho fraco com três camadas.

## Referências

- [W3C: Scalable Video Coding (SVC) Extension for WebRTC](https://www.w3.org/TR/webrtc-svc/) (consultado em 2026-12-14)
- [IETF RFC 8853: Using Simulcast in SDP and RTP Sessions](https://www.rfc-editor.org/rfc/rfc8853.pdf)
- [IETF RFC 8836: Congestion Control Requirements for Interactive Real-Time Media](https://datatracker.ietf.org/doc/html/rfc8836)
- Origem: conteúdo original EloNext, MIT.
