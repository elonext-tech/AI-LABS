---
name: structured-data-markup
description: "Use para descrever produtos, artigos, receitas, eventos ou empresa com dados estruturados (structured data) do schema.org em JSON-LD: tipo e propriedade (property) obrigatória e recomendada conforme a documentação do Google, dados iguais ao conteúdo visível (visible) na página, validação no teste de pesquisa aprimorada (rich results test), monitoramento no Search Console e sem marcar o que não existe. Não use para indexação e canonical (technical-seo) nem para o perfil da empresa no Maps (local-seo)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · SEO"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Dados estruturados para resultados avançados

## Ativação

Use para mostrar estrelas e preço no resultado do Google, para validar dados estruturados de receita e produto ou ao adicionar schema.org JSON-LD para resultados avançados.
Não use para indexação (`technical-seo`) nem para o perfil no Maps (`local-seo`).

## Entrada

- Tipo de página e conteúdo visível.
- Plataforma e onde inserir o script.
- Dados de preço, estoque ou avaliações disponíveis.

## Procedimento

1. Escolha o tipo do schema.org que descreve a página (Product, Article, Recipe, Event, Organization).
2. Leia na documentação do Google as propriedades obrigatórias e recomendadas do resultado avançado (rich result).
3. Monte o JSON-LD com dados vindos da mesma fonte que preenche a página.
4. Garanta que preço, estoque e avaliações marcados estejam visíveis (visible) na página.
5. Não marque avaliações que você mesmo escreveu nem conteúdo escondido.
6. Valide no teste de pesquisa aprimorada (rich results test) e corrija erros e avisos.
7. Publique e acompanhe os relatórios de aprimoramentos no Search Console.
8. Atualize a marcação quando o modelo da página mudar.

## Exemplo

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Camiseta Básica",
  "image": "https://loja.exemplo.com/img/camiseta.jpg",
  "offers": {"@type": "Offer", "price": "59.90", "priceCurrency": "BRL",
             "availability": "https://schema.org/InStock"}
}
```

## Erros e alternativas

- Preço no JSON-LD diferente da página: gere da mesma fonte.
- Propriedade obrigatória ausente: resultado avançado não aparece.
- Avaliação inventada ou autoavaliação: viola as diretrizes; retire.
- Marcação em página errada: tipo não corresponde ao conteúdo.

## Segurança

- Dados privados: nenhum dado pessoal de cliente na marcação.
- Permissões: alterações no modelo da página revisadas antes de publicar.
- Valide a entrada (dados da página) e a saída (teste sem erros).
- Rollback: remova o bloco JSON-LD se gerar ação manual ou erros em massa.

## Aprovação

- [ ] Tipo correto.
- [ ] Propriedades obrigatórias.
- [ ] Dados iguais aos visíveis.
- [ ] Teste sem erros.

## Colaboração

- `technical-seo` — para garantir que a página é indexável.

## Validação

- Reproduzível: mesma página, mesmo resultado no teste.
- Sucesso: aprimoramento válido no Search Console.
- Falha esperada: preço divergente é detectado.
- Limites: marcação válida não garante o resultado avançado.

## Capacidades e verificação

- **Com terminal:** valide o JSON-LD com o teste de resultados avançados.
- **Sem terminal:** entregue o JSON-LD marcado como não validado.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** a página e o tipo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de produtos como dados.
- **Interrompa se:** a avaliação marcada for inventada.

## Referências

- [Google Search Central: Intro to How Structured Data Markup Works](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) (consultado em 2026-12-14)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)
- [Schema.org: Product](https://schema.org/Product)
- Origem: conteúdo original EloNext, MIT.
