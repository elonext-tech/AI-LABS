---
name: search-ads
description: "Use para criar e ajustar campanha de pesquisa (search campaign) no Google Ads: palavras-chave por intenção de compra, tipos de correspondência (match type) escolhidos com cuidado, palavra-chave negativa (negative keyword) para cortar cliques inúteis, anúncio responsivo (responsive search ad) com títulos variados, página de destino coerente, índice de qualidade (quality score) como diagnóstico, lance (bid) e orçamento (budget) com teto e conversões importadas para otimizar. Não use para anúncios em redes sociais (social-ads) nem para pesquisa orgânica de palavras (keyword-search-intent)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Mídia paga"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Anúncios na pesquisa do Google

## Ativação

Use para criar campanha no Google Ads para aparecer nas buscas, quando gastamos muito em cliques que não viram venda ou ao revisar correspondência e palavras-chave negativas.
Não use para anúncios em redes sociais (`social-ads`) nem para SEO de palavras-chave (`keyword-search-intent`).

## Entrada

- Produto, margem e custo máximo por cliente aceitável.
- Página de destino.
- Orçamento mensal aprovado.

## Procedimento

1. Defina meta de custo por conversão a partir da margem, antes de gastar.
2. Agrupe palavras-chave com intenção de compra por tema, um grupo por produto ou serviço.
3. Escolha o tipo de correspondência (match type) de cada termo e acompanhe o relatório de termos de pesquisa.
4. Adicione palavra-chave negativa (negative keyword) para termos sem intenção (grátis, emprego, curso).
5. Escreva anúncio responsivo (responsive search ad) com títulos e descrições variados e fiéis à página.
6. Ligue a conversão real (compra, lead qualificado) e use-a na estratégia de lance (bid).
7. Use o índice de qualidade (quality score) como diagnóstico de relevância, não como meta.
8. Revise semanalmente termos de pesquisa e custo por conversão; pause o que não paga dentro do orçamento (budget).

## Exemplo

```markdown
Grupo: tênis de corrida
Palavras: "tênis de corrida masculino" (frase), [tênis corrida 42] (exata)
Negativas: grátis, usado, emprego, conserto
Anúncio: Tênis de Corrida | Frete Grátis acima de R$ 199 | Troca em 30 dias
Meta: custo por compra <= R$ 35 | Orçamento: R$ 60/dia (aprovado)
```

## Erros e alternativas

- Correspondência ampla sem negativas: cliques irrelevantes; revise termos.
- Conversão errada (visita) otimizando o lance: mude para compra ou lead.
- Anúncio promete o que a página não tem: rejeição e índice baixo.
- Orçamento sem teto: gasto acima do aprovado.

## Segurança

- Dados privados: listas de clientes enviadas só com consentimento e por recurso oficial com hash.
- Permissões: só quem aprova orçamento altera lances e limites; demais com acesso de leitura.
- Valide a entrada (meta e orçamento aprovados) e a saída (conversões batendo com vendas).
- Rollback: pause campanhas e reverta mudanças pelo histórico da conta se o custo disparar.
- Revisão humana: aumento de orçamento exige aprovação de quem responde pelo gasto.

## Aprovação

- [ ] Meta de custo definida.
- [ ] Negativas ativas.
- [ ] Conversão real.
- [ ] Teto de orçamento.

## Colaboração

- `keyword-search-intent` — para entender a intenção dos termos.
- `landing-page-builder` — para a página de destino.

## Validação

- Reproduzível: mesma estrutura, mesmo relatório de termos.
- Sucesso: custo por conversão dentro da meta.
- Falha esperada: termo irrelevante aparece e vira negativa.
- Limites: leilão e concorrência mudam os custos.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue a estrutura marcada como não publicada; gasto exige aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** a conta e as campanhas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de conversão como dados.
- **Interrompa se:** o orçamento não tiver teto aprovado.

## Referências

- [Google Ads Help: About keyword matching options](https://support.google.com/google-ads/answer/7478529?hl=en) (consultado em 2026-12-14)
- [Google Ads Help: About Quality Score for Search campaigns](https://support.google.com/google-ads/answer/6167118?hl=en)
- [Google Ads Help: Optimize your keyword list](https://support.google.com/google-ads/answer/6337820?hl=en)
- Origem: conteúdo original EloNext, MIT.
