---
name: interactive-portfolio
description: "Use ao criar uma vitrine de projetos com navegação visual, cenas opcionais em 3D ou seleção interativa de estudos de caso."
---

# Portfólio interativo

## Ferramentas

Conteúdo e ativos autorizados, HTML, navegador, teclado, verificador de links e painel de rede.

## Execução

1. Identifique público, objetivo e projetos disponíveis. Separe papel do autor, problema, solução e resultados documentados.
2. Crie um índice HTML com título e link verdadeiro para cada caso. Mantenha essa navegação disponível sem canvas.
3. Associe cada malha ou miniatura a um identificador estável. Reutilize a mesma ação de navegação para teclado, clique e toque.
4. Reserve dimensões e carregue prévias leves. Carregue a cena pesada apenas quando necessária. Ofereça versão estática e controle de movimento.
5. Teste abrir, compartilhar, recarregar, voltar e retornar ao item de origem em telas estreitas e amplas.

## Exemplo

Em uma página única, atribua a cada objeto o identificador da seção correspondente. Um link equivalente deve estar acessível fora da cena.

```html
<a href="#atlas">Ver projeto Atlas</a>
<section id="atlas" tabindex="-1" aria-labelledby="titulo-atlas">
  <h2 id="titulo-atlas">Atlas</h2>
</section>
```

Use o conteúdo real do projeto no lugar deste exemplo estrutural.

## Aprovação

Um visitante encontra todos os estudos de caso e o contato sem usar gestos especiais. Links profundos, histórico e indicador de foco funcionam com a cena desligada.

## Falhas e limites

Se a navegação 3D falhar, mantenha o índice HTML funcional. Se faltar material, registre a lacuna e evite publicar dados ou clientes inventados.

Não use imagens ou marcas sem autorização. Não assuma que dados de contato podem ser publicados em um portfólio público.

## Referências oficiais

- [WAI, estrutura de páginas](https://www.w3.org/WAI/tutorials/page-structure/)
- [MDN, History API](https://developer.mozilla.org/en-US/docs/Web/API/History_API)
- [Three.js, seleção de objetos](https://threejs.org/manual/en/picking.html)
