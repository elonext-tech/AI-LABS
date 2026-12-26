---
name: game-audio-design
description: "Use para o áudio de jogos: mixagem por barramento (música, efeitos, voz, interface) com volume separado, música adaptativa que muda com o estado do jogo, variação de efeitos repetidos (tom e amostras), áudio espacial e atenuação por distância, compressão e limite contra estouro, Web Audio no navegador, formatos e memória por plataforma. Não use para áudio de chamadas (voice-audio-processing) nem para legendas e acessibilidade em geral (game-accessibility)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Jogos · áudio de jogos"
  department: "games"
  reviewed: "2026-12-14"
---
# Áudio de jogos

## Ativação

Use quando o som do jogo estoura ou fica repetitivo, ao criar música que muda com a ação, ao posicionar sons em 3D ou ao dar volumes separados ao jogador.
Não use para eco e ruído de chamada (`voice-audio-processing`) nem para o conjunto de opções acessíveis (`game-accessibility`).

## Entrada

- Motor ou API de áudio, plataformas e quantidade de sons.
- Problemas atuais (estouro, repetição, memória).

## Procedimento

1. Organize a mixagem em barramento (música, efeitos, voz, interface) e dê volume separado para cada um nas opções.
2. Coloque compressão e limitador no barramento principal para evitar estouro quando muitos sons tocam juntos.
3. Limite vozes simultâneas por tipo de som e priorize os importantes.
4. Varie sons repetidos (passos, tiros) com várias amostras e pequena variação de tom e volume.
5. Faça música adaptativa: camadas ou trechos que entram e saem conforme o estado (exploração, combate, perigo).
6. Use áudio espacial com atenuação por distância para sons do mundo; interface fica sem espacialização.
7. No navegador, use Web Audio, crie o contexto após interação e pré-decodifique sons curtos.
8. Escolha formato e qualidade por plataforma e meça a memória de áudio.

### Professional Sound Designer · /sounddesign

No fluxo de anime e VFX do EloNext, use Audacity + FFmpeg. Monte pistas de ambiente, ataque e cauda em 48 kHz. Alinhe transientes ao contato e escute em mono.

Exemplo — Golpe no quadro 12 a 24 fps, amostra 24000. Confira atraso de até um quadro e pico verdadeiro até −1 dBTP na entrega web proposta.

**EN** — Align impacts by sample and check true peak after encoding. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

```javascript
const ctx = new AudioContext();
const barramentos = { musica: ctx.createGain(), efeitos: ctx.createGain() };
const compressor = ctx.createDynamicsCompressor();
Object.values(barramentos).forEach(b => b.connect(compressor));
compressor.connect(ctx.destination);

function tocarEfeito(buffers) {
  const fonte = ctx.createBufferSource();
  fonte.buffer = buffers[Math.floor(Math.random() * buffers.length)];   // variação
  fonte.playbackRate.value = 0.95 + Math.random() * 0.1;
  fonte.connect(barramentos.efeitos);
  fonte.start();
}
```

## Erros e alternativas

- Som estourando em lutas: sem compressor e sem limite de vozes.
- Passos irritantes: uma amostra repetida.
- Música corta seco na troca: sem transição entre camadas.
- Sem som no navegador: contexto criado antes da interação.

## Segurança

- Dados privados: não se aplica.
- Permissões: áudio só após interação; nenhuma captura de microfone.
- Valide a entrada (formatos e volumes) e a saída (picos medidos sem estouro).
- Rollback: mixagem em dados versionados.

## Aprovação

- [ ] Barramentos com volume separado.
- [ ] Compressor e limite de vozes.
- [ ] Variação de efeitos.
- [ ] Música adaptativa testada.

## Colaboração

- `game-accessibility` — para legendas e indicação visual de sons.
- `game-performance-profiling` — para memória e CPU do áudio.

## Validação

- Reproduzível: cena de teste com muitos sons simultâneos.
- Sucesso: sem estouro e transições suaves.
- Falha esperada: acima do limite de vozes, sons de baixa prioridade são cortados.
- Limites: alto-falantes e fones mudam a percepção.

## Capacidades e verificação

- **Com terminal:** mixe numa cena de luta e confira picos.
- **Sem terminal:** entregue código e configuração marcados como não executados no motor.
- **Sem navegação ou API:** sem rede, use a documentação local do motor e marque a data.
- **Contexto limitado:** barramentos e eventos de som.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o áudio exigir tocar antes da interação no navegador.

## Referências

- [MDN: Web audio spatialization basics](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Web_audio_spatialization_basics) (consultado em 2026-12-14)
- [MDN: Basic concepts behind Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Basic_concepts_behind_Web_Audio_API)
- [Unity Manual: Audio](https://docs.unity3d.com/Manual/Audio.html)
- Origem: conteúdo original EloNext, MIT.
