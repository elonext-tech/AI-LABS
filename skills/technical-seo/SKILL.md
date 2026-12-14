---
name: technical-seo
description: "Use quando o Google não indexa ou indexa errado as páginas do site: rastreamento (crawl) liberado no robots.txt, páginas que respondem com o status HTTP certo, URL canônica (canonical) para conteúdo duplicado, sitemap XML atualizado, redirecionamento (redirect) 301 em mudanças de endereço, conteúdo visível sem depender de script e verificação no Search Console. Não use para escolher palavras-chave (keyword-search-intent) nem para marcação de resultados avançados (structured-data-markup)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · SEO"
  department: "marketing"
  reviewed: "2026-12-14"
---
# SEO técnico

## Ativação

Use quando o Google não indexa as páginas novas do site, quando há páginas duplicadas competindo na busca ou depois de mudar endereços e domínio.
Não use para pesquisa de palavras-chave (`keyword-search-intent`) nem para dados estruturados (`structured-data-markup`).

## Entrada

- Domínio e acesso ao Search Console.
- Lista de páginas importantes.
- Mudanças recentes de endereço, plataforma ou servidor.

## Procedimento

1. Confira no Search Console o relatório de páginas e os motivos de não indexação.
2. Leia o robots.txt e retire bloqueios de rastreamento (crawl) de páginas que devem aparecer.
3. Verifique o status HTTP de cada página importante: 200 para conteúdo, 301 para mudança, 404 ou 410 para removido.
4. Para conteúdo duplicado, aponte a URL canônica (canonical) e mantenha links internos para ela.
5. Gere o sitemap XML só com URLs canônicas e indexáveis e envie ao Search Console.
6. Em mudanças de endereço, crie redirecionamento (redirect) 301 de cada URL antiga para a nova equivalente.
7. Confirme que título, texto e links aparecem no HTML renderizado, sem depender de interação.
8. Use a inspeção de URL e acompanhe a indexação por algumas semanas.

## Exemplo

```html
<!-- página de produto com variações de cor -->
<link rel="canonical" href="https://loja.exemplo.com/camiseta-basica">
<meta name="robots" content="index, follow">
<!-- robots.txt: Disallow: /carrinho/  |  Sitemap: https://loja.exemplo.com/sitemap.xml -->
```

## Erros e alternativas

- Noindex esquecido do ambiente de teste: remova antes de publicar.
- Canonical apontando para página com redirecionamento: aponte para a final.
- Sitemap com URLs 404: gere de novo a partir das canônicas.
- Mudança de domínio sem 301: tráfego cai; crie o mapa de redirecionamento.

## Segurança

- Dados privados: páginas de conta, carrinho e busca interna fora do índice.
- Permissões: acesso ao Search Console só para responsáveis pelo site.
- Valide a entrada (lista de URLs e status) e a saída (inspeção de URL indexável).
- Rollback: guarde a versão anterior do robots.txt e do mapa de redirecionamentos.

## Aprovação

- [ ] Páginas importantes indexáveis.
- [ ] Canonical coerente.
- [ ] Sitemap limpo.
- [ ] Redirecionamentos 301 testados.

## Colaboração

- `rendering-strategies` — para conteúdo renderizado no servidor.

## Validação

- Reproduzível: mesma lista de URLs, mesmos status.
- Sucesso: páginas importantes indexadas.
- Falha esperada: página com noindex é apontada.
- Limites: indexação não garante posição; o Google decide o ranking.

## Capacidades e verificação

- **Com terminal:** confira status, canonical e robots com curl.
- **Sem terminal:** entregue as correções marcadas como não verificadas.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** o site e o sitemap.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a mudança de domínio não tiver mapa de 301.

## Referências

- [Google Search Central: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) (consultado em 2026-12-14)
- [Google Search Central: Crawling and Indexing](https://developers.google.com/search/docs/crawling-indexing)
- [Google Search Central: Consolidate duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- Origem: conteúdo original EloNext, MIT.
