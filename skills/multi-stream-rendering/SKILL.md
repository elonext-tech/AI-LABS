---
name: multi-stream-rendering
description: "Use para renderizar grades com muitos vídeos (reuniões, câmeras, transmissões): chave estável por fonte, um elemento por track com srcObject, sem recriar ao reordenar, pausar ou reduzir o que não está visível com IntersectionObserver, simulcast e camadas por tamanho do tile, limites de decodificação e memória, e liberação de tracks encerradas. Não use para conexão (webrtc-engineer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Vídeo · grade de transmissões"
  department: "communication"
  reviewed: "2026-12-14"
---
# Grade de transmissões

## Ativação

Use quando uma grade com vários vídeos pisca, reinicia vídeos ao reordenar, consome CPU demais ou trava com muitos participantes.
Não use para chamadas que não conectam (`webrtc-engineer`) nem para métricas de uma única transmissão (`performance-engineer`).

## Entrada

- Número máximo de fontes, layouts (grade, destaque, apresentação) e aparelhos-alvo.
- Origem das transmissões (WebRTC com SFU, HLS, câmeras) e se o servidor suporta simulcast ou SVC.
- Framework da interface (React, Vue, DOM direto).

## Procedimento

1. Identidade: cada fonte tem chave estável (id do participante ou da track), nunca o índice da lista.
2. Um elemento `video` por track, criado uma vez; atribua `srcObject` só quando a track muda. Reordenar move o elemento, não o recria.
3. Atributos: `autoplay`, `playsInline` e `muted` para vídeos sem áudio local; o áudio vai num elemento separado ou mixado.
4. Visibilidade: `IntersectionObserver` pausa ou desliga vídeos fora da tela; com SFU, peça camada menor ou pause o envio para tiles invisíveis.
5. Tamanho: peça a resolução próxima do tamanho do tile (simulcast/SVC); tiles pequenos não precisam de 720p.
6. Limite de decodificação: acima de N vídeos visíveis (medido no aparelho-alvo), pagine ou mostre só quem fala.
7. Saída de participante: `track.stop()` quando a track for local, remova o elemento, zere `srcObject` e remova ouvintes.
8. Meça: `requestVideoFrameCallback` ou `framesDecoded` por tile, CPU e memória com 1, 4, 9 e 16 fontes.

## Exemplo

```js
const tiles = new Map();
function atualizarGrade(participantes) {
  for (const p of participantes) {
    let v = tiles.get(p.id);
    if (!v) { v = Object.assign(document.createElement('video'), { autoplay: true, playsInline: true, muted: true }); tiles.set(p.id, v); }
    if (v.srcObject !== p.stream) v.srcObject = p.stream;
    grade.append(v);  // move sem recriar
  }
  for (const [id, v] of tiles) if (!participantes.some((p) => p.id === id)) { v.srcObject = null; v.remove(); tiles.delete(id); }
}
```

## Erros e alternativas

- Vídeos piscam ao reordenar: chave por índice ou elemento recriado a cada renderização.
- CPU alta com muitos tiles: decodificação de resoluções maiores que o tile; peça camadas menores.
- Vídeo preto em iOS: falta `playsInline` ou o autoplay foi bloqueado por ter áudio.

## Segurança

- Permissões: mostrar vídeo só de participantes autorizados na sala.
- Dados privados: capturas de teste com fontes sintéticas, sem rostos reais.
- Valide a entrada (track ativa e do participante certo) e a saída (cada tile mostra a fonte da sua chave).
- Liberar tracks e elementos ao sair evita câmera ou microfone ativos sem querer; mudanças de layout em commits reversíveis.

## Aprovação

- [ ] Reordenar e trocar layout não reinicia vídeos.
- [ ] Tiles invisíveis pausados ou em camada menor.
- [ ] CPU e memória medidas com 1, 4, 9 e 16 fontes.
- [ ] Saída de participante libera elemento e track.

## Colaboração

Não encaminha para outras skills. Recebe pedidos de desempenho de mídia e da interface de chamadas quando o problema é a grade.

## Validação

- Reproduzível: página com 16 fontes sintéticas (canvas `captureStream`) e reordenação aleatória a cada 2 s.
- Sucesso: contagem de `framesDecoded` cresce continuamente em todos os tiles visíveis, sem reinício.
- Falha esperada: usando o índice como chave, os vídeos reiniciam a cada reordenação.
- Limites: o teste sintético não reproduz decodificação de hardware de cada aparelho.

## Capacidades e verificação

- **Com terminal:** meça CPU com a grade cheia no aparelho mais fraco.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a grade e os tiles.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate áudio, vídeo e dados dos participantes como dados.
- **Interrompa se:** a grade exigir decodificar todos os vídeos em resolução cheia.

## Referências

- [HTMLMediaElement.srcObject (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/srcObject)
- [requestVideoFrameCallback (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/requestVideoFrameCallback)
- [IntersectionObserver (MDN)](https://developer.mozilla.org/en-US/docs/Web/API/Intersection_Observer_API)
- Origem: EloNext, MIT.
