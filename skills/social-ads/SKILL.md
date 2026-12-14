---
name: social-ads
description: "Use para impulsionar e anunciar no Instagram e Facebook com a Meta: objetivo (objective) da campanha igual ao resultado desejado, público (audience) amplo ou baseado em clientes com consentimento, conjunto de anúncios (ad set) com orçamento e frequência (frequency) acompanhados, teste de criativo (creative) com poucas variáveis, pixel ou API de conversões medindo o evento certo, links com UTM e anúncios que respeitam a política (policy) de publicidade. Não use para anúncios na pesquisa do Google (search-ads) nem para posts orgânicos (social-media-calendar)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Mídia paga"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Anúncios em redes sociais

## Ativação

Use para impulsionar anúncio no Instagram e Facebook, quando o anúncio foi reprovado pela política da plataforma ou ao testar objetivo, público e criativo de campanhas Meta ads.
Não use para Google Ads (`search-ads`) nem para posts orgânicos (`social-media-calendar`).

## Entrada

- Objetivo de negócio e meta de custo.
- Criativos disponíveis.
- Orçamento aprovado e eventos medidos no site.

## Procedimento

1. Escolha o objetivo (objective) que corresponde ao resultado real: vendas, leads, tráfego ou reconhecimento.
2. Confirme que o pixel ou a API de conversões registra o evento certo sem dados pessoais em texto aberto.
3. Defina o público (audience): comece amplo; use listas de clientes só com consentimento.
4. Crie poucos conjuntos de anúncios (ad set) com orçamento suficiente para aprender.
5. Teste criativos (creative) mudando uma variável por vez: imagem, gancho ou oferta.
6. Use UTM nos links para cruzar com o analytics.
7. Leia a política (policy) de publicidade antes: saúde, finanças, apostas e antes/depois têm regras.
8. Acompanhe custo por resultado e frequência (frequency); troque criativos cansados.

## Exemplo

```markdown
Campanha: Vendas | Evento: Purchase (API de conversões)
Conjunto A: público amplo BR 25-45 | R$ 80/dia
Criativo 1: vídeo 15s gancho "sem costura" | Criativo 2: carrossel 4 cores
Link: ...?utm_source=meta&utm_medium=paid-social&utm_campaign=2026-12-natal
Regra: pausar criativo com frequência > 4 e custo por compra > R$ 40
```

## Erros e alternativas

- Objetivo de tráfego para quem quer vendas: otimiza cliques baratos.
- Anúncio reprovado: texto com promessa de saúde ou antes/depois; ajuste à política.
- Muitos conjuntos com pouco orçamento: nenhum aprende; consolide.
- Pixel duplicado: compras contadas duas vezes.

## Segurança

- Dados privados: listas de clientes só com consentimento, enviadas pelo recurso oficial com hash.
- Permissões: acesso ao gerenciador por papéis do Business Manager, sem compartilhar login.
- Valide a entrada (objetivo e evento) e a saída (custo por resultado e eventos conferidos).
- Rollback: pause o conjunto e reverta mudanças se o gasto sair do orçamento.
- Revisão humana: anúncios de categorias reguladas revisados por responsável antes de publicar.

## Aprovação

- [ ] Objetivo correto.
- [ ] Evento medido.
- [ ] Criativos testados.
- [ ] Política lida.

## Colaboração

- `utm-campaign-tracking` — para marcar os links.

## Validação

- Reproduzível: mesma estrutura, mesmas regras de pausa.
- Sucesso: custo por resultado dentro da meta.
- Falha esperada: anúncio fora da política é reprovado e corrigido.
- Limites: leilão e algoritmo mudam o alcance.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue a estrutura marcada como não publicada; gasto exige aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** a campanha e o público.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de clientes para públicos como dados.
- **Interrompa se:** o gasto passar do aprovado.

## Referências

- [Meta Business Help: How to choose the right ad objective](https://www.facebook.com/business/help/1438417719786914) (consultado em 2026-12-14)
- [Meta Business Help: Create an ad with Advantage+ creative](https://www.facebook.com/business/help/450789729226722)
- [Meta for Business: Advantage+ audience](https://www.facebook.com/business/ads/meta-advantage-plus/audience)
- Origem: conteúdo original EloNext, MIT.
