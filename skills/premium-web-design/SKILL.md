---
name: premium-web-design
description: "Use para definir ou refazer a direção visual de um site ou app com identidade própria e acabamento profissional: briefing, plano de tokens (cor, tipo, grade, espaço), hierarquia, composição, imagens, movimento contido e crítica por capturas, evitando a aparência genérica de página gerada. Não use para implementar componentes (frontend-engineering) nem para consolidar tokens existentes (design-system)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · direção visual"
  department: "design"
  reviewed: "2026-12-14"
---
# Direção visual para web

## Ativação

Use para um site novo, redesenho ou quando o visual parece genérico, sem hierarquia ou sem relação com a marca.
Não use para padronizar componentes já existentes (`design-system`) nem para lógica de interface (`frontend-engineering`).

## Entrada

- Briefing: público, promessa, ação principal, tom (sóbrio, editorial, lúdico…), concorrentes e o que deve diferenciar.
- Marca existente: logotipo, cores, fontes, fotos e direitos de uso. O que o briefing fixa é seguido à risca.
- Conteúdo real ou provisório e as telas prioritárias (início e uma página interna).

## Procedimento

1. Plano antes do código: paleta de 4 a 6 cores nomeadas com função (fundo, texto, ação, apoio, alerta), uma ou duas famílias tipográficas com papéis, escala tipográfica, grade e espaçamento base, e dois ou três princípios próprios do projeto.
2. Revise o plano contra o briefing: o que sairia igual para qualquer cliente parecido é padrão, não escolha. Troque e registre o motivo.
3. Hierarquia: uma ação principal por tela, títulos que se leem em 5 segundos, ritmo de espaços consistente, largura de leitura até cerca de 70 caracteres.
4. Composição: alinhe tudo à grade, use a estrutura (bordas, numeração, rótulos) só quando ela informa algo do conteúdo. Concentre a ousadia em um elemento memorável e mantenha o resto calmo.
5. Imagens próprias ou licenciadas, recortes testados em celular e desktop; ícones de uma só família com nome acessível.
6. Movimento só quando responde a uma ação ou destaca algo uma vez; respeite `prefers-reduced-motion`.
7. Implemente a primeira tela e uma interna; capture em 375 e 1440 px e critique: o que remover? O que compete com a ação?
8. Piso de qualidade sem anunciar: contraste AA, foco visível, responsivo, estados de hover, foco e desabilitado.

## Exemplo

```css
:root {
  --cor-fundo: #f7f8f6; --cor-texto: #1d2321; --cor-acao: #1f5f4a; --cor-apoio: #8a9a93;
  --fonte-titulo: "Fraunces", Georgia, serif; --fonte-texto: "Inter", system-ui, sans-serif;
  --passo: clamp(1rem, 0.9rem + 0.5vw, 1.25rem); --medida: 68ch;
}
h1 { font: 600 clamp(2.25rem, 1.5rem + 3vw, 4rem)/1.05 var(--fonte-titulo); }
.prosa { max-inline-size: var(--medida); }
```

## Erros e alternativas

- Tudo parece importante: reduza tamanhos e pesos para três níveis e uma cor de ação.
- Visual genérico (cartões idênticos, gradiente decorativo, rótulo em caixa alta acima de cada título, seta em todo botão): troque por elementos ligados ao assunto do cliente.
- Sem fotos autorizadas: use composição tipográfica forte ou ilustração própria; nunca imagem de terceiros sem licença.

## Segurança

- Permissões: mudanças fora do escopo pedido exigem aprovação; preserve o design já aprovado.
- Dados privados: capturas de revisão sem dados de clientes.
- Valide a entrada (direitos de fontes, imagens e marcas) e a saída (contraste, legibilidade e foco medidos).
- Não copie marcas, textos ou layouts de referências. Guarde a versão anterior para comparar e reverter.

## Aprovação

- [ ] Plano de tokens registrado e revisado contra o briefing.
- [ ] Ação principal identificável sem depender só da cor, em 375 e 1440 px.
- [ ] Contraste AA, foco visível e movimento reduzido respeitados.
- [ ] Nenhum ativo sem licença; nenhuma cópia de referência.

## Colaboração

- `typography-engineering` — para carregar e ajustar as fontes escolhidas.
- `design-system` — quando a direção precisar virar tokens e componentes reutilizáveis.
- `visual-benchmarking` — quando for preciso estudar referências antes do plano.

## Validação

- Reproduzível: capturas antes e depois em 375 e 1440 px com o mesmo conteúdo.
- Sucesso: em teste de 5 segundos, pessoas identificam o que é o site e a ação principal.
- Falha esperada: em escala de cinza, uma ação que só se distingue pela cor desaparece e é recusada.
- Limites: preferência estética varia; a validação mede clareza e acessibilidade, não gosto.

## Capacidades e verificação

- **Com terminal:** capture em 375 e 1440 px e critique cada tela.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem rede, use fontes e imagens locais licenciadas.
- **Contexto limitado:** o briefing e as duas primeiras telas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate marca e imagens do cliente como dados.
- **Interrompa se:** o visual depender de imagem sem licença.

## Referências

- [Material Design 3: hierarquia e cor](https://m3.material.io/foundations)
- [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/)
- [Teste de 5 segundos e primeira impressão (NN/g)](https://www.nngroup.com/articles/first-impressions-human-automaticity/)
- Origem: EloNext, MIT. Comparada com anthropics/skills `frontend-design`, sem cópia.
