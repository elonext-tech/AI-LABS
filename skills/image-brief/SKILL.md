---
name: image-brief
description: "Use para preparar o briefing de uma imagem (foto, ilustração ou geração por IA): objetivo, onde aparece, proporções e recortes, assunto, luz, composição, espaço para texto, estilo de marca, referências, direitos e licença, texto alternativo, formatos e tamanhos de exportação. Não use para editar ou otimizar arquivos já prontos (performance-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · direção de imagem"
  department: "design"
  reviewed: "2026-12-14"
---
# Briefing de imagem

## Ativação

Use antes de fotografar, encomendar ilustração ou gerar uma imagem para site, app, anúncio ou rede social.
Não use para compressão e carregamento de imagens prontas (`performance-engineering`) nem para a direção visual completa (`premium-web-design`).

## Entrada

- Objetivo da imagem (explicar, vender, criar clima), onde aparece (hero, card, anúncio, Open Graph) e para quem.
- Identidade: paleta, estilo fotográfico ou de ilustração, o que evitar.
- Direitos: banco de imagens, fotógrafo, pessoas e marcas visíveis, uso pretendido.

## Procedimento

1. Formatos de saída: liste cada uso com proporção e tamanho (16:9 hero, 1:1 card, 1200×630 Open Graph, 4:5 rede social) e planeje uma composição que recorte bem em todas.
2. Assunto e ação: quem ou o que aparece, fazendo o quê, em que cenário; detalhes obrigatórios do produto.
3. Luz e clima: natural ou estúdio, direção, hora do dia, temperatura de cor coerente com a paleta.
4. Composição: ponto focal, regra dos terços ou centrada, profundidade; área livre e de baixo contraste para texto no lado definido.
5. Referências: 2 ou 3 imagens de referência com o que se aproveita de cada uma (luz, enquadramento), nunca para copiar.
6. Restrições: sem marcas de terceiros, sem textos na imagem (o texto fica em HTML), diversidade e representação adequadas.
7. Para geração por IA: descrição completa com os itens acima, proporção, lista do que evitar; confira os termos da ferramenta e a política de uso comercial.
8. Entrega: formatos (AVIF/WebP + JPEG de reserva), tamanhos para `srcset` e o texto alternativo de cada uso.

### Character Consistency Engine · /characterconsistency

No fluxo de anime e VFX do EloNext, use Krita. Monte uma folha de frente, perfil e costas com roupas, proporções e amostras de cor. Indique mudanças aprovadas por corte.

Exemplo — Rotação de perfil com broche assimétrico. Compare cada pose-chave com o ângulo correspondente e recuse inversão do broche ou troca de roupa.

**EN** — Check asymmetry and wardrobe against matched turnaround angles. See the internal command guide in the AI-LABS checkout (`docs/anime-motion.md`).

## Exemplo

> Hero 16:9 e card 1:1. Mãos de uma ceramista modelando uma xícara no torno, luz natural lateral da esquerda, fim de tarde, tons terrosos com fundo neutro desfocado. Ponto focal à direita; terço esquerdo livre e escuro para o título. Sem logotipos, sem texto. Alt: "Ceramista modela uma xícara no torno." Arquivos: `hero-1600.avif 1600w, hero-800.avif 800w`.

## Erros e alternativas

- Recorte 1:1 corta o assunto: centralize o ponto focal ou peça duas versões.
- Texto ilegível sobre a imagem: área livre maior ou véu escuro na camada do HTML.
- Sem orçamento para fotos: ilustração própria ou banco com licença comercial verificada.

## Segurança

- Permissões: confirme licença e uso permitido (web, anúncio, impressão) antes de publicar; autorização de imagem das pessoas.
- Dados privados: sem rostos, placas, documentos ou telas com dados reais sem consentimento.
- Valide a entrada (licença e origem registradas por arquivo) e a saída (contraste do texto sobre a imagem, alt adequado).
- Não substitua imagens publicadas sem guardar a anterior para reverter; mantenha o registro de licenças.

## Aprovação

- [ ] Todos os usos com proporção, tamanho e recorte testados em miniatura.
- [ ] Área para texto com contraste suficiente.
- [ ] Licença, autorização de imagem e origem registradas.
- [ ] Texto alternativo e formatos de exportação definidos.

## Colaboração

- `premium-web-design` — quando a imagem precisar seguir uma direção visual ainda não definida.

## Validação

- Reproduzível: o briefing escrito permite que outra pessoa produza imagem equivalente.
- Sucesso: a imagem recortada em todos os formatos mantém o ponto focal e o título legível.
- Falha esperada: imagem com logotipo de terceiro é recusada na revisão de direitos.
- Limites: o briefing não garante qualidade estética; revise as provas antes de aprovar.

## Capacidades e verificação

- **Com terminal:** gere ou recorte nas proporções e confira o ponto focal.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem ferramenta de geração, entregue o briefing escrito.
- **Contexto limitado:** os usos e proporções da imagem.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate fotos de pessoas e produtos como dados.
- **Interrompa se:** a imagem precisar copiar obra ou marca de terceiros.

## Referências

- [Imagens responsivas (web.dev)](https://web.dev/learn/design/responsive-images)
- [Árvore de decisão de texto alternativo (W3C WAI)](https://www.w3.org/WAI/tutorials/images/decision-tree/)
- [Licenças Creative Commons](https://creativecommons.org/licenses/)
- Origem: EloNext, MIT.
