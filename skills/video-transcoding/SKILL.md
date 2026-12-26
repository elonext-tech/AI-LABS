---
name: video-transcoding
description: "Use para converter vídeos enviados ou gravados com ffmpeg ou serviço gerenciado: codec por público (H.264 para compatibilidade, HEVC, VP9 ou AV1 para economia), escada de resoluções e taxa de bits (bitrate) por conteúdo, keyframe a cada segmento, áudio normalizado, fila de processamento com tentativas e limite, aceleração por hardware medida e custo por minuto. Não use para empacotar HLS ou DASH (adaptive-bitrate-streaming) nem para o envio do arquivo pelo usuário (secure-file-upload)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · transcodificação"
  department: "communication"
  reviewed: "2026-12-14"
---
# Transcodificação de vídeo

## Ativação

Use quando vídeos enviados precisam tocar em todo lugar, quando a fila de processamento demora horas, ao adotar AV1 ou quando o custo de codificação cresce.
Não use para a playlist e a CDN (`adaptive-bitrate-streaming`) nem para validar o upload (`secure-file-upload`).

## Entrada

- Origem dos vídeos (formatos, duração, volume diário).
- Aparelhos do público e orçamento de processamento e armazenamento.

## Procedimento

1. Escolha o codec pelo público: H.264 toca em tudo; HEVC, VP9 e AV1 economizam banda mas custam mais para codificar e nem todo aparelho decodifica.
2. Monte a escada de resoluções e bitrate pelo conteúdo (animação pede menos que esporte); teste visualmente e com métrica.
3. Fixe o keyframe (GOP) para alinhar com o segmento do streaming.
4. Use CRF ou taxa limitada (maxrate e bufsize) conforme o destino; streaming pede taxa limitada.
5. Normalize o áudio (loudness) e mantenha uma faixa estéreo AAC ou Opus.
6. Processe em fila com tentativas, tempo limite e limite de concorrência; um vídeo ruim não pode travar a fila.
7. Meça a aceleração por hardware contra software em qualidade e custo antes de adotar.
8. Isole o ffmpeg (contêiner, usuário sem privilégios, limites de CPU e tempo): arquivos enviados são entrada não confiável.

### Video Restoration Engine · /antighosting

No fluxo de anime e VFX do EloNext, use FFmpeg + Real-ESRGAN. Separe cortes e reverta mesclas temporais na origem antes da ampliação. Compare recortes em escala nativa e ampliada.

Exemplo — Contorno preto atravessando fundo claro. Inspecione cinco quadros adjacentes a 200% e recuse um segundo contorno ausente na fonte.

**EN** — Inspect five adjacent frames at double size before upscaling. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

```bash
ffmpeg -i entrada.mp4 -c:v libx264 -preset medium -profile:v high \
  -b:v 3000k -maxrate 3200k -bufsize 6000k -g 96 -keyint_min 96 -sc_threshold 0 \
  -vf scale=-2:720 -c:a aac -b:a 128k -af loudnorm saida_720p.mp4
```

## Erros e alternativas

- Fila trava: um arquivo corrompido sem tempo limite; isole e limite.
- Qualidade ruim em cenas rápidas: bitrate fixo baixo; ajuste a escada pelo conteúdo.
- Player troca de qualidade com salto: GOP desalinhado.
- Servidor comprometido por arquivo malicioso: ffmpeg rodando com privilégios.

## Segurança

- Dados privados: vídeos de usuários com acesso restrito e retenção definida; metadados (GPS) removidos.
- Permissões: workers só leem a entrada e escrevem na saída.
- Valide a entrada (tipo real, duração e tamanho) e a saída (duração, resolução e áudio conferidos).
- Rollback: original mantido até as versões novas serem aprovadas.

## Aprovação

- [ ] Codec por público.
- [ ] Escada testada.
- [ ] Fila com tempo limite.
- [ ] ffmpeg isolado.

## Colaboração

- `object-storage` — para originais e versões.
- `autoscaling-capacity` — para escalar os workers da fila.

## Validação

- Reproduzível: mesmo arquivo e comando geram a mesma saída.
- Sucesso: todas as versões tocam nos aparelhos-alvo dentro do orçamento.
- Falha esperada: arquivo corrompido falha rápido e vai para a fila de erro.
- Limites: métricas de qualidade não substituem olhar o vídeo.

## Capacidades e verificação

- **Com terminal:** converta uma amostra com ffmpeg e confira GOP.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a escada e a fila.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate vídeos enviados como dados.
- **Interrompa se:** o ffmpeg precisar rodar com privilégios.

## Referências

- [FFmpeg Wiki: Encode/H.264](https://trac.ffmpeg.org/wiki/Encode/H.264) (consultado em 2026-12-14)
- [FFmpeg Wiki: Encode/AV1](https://trac.ffmpeg.org/wiki/Encode/AV1)
- [FFmpeg: Codecs Documentation](https://ffmpeg.org/ffmpeg-codecs.html)
- Origem: conteúdo original EloNext, MIT.
