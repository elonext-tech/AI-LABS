---
name: educational-video
description: "Use para produzir videoaula (video) que ensina e é assistida até o fim: objetivo único por vídeo, roteiro (script) curto, segmentos (segment) de poucos minutos, duração (length) limitada, sinalização (signaling) visual do que importa, narração com imagem em vez de texto lido, legenda (caption) e transcrição (transcript) revisadas, audiodescrição (audio description) quando a imagem carrega informação e pergunta de checagem ao final. Não use para tecnologia de streaming e players (video-player-engineering) nem para legendas ao vivo (live-captions-transcription)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Mídia educacional"
  department: "education"
  reviewed: "2026-12-14"
---
# Videoaulas

## Ativação

Use ao gravar videoaula curta que prenda a atenção, quando as videoaulas são longas e ninguém assiste até o fim ou ao preparar vídeo instrucional com legenda e transcrição.
Não use para players e streaming (`video-player-engineering`) nem para legendas ao vivo (`live-captions-transcription`).

## Entrada

- Objetivo da aula e público.
- Equipamento disponível.
- Plataforma onde o vídeo será publicado.

## Procedimento

1. Defina um objetivo por vídeo; divida conteúdos longos em segmentos (segment).
2. Escreva o roteiro (script) com abertura de 20 segundos dizendo o que o aluno vai conseguir fazer.
3. Mantenha a duração (length) curta, de 3 a 8 minutos por segmento.
4. Mostre imagem e fale sobre ela; não leia slides cheios de texto.
5. Use sinalização (signaling): destaque, seta ou zoom no que importa.
6. Gere legenda (caption) e transcrição (transcript) e revise nomes e termos técnicos.
7. Inclua audiodescrição (audio description) ou narração do que só aparece na imagem.
8. Termine com uma pergunta de checagem e confira as métricas de retenção da plataforma.

### Automated Video Editor · /speedramping

No fluxo de anime e VFX do EloNext, use FFmpeg. Monte lista de decisões com tempos de origem e destino. Recorte por plano, preserve a relação áudio e vídeo e revise a montagem antes de codificar.

Exemplo — Dois segundos de ação acelerados para um segundo. Conte quadros e compare o último transiente com a imagem, tolerância de um quadro.

**EN** — Map source to output times and check final sync within one frame. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

```markdown
Vídeo 2/5: calcular a média (5 min)
00:00 O que você vai conseguir fazer
00:20 Exemplo com 3 notas (zoom no cálculo)
02:30 Erro comum: esquecer de dividir
04:00 Pergunta: qual a média de 4, 6 e 8?
Legenda revisada: sim | Transcrição: sim | Descrição de imagens narrada: sim
```

## Erros e alternativas

- Vídeo de 40 minutos: divida em segmentos.
- Slide lido em voz alta: carga redundante; mostre imagem.
- Legenda automática sem revisão: termos errados; revise.
- Informação só na imagem: narre ou descreva.

## Segurança

- Dados privados: não mostre nomes, notas ou rostos de alunos sem autorização.
- Permissões: autorização de imagem para quem aparece; direitos de músicas e imagens confirmados.
- Valide a entrada (roteiro com objetivo) e a saída (legenda e transcrição revisadas).
- Rollback: substitua a versão publicada se houver erro de conteúdo e registre a correção.
- Revisão humana: uso de imagem de menores exige autorização dos responsáveis.

## Aprovação

- [ ] Um objetivo por vídeo.
- [ ] Segmentos curtos.
- [ ] Legenda e transcrição revisadas.
- [ ] Pergunta de checagem.

## Colaboração

- `universal-design-learning` — para formatos alternativos.
- `lesson-design` — para o lugar do vídeo na sequência.

## Validação

- Reproduzível: mesmo roteiro, mesma duração.
- Sucesso: retenção alta até o fim do segmento.
- Falha esperada: legenda não revisada é apontada.
- Limites: vídeo não substitui prática do aluno.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o roteiro e os segmentos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate imagens de alunos como dados.
- **Interrompa se:** o vídeo mostrar alunos sem autorização.

## Referências

- [W3C WAI: Making Audio and Video Media Accessible](https://www.w3.org/WAI/media/av/) (consultado em 2026-12-14)
- [W3C WAI: Captions/Subtitles](https://www.w3.org/WAI/media/av/captions/)
- [W3C WAI: Planning Audio and Video Media](https://www.w3.org/WAI/media/av/planning/)
- Origem: conteúdo original EloNext, MIT.
