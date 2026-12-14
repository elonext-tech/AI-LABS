---
name: adaptive-bitrate-streaming
description: "Use para transmitir vídeo ao vivo ou sob demanda para muitas pessoas com HLS ou DASH: rendition em várias resoluções e taxas, segmentos e playlist (manifesto), CMAF para servir os dois formatos, HLS de baixa latência (low-latency) com partes curtas, CDN com cache correto para segmentos e manifestos, e janela de DVR. Não use para chamadas interativas (sfu-media-servers) nem para gerar as versões do vídeo (video-transcoding)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · streaming adaptativo"
  department: "communication"
  reviewed: "2026-12-14"
---
# Streaming adaptativo HLS e DASH

## Ativação

Use ao montar uma live para milhares de pessoas, ao reduzir o atraso da transmissão, ao servir vídeo sob demanda ou quando a CDN entrega playlist velha.
Não use para reunião com conversa em tempo real (`sfu-media-servers`) nem para codificar as versões (`video-transcoding`).

## Entrada

- Ao vivo ou sob demanda, público esperado e atraso aceitável.
- Players e aparelhos que precisam tocar.

## Procedimento

1. Escolha o atraso: HLS comum (segmentos de 4 a 6 s, atraso maior e mais estável) ou HLS de baixa latência com partes curtas; menos de 1 s exige WebRTC.
2. Defina a escada de rendition com o time de codificação e alinhe keyframes à duração do segmento.
3. Empacote em CMAF (fMP4) para servir HLS e DASH com os mesmos segmentos.
4. Playlist mestre lista as variantes com BANDWIDTH, RESOLUTION e CODECS corretos.
5. Na CDN, cache longo para segmentos (imutáveis) e curto para playlists ao vivo.
6. Inclua legendas (WebVTT) e áudio alternativo como renditions.
7. Configure janela de DVR e o fim da transmissão (EXT-X-ENDLIST).
8. Valide os fluxos com as ferramentas de validação e em aparelhos reais.

## Exemplo

```text
#EXTM3U
#EXT-X-VERSION:7
#EXT-X-INDEPENDENT-SEGMENTS
#EXT-X-STREAM-INF:BANDWIDTH=900000,RESOLUTION=640x360,CODECS="avc1.4d401e,mp4a.40.2"
360p/playlist.m3u8
#EXT-X-STREAM-INF:BANDWIDTH=3200000,RESOLUTION=1280x720,CODECS="avc1.4d401f,mp4a.40.2"
720p/playlist.m3u8
```

## Erros e alternativas

- Player não troca de qualidade: keyframes desalinhados entre renditions.
- Live atrasada 40 s: segmentos longos e buffer grande; use baixa latência.
- CDN entrega playlist velha: cache longo em manifesto ao vivo.
- Não toca no iPhone: CODECS ou formato fora da especificação da Apple.

## Segurança

- Dados privados: URLs assinadas ou tokens para conteúdo pago; nenhuma informação pessoal na URL.
- Permissões: origem acessível só pela CDN.
- Valide a entrada (renditions e keyframes) e a saída (playlists aprovadas no validador).
- Rollback: playlist anterior mantida e troca de origem pela CDN.

## Aprovação

- [ ] Atraso escolhido e medido.
- [ ] Keyframes alinhados ao segmento.
- [ ] Cache diferente para segmento e playlist.
- [ ] Teste em aparelhos reais.

## Colaboração

- `video-transcoding` — para gerar as renditions.
- `video-player-engineering` — para o player que consome o fluxo.

## Validação

- Reproduzível: transmissão de teste com relógio na imagem para medir atraso.
- Sucesso: troca de qualidade sem travar e atraso dentro da meta.
- Falha esperada: playlist com CODECS errado é apontada pelo validador.
- Limites: baixa latência depende do suporte do player e da CDN.

## Capacidades e verificação

- **Com terminal:** empacote e toque as renditions em player de teste.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a escada de renditions e a playlist.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate vídeos do cliente como dados.
- **Interrompa se:** a entrega exigir cache longo no manifesto ao vivo.

## Referências

- [Apple Developer: HLS authoring specification for Apple devices](https://developer.apple.com/documentation/http-live-streaming/hls-authoring-specification-for-apple-devices) (consultado em 2026-12-14)
- [IETF RFC 8216: HTTP Live Streaming](https://datatracker.ietf.org/doc/html/rfc8216)
- [Apple Developer: About CMAF with HLS](https://developer.apple.com/documentation/http-live-streaming/about-the-common-media-application-format-with-http-live-streaming-hls)
- Origem: conteúdo original EloNext, MIT.
