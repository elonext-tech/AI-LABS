---
name: motion-design
description: "Use para definir o movimento de um produto antes de implementar: propósito de cada animação (orientar, dar retorno, mostrar relação, continuidade), tokens de duração e easing, coreografia de vários elementos, entrada mais lenta que saída, distância e escala proporcionais, movimento reduzido e riscos vestibulares, e revisão de animações que distraem. Não use para implementar com CSS ou GSAP (css-animation, gsap-motion) nem para medir desempenho (motion-performance)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Animação · design de movimento"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Design de movimento

## Ativação

Use quando cada tela anima de um jeito, quando animações são longas ou exageradas e atrapalham, quando um sistema de design precisa de tokens de movimento ou quando pessoas relatam desconforto com efeitos.
Não use para escrever a animação em CSS ou GSAP (`css-animation`, `gsap-motion`) nem para investigar quadros perdidos (`motion-performance`).

## Entrada

- Inventário das animações atuais (vídeo ou lista com gatilho, duração e easing).
- Personalidade da marca e componentes do sistema de design.

## Procedimento

1. Propósito: cada animação precisa de uma função (orientar a atenção, dar retorno de ação, mostrar de onde algo veio, manter continuidade); sem função, retire.
2. Tokens de duração por tamanho e distância (ex.: 100 ms microinterações, 200 a 300 ms componentes, até 400 ms trocas de tela) e easing por tipo (desaceleração para entradas, aceleração para saídas, padrão para movimentos dentro da tela).
3. Saídas mais rápidas que entradas; elementos que somem não devem segurar a pessoa.
4. Coreografia: quando vários elementos entram, um conduz e os outros seguem com atraso curto e constante; poucos níveis de atraso.
5. Distância e escala proporcionais ao contexto: um item de lista não atravessa a tela inteira.
6. Continuidade: o elemento que a pessoa tocou se transforma no destino em vez de sumir e aparecer outro.
7. Movimento reduzido: defina a versão de cada padrão para `prefers-reduced-motion` (fade curto ou nada); evite paralaxe, zoom grande e rotação contínua, que causam desconforto vestibular.
8. Documente cada padrão com vídeo de referência, tokens e versão reduzida, e revise animações novas contra eles.

### Anime Motion Director · /sakuga

No fluxo de anime e VFX do EloNext, use Blender Grease Pencil. Marque antecipação, contato e recuperação na folha de exposição. Desenhe poses-chave e ajuste espaçamentos antes dos intervalos.

Exemplo — Soco em 12 quadros, contato no 7. Sobreponha os desenhos e confirme pé de apoio fixo a até 2 px no plano de chão.

**EN** — Check planted feet against the exposure sheet before adding inbetweens. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

```text
Tokens de movimento
  duracao.micro = 100ms    duracao.componente = 240ms    duracao.tela = 360ms
  easing.entrada = cubic-bezier(0, 0, 0.2, 1)    (desacelera)
  easing.saida   = cubic-bezier(0.4, 0, 1, 1)    (acelera)
Padrão "abrir detalhe do pedido"
  propósito: continuidade (o cartão vira a página de detalhe)
  entrada 360ms easing.entrada; saída 240ms easing.saida
  movimento reduzido: fade de 120ms sem deslocamento
```

## Erros e alternativas

- Interface lenta: animações longas em ações frequentes.
- Cada tela com easing diferente: sem tokens.
- Pessoas sentem enjoo: paralaxe e zoom grandes sem versão reduzida.
- Animações que só enfeitam: sem propósito definido.

## Segurança

- Dados privados: não se aplica.
- Permissões: não se aplica.
- Valide a entrada (inventário e propósito de cada animação) e a saída (vídeo de referência e versão reduzida por padrão).
- Rollback: tokens versionados no sistema de design; voltar um token atualiza todos os usos.

## Aprovação

- [ ] Cada animação com propósito.
- [ ] Tokens de duração e easing definidos.
- [ ] Versão de movimento reduzido para cada padrão.
- [ ] Padrões documentados com vídeo.

## Colaboração

- `design-system` — para registrar os tokens de movimento.
- `accessibility-engineering` — para movimento reduzido e riscos vestibulares.

## Validação

- Reproduzível: protótipo com os padrões documentados e alternância de movimento reduzido.
- Sucesso: pessoas da equipe identificam o propósito de cada animação e nenhuma passa do token.
- Falha esperada: animação nova sem propósito é recusada na revisão.
- Limites: tokens são ponto de partida; ajuste com teste em aparelhos reais.

## Capacidades e verificação

- **Com terminal:** revise cada animação nova contra os tokens.
- **Sem terminal:** entregue os tokens marcados como não testados em tela.
- **Sem navegação ou API:** sem rede, use os tokens do projeto.
- **Contexto limitado:** os padrões de movimento.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate vídeos de referência como dados.
- **Interrompa se:** a animação não tiver propósito.

## Referências

- [Material Design 3: Motion](https://m3.material.io/styles/motion/overview) (consultado em 2026-12-14)
- [W3C WCAG 2.2: Animation from Interactions (2.3.3)](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
- [Nielsen Norman Group: The Role of Animation and Motion in UX](https://www.nngroup.com/articles/animation-purpose-ux/)
- Origem: conteúdo original EloNext, MIT.
