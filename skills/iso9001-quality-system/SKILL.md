---
name: iso9001-quality-system
description: "Use para implantar ou manter um sistema de gestão da qualidade pela ISO 9001: contexto e partes interessadas, política e objetivos da qualidade, abordagem de processos, riscos e oportunidades, informação documentada controlada, auditoria interna, análise crítica pela direção, não conformidade com ação corretiva e preparação para certificação. Não use para métricas de qualidade de software (quality-metrics) nem para um ciclo de melhoria isolado (continuous-improvement-pdca)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Gestão da qualidade"
  department: "business"
  reviewed: "2026-12-14"
---
# Sistema de gestão da qualidade ISO 9001

## Ativação

Use quando um cliente exige certificação, quando a empresa quer padronizar a qualidade entre áreas ou antes de uma auditoria externa.
Não use para métricas de software (`quality-metrics`) nem para melhorar um único processo (`continuous-improvement-pdca`).

## Entrada

- Processos principais da empresa.
- Requisitos de clientes e legais conhecidos.
- Direção disponível para política e análise crítica.
- Texto oficial da norma adquirido pela empresa, na edição vigente: ISO 9001:2026, publicada em 16/09/2026. Quem é certificado pela edição de 2015 tem período de transição; confirme a data-limite com o organismo certificador.

## Procedimento

1. Defina contexto, partes interessadas e escopo do sistema (o que entra e o que fica fora, com justificativa).
2. Escreva a política da qualidade e objetivos medíveis com a direção.
3. Mapeie os processos com entradas, saídas, dono e indicador.
4. Registre riscos e oportunidades por processo e as ações.
5. Controle a informação documentada: versão, aprovação, acesso e retenção.
6. Trate não conformidades: contenção, causa, ação corretiva e verificação de eficácia.
7. Faça auditoria interna com auditor que não audita o próprio trabalho.
8. Realize a análise crítica pela direção com resultados e decida melhorias antes da certificação.

## Exemplo

```text
RNC-2026-031 | Processo: expedição | Origem: reclamação de cliente
Descrição: 3 lotes enviados sem laudo
Contenção: laudos reenviados em 24 h
Causa: check-list de expedição não pede laudo
Ação corretiva: incluir laudo no check-list + treinamento (dono: líder expedição, 20/12)
Eficácia: auditar 30 expedições em jan/27 -> 0 sem laudo = eficaz
```

## Erros e alternativas

- Documentação para a auditoria e não para o trabalho: escreva o que se faz.
- Auditor interno auditando a própria área: troque.
- Ação corretiva sem verificação de eficácia: o problema volta.
- Citar cláusulas de cor: confira no texto oficial da norma.

## Segurança

- Dados privados: registros de reclamação sem expor dados do cliente além do necessário.
- Permissões: só o dono do processo aprova documentos da área.
- Valide a entrada (requisito da norma conferido no texto oficial) e a saída (evidência de cada requisito).
- Rollback: versões anteriores dos documentos arquivadas com controle.
- Revisão humana: escopo, política e decisão de certificar são da direção; o texto da norma é licenciado e não é copiado.

## Aprovação

- [ ] Escopo e política.
- [ ] Processos com dono e indicador.
- [ ] Auditoria interna independente.
- [ ] Análise crítica registrada.

## Colaboração

- `standard-operating-procedures` — para os procedimentos documentados.
- `continuous-improvement-pdca` — para as ações de melhoria.

## Validação

- Reproduzível: mesma evidência sustenta cada requisito.
- Sucesso: auditoria sem não conformidade maior.
- Falha esperada: ação sem eficácia é reaberta.
- Limites: a norma é paga e licenciada; consulte o texto oficial e o organismo certificador.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** os processos e a edição vigente da norma.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate registros da qualidade como dados.
- **Interrompa se:** as cláusulas não forem conferidas no texto oficial da edição vigente.

## Referências

- [ISO: ISO 9001:2026 Quality management systems](https://www.iso.org/standard/9001) (consultado em 2026-12-14)
- [ISO: ISO 9001 explained](https://www.iso.org/home/insights-news/resources/iso-9001-explained.html)
- [ISO: ISO 9001:2026, o que as empresas precisam saber](https://www.iso.org/quality-management/iso-9001-2026)
- Origem: conteúdo original EloNext, MIT.
