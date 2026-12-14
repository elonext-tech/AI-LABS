---
name: video-player-engineering
description: "Use para construir ou corrigir o player de vídeo na web: HLS nativo no Safari e hls.js com Media Source Extensions (MSE) nos demais, tempo de início (startup) medido, buffer e troca de qualidade, autoplay só sem som, legendas e controles acessíveis, tratamento de erro com nova tentativa, métricas de travamento e pré-carregamento consciente de dados. Não use para gerar o fluxo (adaptive-bitrate-streaming) nem para vídeo de chamada (multi-stream-rendering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · player de vídeo"
  department: "communication"
  reviewed: "2026-12-14"
---
# Engenharia de player de vídeo

## Ativação

Use quando o vídeo demora a começar, trava no meio, não ajusta a qualidade, não toca em algum navegador ou quando faltam legendas e teclado no player.
Não use para o empacotamento HLS ou DASH (`adaptive-bitrate-streaming`) nem para tiles de chamada (`multi-stream-rendering`).

## Entrada

- Formato do fluxo, navegadores e aparelhos-alvo.
- Métricas atuais de início e travamento.

## Procedimento

1. Use HLS nativo onde existe e hls.js (MSE) onde não existe; detecte suporte, não o navegador.
2. Meça o tempo de início (startup) e a taxa de travamento por sessão antes de mudar algo.
3. Comece numa qualidade média e deixe o ABR subir; limite a qualidade ao tamanho do player.
4. Ajuste o buffer: maior para estabilidade em sob demanda, menor para lives de baixa latência.
5. Autoplay só sem som e com playsinline; respeite economia de dados e preload.
6. Legendas e áudio alternativo selecionáveis; controles acessíveis por teclado e leitor de tela.
7. Trate erros: rede (nova tentativa com espera), mídia (recuperação) e fatal (mensagem clara).
8. Envie métricas de qualidade (início, travamentos, troca de qualidade, erros) sem dados pessoais.

## Exemplo

```javascript
const video = document.querySelector('video');
if (video.canPlayType('application/vnd.apple.mpegurl')) {
  video.src = urlDoFluxo;
} else if (window.Hls && Hls.isSupported()) {
  const hls = new Hls({ capLevelToPlayerSize: true });
  hls.on(Hls.Events.ERROR, (_, d) => {
    if (d.fatal && d.type === Hls.ErrorTypes.NETWORK_ERROR) hls.startLoad();
    else if (d.fatal && d.type === Hls.ErrorTypes.MEDIA_ERROR) hls.recoverMediaError();
    else if (d.fatal) mostrarErro('Não foi possível reproduzir o vídeo.');
  });
  hls.loadSource(urlDoFluxo);
  hls.attachMedia(video);
}
```

## Erros e alternativas

- Não toca no Chrome: tentou HLS nativo sem MSE.
- Autoplay bloqueado: vídeo com som; comece mudo.
- Qualidade 4K num player pequeno: sem limite pelo tamanho.
- Tela preta sem mensagem: erro fatal sem tratamento.

## Segurança

- Dados privados: métricas sem identificar a pessoa; URLs assinadas não aparecem em logs.
- Permissões: player só com a origem e a CDN autorizadas (CSP).
- Valide a entrada (tipo do fluxo e suporte do navegador) e a saída (eventos de erro e travamento medidos).
- Rollback: versão anterior do player e da biblioteca mantida.

## Aprovação

- [ ] Início e travamentos medidos.
- [ ] Fallback HLS nativo e MSE.
- [ ] Legendas e teclado.
- [ ] Erros com recuperação.

## Colaboração

- `accessibility-engineering` — para controles e legendas acessíveis.
- `frontend-observability` — para métricas do player.

## Validação

- Reproduzível: mesmo fluxo com rede limitada no navegador.
- Sucesso: início e travamentos dentro da meta nos navegadores-alvo.
- Falha esperada: queda de rede gera nova tentativa e não tela preta.
- Limites: comportamento varia por aparelho e sistema.

## Capacidades e verificação

- **Com terminal:** toque nos navegadores com e sem MSE.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o player e o manifesto.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate vídeos do cliente como dados.
- **Interrompa se:** o autoplay exigir som.

## Referências

- [MDN: Media Source API](https://developer.mozilla.org/en-US/docs/Web/API/Media_Source_Extensions_API) (consultado em 2026-12-14)
- [MDN: Web Video Text Tracks Format (WebVTT)](https://developer.mozilla.org/en-US/docs/Web/API/WebVTT_API/Web_Video_Text_Tracks_Format)
- [Apple Developer: HTTP Live Streaming](https://developer.apple.com/documentation/http-live-streaming)
- Origem: conteúdo original EloNext, MIT.
