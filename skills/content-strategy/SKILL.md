---
name: content-strategy
description: "Use para decidir que conteúdos o site, o blog ou a newsletter devem ter: objetivo e público (audience) de cada conteúdo, necessidade (need) real do leitor, auditoria (audit) do que já existe para atualizar (update), juntar ou retirar, pilares (pillar) temáticos, calendário editorial (editorial calendar) que a equipe sustenta, conteúdo útil feito para pessoas antes de buscadores, dono por peça e métrica (metric) de sucesso revista. Não use para escrever um artigo (blog-editor) nem para pesquisa de palavras-chave (keyword-search-intent)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Conteúdo"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Estratégia de conteúdo

## Ativação

Use para decidir que conteúdos o blog deve ter no próximo trimestre, quando o site tem centenas de artigos velhos e ninguém lê ou ao montar estratégia de conteúdo com pilares, auditoria e calendário editorial.
Não use para escrever o post (`blog-editor`) nem para palavras-chave (`keyword-search-intent`).

## Entrada

- Objetivos de negócio e público.
- Inventário do conteúdo atual com métricas.
- Capacidade da equipe.

## Procedimento

1. Escreva para cada público a necessidade (need) que o conteúdo atende.
2. Faça a auditoria (audit): liste cada página com visitas, data e dono.
3. Decida para cada uma: manter, atualizar (update), juntar ou retirar com redirecionamento.
4. Defina 3 a 5 pilares (pillar) que ligam necessidades do público aos objetivos.
5. Monte o calendário editorial (editorial calendar) com o que a equipe sustenta.
6. Escreva para pessoas: conteúdo útil, com experiência real, antes de pensar no buscador.
7. Dê um dono e uma data de revisão para cada peça.
8. Escolha a métrica (metric) de sucesso por objetivo e revise a cada trimestre.

## Exemplo

```markdown
Auditoria (amostra):
/blog/promo-2019      12 visitas/mês  -> retirar + redirecionar para /promocoes
/blog/como-medir-pe   900 visitas/mês -> atualizar dados de 2026
/blog/tamanho-ideal e /blog/guia-tamanhos -> juntar em /guia-de-tamanhos
Pilar "Cuidar da roupa": 2 artigos/mês | dono: Ana | revisão: mar/2027
```

## Erros e alternativas

- Produção sem auditoria: conteúdo novo compete com o velho.
- Conteúdo feito para buscador: pouco útil e cai na busca.
- Calendário irreal: pare de publicar; reduza.
- Sem dono: peças envelhecem com informação errada.

## Segurança

- Dados privados: casos de clientes publicados só com autorização.
- Permissões: publicar e retirar páginas com revisão do responsável.
- Valide a entrada (inventário com métricas) e a saída (cada peça com dono, objetivo e métrica).
- Rollback: página retirada recebe redirecionamento e fica arquivada para restaurar se preciso.

## Aprovação

- [ ] Necessidades escritas.
- [ ] Auditoria feita.
- [ ] Pilares e calendário.
- [ ] Dono e métrica por peça.

## Colaboração

- `keyword-search-intent` — para intenção de busca de cada pilar.
- `blog-editor` — para escrever as peças.

## Validação

- Reproduzível: mesma auditoria, mesmas decisões.
- Sucesso: menos páginas, mais visitas úteis.
- Falha esperada: peça sem dono é apontada.
- Limites: resultado leva meses.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** o inventário e os objetivos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a produção começar sem auditoria do que existe.

## Referências

- [GOV.UK: Plan and manage content](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/) (consultado em 2026-12-14)
- [GOV.UK: Understand content design](https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/plan-manage-content/understand-content-design/)
- [Google Search Central: Google Search Essentials](https://developers.google.com/search/docs/essentials)
- Origem: conteúdo original EloNext, MIT.
