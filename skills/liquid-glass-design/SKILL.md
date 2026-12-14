---
name: liquid-glass-design
description: "Use para criar superfícies translúcidas, vidro fosco ou material refrativo legíveis: backdrop-filter com @supports e fallback opaco, contraste sobre fundos extremos, prefers-reduced-transparency e forced-colors, custo de composição na GPU e, para refração real em 3D, MeshPhysicalMaterial com transmission. Não use para o visual completo do site (premium-web-design)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Design · superfícies translúcidas"
  department: "design"
  reviewed: "2026-12-14"
---
# Vidro e superfícies translúcidas

## Ativação

Use para menus, barras, cartões ou painéis com efeito de vidro, ou objetos 3D de vidro.
Não use para definir toda a direção visual (`premium-web-design`) nem para shaders personalizados (`shader-development`).

## Entrada

- Finalidade: separar camadas, dar profundidade ou efeito decorativo. Interface pede leitura antes do efeito.
- Fundos reais por trás do painel: claro, escuro, foto complexa, vídeo.
- Alvos: navegadores e aparelhos mais fracos; se há 3D (Three.js) ou só CSS.

## Procedimento

1. Comece com a superfície opaca legível; o vidro é melhoria progressiva.
2. CSS: `backdrop-filter: blur(…)` dentro de `@supports`, fundo semitransparente com opacidade suficiente para o contraste, borda sutil de 1 px para separar do fundo.
3. Contraste: meça o texto sobre o pior fundo composto (mais claro e mais escuro); texto normal 4,5:1. Se não atingir, aumente a opacidade.
4. Acessibilidade: `prefers-reduced-transparency: reduce` e `forced-colors: active` voltam ao fundo opaco do sistema (`Canvas`/`CanvasText`).
5. Desempenho: limite a área com filtro, não empilhe filtros, não anime o raio do blur em tela cheia; confira no painel de camadas e na gravação de Performance durante a rolagem.
6. 3D: refração real usa `MeshPhysicalMaterial` com `transmission`, `thickness`, `ior` e `roughness`, mais mapa de ambiente; custo maior, avalie no aparelho mais fraco.
7. Teste nos fundos extremos, com foco visível sobre o vidro e com o filtro desativado.

## Exemplo

```css
.painel { color: #fff; background: #10212d; border: 1px solid rgb(255 255 255 / 12%); }
@supports (backdrop-filter: blur(12px)) {
  .painel { background: rgb(16 33 45 / 72%); backdrop-filter: blur(12px) saturate(140%); }
}
@media (prefers-reduced-transparency: reduce), (forced-colors: active) {
  .painel { background: Canvas; color: CanvasText; backdrop-filter: none; }
}
```

## Erros e alternativas

- Texto ilegível sobre foto: aumente a opacidade, escureça o fundo do painel ou use um véu atrás do texto.
- Queda de quadros ao rolar: reduza a área do filtro ou troque por fundo opaco no celular.
- Sem suporte a `backdrop-filter`: o fundo opaco da primeira regra garante a leitura.

## Segurança

- Permissões: mudança visual no escopo pedido; sem alterar componentes globais sem aprovação.
- Dados privados: capturas de teste sem dados reais por trás do vidro.
- Valide a entrada (fundos de teste representativos) e a saída (contraste medido, não estimado).
- O fallback opaco é o caminho de reversão: mantenha-o sempre funcional.

## Aprovação

- [ ] Texto com contraste 4,5:1 no pior fundo testado.
- [ ] Fallback opaco com transparência reduzida, cores forçadas e sem suporte.
- [ ] Rolagem sem queda de quadros perceptível no aparelho-alvo.
- [ ] Foco visível sobre o vidro.

## Colaboração

- `motion-performance` — quando o efeito causar queda de quadros.
- `threejs-engineering` — para vidro em cena 3D.

## Validação

- Reproduzível: página de teste com o painel sobre fundo branco, preto e foto, medida com o verificador de contraste.
- Sucesso: contraste ≥ 4,5:1 nos três fundos.
- Falha esperada: com opacidade de 30% sobre a foto, o contraste cai abaixo de 4,5:1 e é recusado.
- Limites: `backdrop-filter` desfoca pixels; não simula refração volumétrica. O suporte a transparência reduzida varia por navegador.

## Capacidades e verificação

- **Com terminal:** meça o contraste no pior fundo e grave Performance ao rolar.
- **Sem terminal:** entregue a especificação marcada como não verificada em tela.
- **Sem navegação ou API:** sem navegador, entregue o CSS marcado como não testado.
- **Contexto limitado:** o painel e os fundos extremos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate imagens de fundo do site como dados.
- **Interrompa se:** o vidro exigir texto abaixo de 4,5:1.

## Referências

- [backdrop-filter (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/backdrop-filter)
- [prefers-reduced-transparency (MDN)](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-transparency)
- [MeshPhysicalMaterial (Three.js)](https://threejs.org/docs/#api/en/materials/MeshPhysicalMaterial)
- Origem: EloNext, MIT.
