---
name: utm-campaign-tracking
description: "Use para saber de qual post, e-mail ou anúncio veio cada visita e venda: parâmetros UTM (utm_source, utm_medium, utm_campaign, utm_content, utm_term) em todo link externo de campanha, padrão de nomes (naming convention) em minúsculas, origem (source) e mídia (medium) de uma lista fechada, registro central dos links, sem UTM em links internos e conferência para que nada apareça como tráfego direto (direct) por engano. Não use para configurar eventos do Analytics (ga4-analytics) nem para modelos de atribuição (marketing-attribution)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Analytics"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Links de campanha com UTM

## Ativação

Use para saber de qual post veio cada venda, quando links da campanha aparecem como tráfego direto ou ao definir um padrão de nomes para os parâmetros UTM.
Não use para eventos do Analytics (`ga4-analytics`) nem para atribuição (`marketing-attribution`).

## Entrada

- Campanhas e canais ativos.
- Ferramenta de analytics usada.
- Quem cria links na equipe.

## Procedimento

1. Defina a lista fechada de origem (source): instagram, google, newsletter, parceiro-x.
2. Defina a lista de mídia (medium) compatível com os canais do analytics: email, cpc, social, referral.
3. Escreva o padrão de nomes (naming convention): minúsculas, hífen, sem acento, campanha com ano e mês.
4. Monte os links com utm_source, utm_medium e utm_campaign; use utm_content para variar criativos.
5. Registre cada link numa planilha com dono, data e destino.
6. Não use UTM em links internos do próprio site: isso reinicia a sessão.
7. Teste o link e confira no relatório em tempo real se origem e mídia aparecem certas.
8. Revise mensalmente o tráfego direto (direct) e corrija links sem marcação.

## Exemplo

```text
https://loja.exemplo.com/promo?utm_source=instagram&utm_medium=social&utm_campaign=2026-12-natal&utm_content=reels-01
https://loja.exemplo.com/promo?utm_source=newsletter&utm_medium=email&utm_campaign=2026-12-natal&utm_content=botao-topo
```

## Erros e alternativas

- Instagram, instagram e IG em linhas separadas: padronize em minúsculas.
- UTM em link interno: quebra a sessão; retire.
- Link em aplicativo de mensagem sem UTM: vira direto; marque.
- Mídia fora da lista: cai em canal não atribuído.

## Segurança

- Dados privados: nunca coloque e-mail ou nome do cliente em parâmetros da URL.
- Permissões: planilha de links editável só pela equipe de marketing.
- Valide a entrada (lista fechada de valores) e a saída (teste em tempo real).
- Rollback: corrija links publicados e registre a data da troca na planilha.

## Aprovação

- [ ] Lista fechada de valores.
- [ ] Padrão de nomes.
- [ ] Sem UTM interno.
- [ ] Links testados.

## Colaboração

- `ga4-analytics` — para os relatórios de aquisição.

## Validação

- Reproduzível: mesmo link gera a mesma origem e mídia.
- Sucesso: tráfego direto cai e campanhas aparecem separadas.
- Falha esperada: valor fora da lista é detectado na revisão.
- Limites: cliques em apps que removem parâmetros continuam sem origem.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** os links e a lista de valores.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o link for interno.

## Referências

- [Google Analytics Help: URL builders, collect campaign data with custom URLs](https://support.google.com/analytics/answer/10917952?hl=en) (consultado em 2026-12-14)
- [Google Analytics Help: Traffic-source dimensions, manual tagging and auto-tagging](https://support.google.com/analytics/answer/11242870?hl=en)
- [Google Analytics Help: About traffic-source dimensions](https://support.google.com/analytics/answer/15612152?hl=en)
- Origem: conteúdo original EloNext, MIT.
