---
name: lgpd-governance
description: "Use para estruturar o programa de proteção de dados pessoais da empresa pela LGPD: inventário dos tratamentos com finalidade e base legal, registro das operações, encarregado nomeado e canal do titular, atendimento a pedidos de titulares no prazo, contratos com operadores, relatório de impacto quando o risco é alto, plano de resposta a incidentes com comunicação à ANPD e treinamento das equipes. Não use para implementar retenção e exclusão no banco (personal-data-retention) nem para cookies e consentimento de marketing (marketing-consent)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Proteção de dados"
  department: "business"
  reviewed: "2026-12-14"
---
# Programa de adequação à LGPD

## Ativação

Use para adequar a empresa à LGPD, ao receber pedido de titular, ao contratar fornecedor que trata dados pessoais, depois de um incidente ou ao preparar fiscalização da ANPD.
Não use para a implementação técnica de retenção e exclusão (`personal-data-retention`) nem para cookies e consentimento de marketing (`marketing-consent`).

## Entrada

- Áreas e sistemas que tratam dados pessoais.
- Contratos com fornecedores que recebem dados.
- Políticas e avisos de privacidade atuais.

## Procedimento

1. Mapeie cada tratamento: dado, titular, finalidade, base legal, onde fica, quem acessa, com quem compartilha e por quanto tempo.
2. Mantenha o registro das operações de tratamento atualizado.
3. Nomeie o encarregado (DPO) e publique o canal de contato, conforme as regras da ANPD para o porte da empresa.
4. Crie o fluxo de pedidos de titulares (acesso, correção, eliminação, portabilidade) com prazos e registro.
5. Revise contratos com operadores: instruções, segurança, suboperadores, devolução e eliminação ao fim.
6. Faça relatório de impacto quando o tratamento for de alto risco ou envolver dados sensíveis.
7. Tenha plano de incidentes: contenção, avaliação de risco aos titulares e comunicação à ANPD e aos titulares quando exigido, no prazo da regulamentação.
8. Treine as equipes e revise o programa uma vez por ano.

## Exemplo

```csv
tratamento,dados,titular,finalidade,base_legal,local,acesso,compartilha,retencao
folha de pagamento,nome;CPF;salário;conta,funcionário,pagar salários,obrigação legal,ERP,RH;contador,contabilidade,prazo legal (confirmar com contador)
newsletter,e-mail,cliente,enviar novidades,consentimento,ferramenta de e-mail,marketing,provedor de e-mail,até a revogação
```

## Erros e alternativas

- Consentimento para tudo: escolha a base legal certa para cada finalidade.
- Inventário feito uma vez e esquecido: revise a cada mudança.
- Fornecedor sem cláusula de proteção de dados: revise o contrato.
- Incidente escondido: avalie e comunique conforme a regulamentação.

## Segurança

- Dados privados: o inventário mostra categorias, não os dados em si.
- Permissões: registro e incidentes acessíveis ao encarregado, à direção e ao jurídico.
- Valide a entrada (cada tratamento com dono) e a saída (base legal e prazo justificados).
- Rollback: decisões sobre base legal registradas com data para revisão.
- Revisão humana: base legal, relatório de impacto, comunicação de incidente e respostas à ANPD são decididos com o jurídico e o encarregado.

## Aprovação

- [ ] Inventário com base legal.
- [ ] Encarregado e canal publicados.
- [ ] Fluxo de titulares.
- [ ] Plano de incidentes testado.

## Colaboração

- `personal-data-retention` — para eliminar dados no prazo definido.
- `marketing-consent` — para o consentimento de marketing.
- `incident-response` — para a contenção técnica de incidentes.

## Validação

- Reproduzível: mesmo tratamento, mesma base legal registrada.
- Sucesso: pedidos de titulares atendidos no prazo.
- Falha esperada: tratamento sem base legal é apontado.
- Limites: não invente normas; regulamentos da ANPD mudam, confira o texto vigente.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** o inventário e as finalidades.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais tratados como dados.
- **Interrompa se:** houver incidente com dados pessoais. A decisão final é do jurídico ou do responsável legal.

## Referências

- [Planalto: LGPD, Lei 13.709/2018](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm) (consultado em 2026-12-14)
- [ANPD: Guia de agentes de tratamento e encarregado](https://www.gov.br/anpd/pt-br/assuntos/noticias/nova-versao-do-guia-dos-agentes-de-tratamento)
- [ANPD: Guia sobre a atuação do encarregado](https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-lanca-guia-sobre-atuacao-do-encarregado)
- Origem: conteúdo original EloNext, MIT.
