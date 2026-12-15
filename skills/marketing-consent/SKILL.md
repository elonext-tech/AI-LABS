---
name: marketing-consent
description: "Use para que cookies e comunicações de marketing respeitem a lei de dados: banner de cookie com escolha real (aceitar, recusar e configurar com o mesmo destaque), categorias por finalidade (purpose), tags de marketing bloqueadas até o consentimento (consent), opt-in para e-mail e mensagens promocionais, registro (record) de quando e como cada pessoa consentiu, forma simples de revogar (withdraw), base legal confirmada com jurídico à luz da LGPD e do guia de cookies da ANPD. Não use para retenção e exclusão em banco (personal-data-retention) nem para medir eventos (ga4-analytics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · Privacidade"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Consentimento para marketing e cookies

## Ativação

Use para conferir se o banner de cookies do site está certo pela LGPD, para decidir se podemos mandar promoção para quem só fez cadastro ou ao configurar consentimento para cookies de marketing e opt-in de e-mail.
Não use para retenção em banco (`personal-data-retention`) nem para eventos de analytics (`ga4-analytics`).

## Entrada

- Lista de cookies, tags e ferramentas de marketing.
- Formulários de cadastro e canais de comunicação.
- Política de privacidade vigente e jurídico responsável.

## Procedimento

1. Inventarie cookies e tags com fornecedor, finalidade (purpose) e duração.
2. Separe por categoria: necessários, medição, marketing; só os necessários rodam sem escolha.
3. Desenhe o banner com aceitar, recusar e configurar com o mesmo destaque, sem caixas pré-marcadas.
4. Bloqueie tags de medição e marketing até o consentimento (consent) e respeite a recusa.
5. Em cadastros, peça opt-in separado e não pré-marcado para e-mail ou mensagens promocionais.
6. Registre (record) data, versão do texto e escolha de cada consentimento.
7. Ofereça forma simples de revogar (withdraw) a qualquer momento, inclusive no rodapé do site e nos e-mails.
8. Confirme a base legal e os textos com o jurídico, usando a LGPD e o guia de cookies da ANPD, sem inventar regras.

## Exemplo

```markdown
Categoria      | Exemplos            | Padrão  | Base legal (confirmar com jurídico)
---------------|---------------------|---------|-----------------------------------
Necessários    | sessão, carrinho    | ativo   | execução do serviço
Medição        | analytics           | inativo | consentimento
Marketing      | pixel de anúncios   | inativo | consentimento
E-mail promocional: caixa "Quero receber ofertas" desmarcada; registro com data e versão.
```

## Erros e alternativas

- Só botão Aceitar: escolha não é livre; inclua recusar com o mesmo destaque.
- Tag dispara antes da escolha: corrija a ordem de carregamento.
- Cadastro vira lista de promoção sem opt-in: separe o consentimento.
- Sem registro: não há como provar o consentimento.

## Segurança

- Dados privados: registro de consentimento guarda só o necessário para provar a escolha.
- Permissões: alteração de tags e banner só com revisão de privacidade.
- Valide a entrada (inventário de tags) e a saída (teste de navegação recusando tudo sem disparos).
- Rollback: volte o contêiner de tags à versão anterior se algo disparar sem consentimento.
- Revisão humana: base legal, textos e prazos confirmados por jurídico ou encarregado de dados.

## Aprovação

- [ ] Escolha livre e equilibrada.
- [ ] Tags bloqueadas até consentir.
- [ ] Opt-in separado.
- [ ] Registro e revogação.

## Colaboração

- `personal-data-retention` — para prazos e exclusão.

## Validação

- Reproduzível: mesma navegação, mesmas tags disparadas.
- Sucesso: recusa sem disparo de marketing.
- Falha esperada: tag antes do consentimento é detectada.
- Limites: não é parecer jurídico.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o texto ou o plano marcado como rascunho para aprovação.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** o banner e as tags.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate consentimentos registrados como dados.
- **Interrompa se:** a tag disparar antes da escolha do visitante.

## Referências

- [ANPD: Guia orientativo Cookies e proteção de dados pessoais](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_cookies_e_protecao_de_dados_pessoais) (consultado em 2026-12-14)
- [Lei 13.709/2018 (LGPD), Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm)
- [Google Tag Platform: configurar o modo de consentimento](https://developers.google.com/tag-platform/security/guides/consent)
- Origem: conteúdo original EloNext, MIT.
