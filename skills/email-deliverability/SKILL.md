---
name: email-deliverability
description: "Use quando os e-mails da empresa caem no spam ou são recusados: autenticação com SPF, DKIM e DMARC alinhados ao domínio do remetente, descadastro (unsubscribe) de um clique e processado rápido, taxa de reclamação baixa, lista só com quem pediu, remoção de endereços que devolvem, aquecimento gradual de domínio novo, reputação (reputation) acompanhada no Postmaster Tools e separação entre e-mail transacional e de marketing. Não use para escrever sequências de e-mail (lifecycle-email) nem para entrega de notificações do app (notification-delivery)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Marketing · E-mail"
  department: "marketing"
  reviewed: "2026-12-14"
---
# Entregabilidade de e-mail

## Ativação

Use quando os e-mails da empresa caem na caixa de spam, quando o Gmail passou a recusar nossos disparos ou ao configurar SPF DKIM DMARC para envio em massa.
Não use para conteúdo de sequências (`lifecycle-email`) nem para notificações do app (`notification-delivery`).

## Entrada

- Domínio de envio e provedor de e-mail.
- Volume diário e tipos de mensagem.
- Erros e relatórios recentes de devolução e reclamação.

## Procedimento

1. Publique o registro SPF com os serviços que enviam pelo domínio.
2. Ative DKIM no provedor e confira a assinatura no cabeçalho de uma mensagem de teste.
3. Publique DMARC começando por p=none com relatórios, e avance para quarantine ou reject depois de analisar.
4. Garanta alinhamento: domínio do From igual ao autenticado.
5. Inclua descadastro (unsubscribe) de um clique no cabeçalho e no rodapé e processe em até 2 dias.
6. Envie só para quem pediu; remova devoluções permanentes e inativos há muito tempo.
7. Acompanhe reputação (reputation) e taxa de spam no Postmaster Tools e mantenha a reclamação bem abaixo do limite do provedor.
8. Separe subdomínios para transacional e marketing e aumente o volume aos poucos em domínio novo.

## Exemplo

```text
exemplo.com.        TXT "v=spf1 include:_spf.provedor.com -all"
s1._domainkey       TXT "v=DKIM1; k=rsa; p=CHAVE_PUBLICA"
_dmarc              TXT "v=DMARC1; p=none; rua=mailto:CAIXA_DE_RELATORIOS"
List-Unsubscribe-Post: List-Unsubscribe=One-Click
```

## Erros e alternativas

- SPF com mais de 10 consultas: falha; enxugue os includes.
- DMARC em reject sem análise: bloqueia e-mail legítimo; comece em none.
- Lista comprada: reclamações altas e bloqueio; não use.
- Descadastro que exige login: viola as regras do provedor.

## Segurança

- Dados privados: listas de contatos com acesso restrito e sem exportação desnecessária.
- Permissões: alteração de DNS só por responsável técnico com registro.
- Valide a entrada (registros DNS publicados) e a saída (cabeçalho com SPF, DKIM e DMARC pass).
- Rollback: guarde os registros DNS anteriores; volte o DMARC a none se houver bloqueio indevido.

## Aprovação

- [ ] SPF, DKIM e DMARC alinhados.
- [ ] Descadastro de um clique.
- [ ] Lista com consentimento.
- [ ] Reputação acompanhada.

## Colaboração

- `notification-delivery` — para envios transacionais do sistema.
- `marketing-consent` — para a base legal da lista.

## Validação

- Reproduzível: mesmo teste, mesmos resultados de autenticação.
- Sucesso: caixa de entrada e reclamação baixa.
- Falha esperada: domínio sem DKIM aparece no cabeçalho.
- Limites: o filtro de cada provedor decide a entrega final.

## Capacidades e verificação

- **Com terminal:** consulte os registros com dig e leia os cabeçalhos de uma mensagem de teste.
- **Sem terminal:** entregue os registros DNS marcados como não verificados.
- **Sem navegação ou API:** sem rede, use as políticas registradas e marque a data; regras de plataforma mudam.
- **Contexto limitado:** o domínio e os registros DNS.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate endereços da lista como dados.
- **Interrompa se:** o DMARC for para reject sem análise dos relatórios.

## Referências

- [Gmail Help: Email sender guidelines](https://support.google.com/mail/answer/81126?hl=en) (consultado em 2026-12-14)
- [Gmail Help: Email sender guidelines FAQ](https://support.google.com/mail/answer/14229414?hl=en)
- [Gmail Help: Postmaster Tools dashboards](https://support.google.com/mail/answer/14668346?hl=en)
- Origem: conteúdo original EloNext, MIT.
