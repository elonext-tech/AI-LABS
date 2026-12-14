---
name: svg-animation
description: "Use para animar SVG na interface: escolher entre CSS, Web Animations API, SMIL ou biblioteca, desenho de traço com stroke-dasharray e stroke-dashoffset, morph de path com pontos compatíveis, transform-origin e transform-box, viewBox responsivo, SVG inline otimizado, papel e nome acessível, prefers-reduced-motion e custo de repintura. Não use para ícones estáticos (iconography) nem para animações com timelines GSAP (gsap-motion)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gráficos · animação de SVG"
  department: "graphics"
  reviewed: "2026-12-14"
---
# Animação de SVG

## Ativação

Use quando um traço precisa se desenhar na tela, quando um ícone ou ilustração deve mudar de forma, quando um SVG animado gira em torno do ponto errado ou quando uma ilustração animada pesa ou é ignorada por leitores de tela.
Não use para desenhar ícones estáticos (`iconography`) nem para sequências complexas com GSAP (`gsap-motion`).

## Entrada

- SVG de origem (exportado de editor) e a animação desejada com duração.
- Onde aparece, se é decorativa ou informa algo e navegadores-alvo.

## Procedimento

1. Otimize o SVG: remova metadados do editor, agrupe o que anima junto, dê ids estáveis, mantenha `viewBox` e retire `width` e `height` fixos para escalar.
2. Escolha a técnica: CSS para estados simples (hover, entrada); Web Animations API quando o código controla início, pausa e fim; SMIL só quando o SVG precisa animar sozinho como imagem; biblioteca para morph complexo.
3. Desenho de traço: `stroke-dasharray` e `stroke-dashoffset` iguais ao comprimento do path (`getTotalLength()`), animando o offset até 0.
4. Rotação e escala: `transform-box: fill-box` e `transform-origin: center` para girar em torno do próprio elemento.
5. Morph: paths com o mesmo número e tipo de comandos; quando não for possível, use biblioteca que interpola pontos ou troque por transição de opacidade.
6. Prefira animar `transform` e `opacity`; animar filtros, máscaras e paths grandes força repintura.
7. Acessibilidade: SVG decorativo com `aria-hidden="true"`; SVG que informa tem `role="img"` e `<title>`; respeite `prefers-reduced-motion` mostrando o estado final.
8. Teste em navegadores-alvo e em tela pequena.

## Exemplo

```html
<svg viewBox="0 0 120 120" role="img" aria-labelledby="ok-titulo" class="confirmacao">
  <title id="ok-titulo">Pagamento confirmado</title>
  <circle cx="60" cy="60" r="54" fill="none" stroke="currentColor" stroke-width="6"/>
  <path class="traco" d="M34 62 L52 80 L88 42" fill="none" stroke="currentColor"
        stroke-width="8" stroke-linecap="round"/>
</svg>
<style>
  .traco { stroke-dasharray: 80; stroke-dashoffset: 80; animation: desenhar 600ms ease-out forwards; }
  @keyframes desenhar { to { stroke-dashoffset: 0; } }
  @media (prefers-reduced-motion: reduce) { .traco { animation: none; stroke-dashoffset: 0; } }
</style>
```

## Erros e alternativas

- Elemento gira em torno do canto: falta `transform-box: fill-box`.
- Morph com formas quebradas: paths com comandos diferentes.
- Traço não aparece por completo: dasharray menor que o comprimento real.
- Animação trava em celular: filtro ou máscara animados.

## Segurança

- Dados privados: não se aplica; SVG de terceiros precisa de licença.
- Permissões: SVG enviado por usuários pode conter script; nunca insira inline sem sanitizar.
- Valide a entrada (SVG sem `script`, eventos ou referências externas) e a saída (nome acessível ou `aria-hidden`).
- Rollback: SVG e estilos versionados; a versão estática anterior volta sem mudar a página.

## Aprovação

- [ ] SVG otimizado com `viewBox`.
- [ ] Técnica adequada e propriedades baratas animadas.
- [ ] Acessibilidade e movimento reduzido tratados.

## Colaboração

- `motion-performance` — para medir quadros e repintura.
- `accessibility-engineering` — para revisão com leitor de tela.

## Validação

- Reproduzível: página de teste com o SVG em 360 px e 1440 px.
- Sucesso: animação completa, sem quadros perdidos e com nome acessível anunciado.
- Falha esperada: com movimento reduzido ativo, só o estado final aparece.
- Limites: suporte a SMIL e a algumas propriedades CSS em SVG varia entre navegadores.

## Capacidades e verificação

- **Com terminal:** confira em navegadores e com movimento reduzido.
- **Sem terminal:** entregue o código marcado como não executado em GPU real.
- **Sem navegação ou API:** sem rede, use as bibliotecas e modelos locais.
- **Contexto limitado:** o SVG e a animação.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a animação esconder informação essencial.

## Referências

- [W3C: SVG 2](https://www.w3.org/TR/SVG2/) (consultado em 2026-12-14)
- [MDN: stroke-dashoffset](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/stroke-dashoffset)
- [MDN: Web Animations API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API)
- Origem: conteúdo original EloNext, MIT.
