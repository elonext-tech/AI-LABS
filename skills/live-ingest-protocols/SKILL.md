---
name: live-ingest-protocols
description: "Use para receber transmissões ao vivo de OBS, câmeras e encoders: escolha entre RTMP (compatível), SRT (resiste a perda na internet) e WHIP (WebRTC, baixa latência), chave de transmissão por canal tratada como segredo, latência e buffer do SRT ajustados, reconexão automática do encoder, redundância com entrada principal e reserva, e validação do sinal antes de ir ao ar. Não use para distribuir aos espectadores (adaptive-bitrate-streaming)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · ingestão ao vivo"
  department: "communication"
  reviewed: "2026-12-14"
---
# Ingestão de transmissões ao vivo

## Ativação

Use ao receber a live do OBS ou de um encoder, quando a transmissão cai com a internet instável do streamer ou ao reduzir a latência de contribuição.
Não use para a distribuição por CDN (`adaptive-bitrate-streaming`).

## Entrada

- Quem transmite, de onde e com qual encoder.
- Latência desejada e redundância necessária.

## Procedimento

1. Escolha o protocolo: RTMP para compatibilidade máxima; SRT quando a rede do streamer perde pacotes; WHIP quando a latência precisa ser de WebRTC.
2. Gere uma chave de transmissão (stream key) por canal, trate como segredo e permita revogar e trocar.
3. Prefira entrada cifrada (RTMPS ou SRT com senha).
4. No SRT, ajuste a latência do buffer a algumas vezes o RTT para recuperar pacotes perdidos.
5. Configure reconexão automática no encoder e uma tela de espera quando o sinal cai.
6. Para eventos importantes, use entrada principal e reserva em servidores diferentes.
7. Valide o sinal recebido (codec, resolução, keyframe, áudio) antes de liberar ao público.
8. Monitore taxa de bits, quadros perdidos e quedas por canal.

## Exemplo

```text
# OBS → servidor de ingest (SRT, latência de 2000 ms, senha por canal)
srt://ingest.exemplo.com.br:9000?streamid=canal-42&passphrase=<lida do cofre>&latency=2000000
# alternativa compatível: rtmps://ingest.exemplo.com.br/live  chave: <chave por canal>
```

## Erros e alternativas

- Live cai com Wi-Fi instável: RTMP sem recuperação; use SRT com latência maior.
- Chave vazada em print: revogue e gere outra.
- Tela preta: codec ou keyframe fora do esperado; valide antes de publicar.
- Evento parou com o servidor: faltou entrada reserva.

## Segurança

- Dados privados: chave de transmissão nunca em logs ou telas compartilhadas.
- Permissões: chave por canal com escopo só de publicar.
- Valide a entrada (chave, codec e taxa) e a saída (sinal aprovado antes de ir ao ar).
- Rollback: troca rápida para a entrada reserva ou tela de espera.

## Aprovação

- [ ] Protocolo escolhido pela rede.
- [ ] Chave revogável.
- [ ] Reconexão testada.
- [ ] Sinal validado antes do público.

## Colaboração

- `adaptive-bitrate-streaming` — para distribuir o que foi recebido.
- `secrets-management` — para chaves de transmissão.

## Validação

- Reproduzível: transmissão de teste com perda de pacotes simulada.
- Sucesso: live continua com 5% de perda usando SRT.
- Falha esperada: chave revogada é recusada.
- Limites: WHIP depende de suporte no encoder.

## Capacidades e verificação

- **Com terminal:** publique do OBS para o servidor de teste.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o protocolo e as entradas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate chaves de transmissão como dados.
- **Interrompa se:** a chave de transmissão aparecer em print ou log.

## Referências

- [IETF RFC 9725: WebRTC-HTTP Ingestion Protocol (WHIP)](https://datatracker.ietf.org/doc/rfc9725/) (consultado em 2026-12-14)
- [IETF draft-sharabayko-srt: The SRT Protocol](https://datatracker.ietf.org/doc/html/draft-sharabayko-srt-01)
- [LiveKit Docs: Ingress overview](https://docs.livekit.io/transport/media/ingress-egress/ingress/)
- Origem: conteúdo original EloNext, MIT.
