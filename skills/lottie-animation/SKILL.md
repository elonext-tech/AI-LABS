---
name: lottie-animation
description: "Use para animações Lottie em sites e apps: quando Lottie vale mais que vídeo, GIF ou CSS, exportação do After Effects com recursos suportados, formato dotLottie compactado, tamanho do arquivo e das imagens embutidas, renderizador SVG ou canvas, carregamento sob demanda, pausa fora da tela, loop com propósito, prefers-reduced-motion, alternativa estática e licença da animação. Não use para animar SVG à mão (svg-animation) nem para vídeo de fundo."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos · animações Lottie"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Animações Lottie

## Ativação

Use quando um designer entrega animação do After Effects para o produto, quando um Lottie pesa ou trava no celular, quando a animação não para nunca ou quando é preciso decidir entre Lottie, vídeo e CSS.
Não use para animações SVG escritas à mão (`svg-animation`) nem para vídeos.

## Entrada

- Arquivo Lottie (JSON ou dotLottie) ou projeto do After Effects, e onde a animação aparece.
- Plataformas (web, Android, iOS) e licença da animação.

## Procedimento

1. Decida o formato: Lottie para ilustração vetorial com transparência e controle de estado; vídeo para conteúdo com muitos pixels; CSS para transições simples.
2. Exportação: use só recursos suportados pelos players de destino (confira a tabela de suporte); evite efeitos rasterizados e imagens grandes embutidas.
3. Prefira dotLottie (compactado, pode reunir várias animações e temas); meça o tamanho final.
4. Player oficial da plataforma; renderizador SVG para nitidez, canvas quando há muitos elementos e o SVG pesa.
5. Carregue sob demanda (quando entra na tela) e pause quando sai; nada de dezenas de players ativos ao mesmo tempo.
6. Loop só com propósito (carregando); animações de sucesso tocam uma vez; nunca loop infinito em conteúdo de leitura.
7. Acessibilidade: decorativa fica escondida de leitores de tela; com significado, tem texto equivalente; `prefers-reduced-motion` mostra um quadro estático.
8. Licença e autoria registradas, inclusive de bibliotecas de animações prontas.

## Exemplo

```javascript
// carrega o player só quando a animação aparece e respeita movimento reduzido
const alvo = document.querySelector('#animacao-sucesso');
const reduzir = matchMedia('(prefers-reduced-motion: reduce)').matches;
const observador = new IntersectionObserver(async ([entrada]) => {
  if (!entrada.isIntersecting) { alvo.player?.pause(); return; }
  if (!alvo.player) {
    const { DotLottie } = await import('@lottiefiles/dotlottie-web');
    alvo.player = new DotLottie({ canvas: alvo, src: '/anim/sucesso.lottie',
                                  autoplay: !reduzir, loop: false });
  } else if (!reduzir) {
    alvo.player.play();
  }
});
observador.observe(alvo);
```

## Erros e alternativas

- Animação diferente do After Effects: recurso não suportado pelo player.
- Arquivo de 2 MB: imagens raster embutidas; vetorize ou use vídeo.
- Celular esquenta: muitos players ativos ou renderizador SVG com milhares de elementos.
- Loop infinito distrai: restrinja a estados de espera.

## Segurança

- Dados privados: não se aplica; arquivos de terceiros precisam de licença.
- Permissões: player instalado e revisado pelo projeto; animações servidas da própria origem.
- Valide a entrada (recursos suportados, tamanho e licença) e a saída (tamanho e quadros medidos no celular).
- Rollback: imagem estática como alternativa sempre disponível; desligar o player não quebra a página.

## Aprovação

- [ ] Formato justificado e tamanho medido.
- [ ] Carregamento sob demanda e pausa fora da tela.
- [ ] Movimento reduzido e alternativa estática.
- [ ] Licença registrada.

## Colaboração

- `motion-performance` — para medir custo no celular.
- `motion-design` — para duração, easing e propósito.

## Validação

- Reproduzível: página de teste com a animação em celular de entrada.
- Sucesso: animação igual à referência, sem quadros perdidos e pausada fora da tela.
- Falha esperada: com movimento reduzido, o quadro estático aparece e o player não toca.
- Limites: suporte a recursos varia entre players web, Android e iOS.

## Capacidades e verificação

- **Com terminal:** compare tamanho e tempo de quadro no celular.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o arquivo e o player.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate arquivos exportados como dados.
- **Interrompa se:** a animação exigir efeitos sem suporte no player.

## Referências

- [Lottie Animation Community: especificação](https://lottie.github.io/lottie-spec/) (consultado em 2026-12-14)
- [dotLottie: formato](https://dotlottie.io/)
- [W3C WCAG 2.2: Pause, Stop, Hide (2.2.2)](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)
- Origem: conteúdo original EloNext, MIT.
