---
name: keyword-search-intent
description: "Use para descobrir o que as pessoas pesquisam antes de escrever ou ajustar uma página: lista de palavra-chave (keyword) a partir de clientes e do Keyword Planner, intenção (intent) de busca (informar, comparar, comprar, chegar a um lugar), volume e concorrência (competition) como faixas, termos de cauda longa (long tail), agrupamento de termos por página e conferência do resultado da busca (search result) real antes de decidir. Não use para problemas de indexação (technical-seo) nem para o plano editorial do trimestre (content-strategy)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · SEO"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Palavras-chave e intenção de busca

## Ativação

Use para descobrir o que as pessoas pesquisam antes de escrever o artigo, para escolher qual palavra-chave usar no título da página do produto ou ao revisar páginas que não recebem visitas da busca.
Não use para indexação (`technical-seo`) nem para o plano editorial (`content-strategy`).

## Entrada

- Produto ou tema e público.
- Perguntas reais de clientes (suporte, vendas, comentários).
- Páginas existentes do site.

## Procedimento

1. Liste termos como o cliente fala, tirados de suporte, vendas e avaliações.
2. Amplie a lista com o Keyword Planner e as sugestões da busca.
3. Classifique a intenção (intent) de cada termo: informar, comparar, comprar ou local.
4. Anote volume e concorrência (competition) como faixas, sem tratar estimativa como número exato.
5. Priorize termos de cauda longa (long tail) específicos quando o site é novo.
6. Agrupe (cluster) termos com a mesma intenção para uma única página; evite duas páginas para o mesmo grupo.
7. Pesquise o termo e veja o resultado da busca (search result): se só aparecem comparativos, não force uma página de venda.
8. Registre o mapa termo, intenção e página e use no título, no subtítulo e no texto de forma natural.

## Exemplo

```markdown
| Grupo (cluster)            | Intenção  | Volume (faixa) | Página                   |
|----------------------------|-----------|----------------|--------------------------|
| tênis corrida iniciante    | comparar  | 1k-10k         | /guia-tenis-iniciante    |
| comprar tênis corrida 42   | comprar   | 100-1k         | /tenis-corrida           |
| como amarrar tênis corrida | informar  | 100-1k         | /blog/amarrar-tenis      |
```

## Erros e alternativas

- Termo genérico demais: muita concorrência; prefira cauda longa.
- Duas páginas para o mesmo grupo: competem entre si; junte.
- Intenção errada: página de venda para busca informativa não ranqueia.
- Texto repetindo a palavra-chave: escreva para a pessoa.

## Segurança

- Dados privados: perguntas de clientes usadas sem nomes ou contatos.
- Permissões: acesso à conta de anúncios só para consulta de palavras.
- Valide a entrada (termos de clientes reais) e a saída (cada grupo com uma página e intenção).
- Rollback: mantenha o título anterior registrado para comparar desempenho.

## Aprovação

- [ ] Termos de clientes reais.
- [ ] Intenção classificada.
- [ ] Um grupo por página.
- [ ] Resultado da busca conferido.

## Colaboração

- `competitive-research` — para comparar páginas concorrentes.

## Validação

- Reproduzível: mesma lista, mesmo agrupamento.
- Sucesso: página recebe buscas do grupo planejado.
- Falha esperada: grupo com duas páginas é apontado.
- Limites: volumes são estimativas e mudam.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** o tema e as páginas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** duas páginas disputarem o mesmo grupo.

## Referências

- [Google Ads Help: Use Keyword Planner](https://support.google.com/google-ads/answer/7337243?hl=en) (consultado em 2026-12-14)
- [Google Search Central: SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
- [Google Search Central: In-Depth Guide to How Google Search Works](https://developers.google.com/search/docs/fundamentals/how-search-works)
- Origem: conteúdo original EloNext, MIT.
