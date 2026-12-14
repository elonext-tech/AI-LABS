---
name: change-management-adoption
description: "Use para que pessoas adotem de fato um sistema ou processo novo: impacto da mudança (change) por grupo, patrocinador (sponsor) visível, comunicação (communication) do porquê antes do como, multiplicadores (champion) nas áreas, treinamento (training) prático no momento certo, escuta da resistência (resistance) como informação, métricas (metric) de adoção e reforço até virar rotina, seguindo modelos como ADKAR. Não use para publicar software (release-manager) nem para pesquisa com usuários (user-interviews)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · gestão da mudança"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Gestão da mudança e adoção

## Ativação

Use quando um sistema novo que os funcionários não querem usar, ao implantar ferramenta nova na empresa sem resistência ou ao planejar treinamento de uma mudança de processo.
Não use para publicação técnica (`release-manager`) nem para pesquisa de produto (`user-interviews`).

## Entrada

- O que muda, para quem e quando.
- Patrocinador, áreas afetadas e histórico de mudanças anteriores.

## Procedimento

1. Mapeie o impacto da mudança por grupo: o que muda no dia a dia de cada um.
2. Garanta patrocinador (sponsor) visível que explica por que a mudança importa.
3. Comunique (communication) o porquê antes do como, por canais que cada grupo usa.
4. Escolha multiplicadores (champion) em cada área para tirar dúvidas e trazer feedback.
5. Treine (training) com tarefas reais, perto da data de uso, com material de consulta.
6. Escute a resistência (resistance): trate como informação sobre problemas reais.
7. Meça a adoção com métricas (metric): uso real, erros, volta ao processo antigo.
8. Reforce até virar rotina: reconheça quem adotou e desligue o caminho antigo com aviso.

## Exemplo

```markdown
Mudança: agenda em papel → sistema de agendamento · Go-live 13/01
| Grupo | O que muda | Preocupação ouvida | Ação |
|---|---|---|---|
| Recepção | marcar no sistema, não no caderno | "fica mais lento no balcão" | atalho de marcação rápida + treino com casos reais |
| Profissionais | ver agenda no celular | "e se cair a internet?" | agenda do dia impressa automática às 7h |
Multiplicadores: Carla (recepção), Dr. Paulo (profissionais)
Métricas: % de consultas marcadas no sistema (meta 95% em 4 semanas), uso do caderno
```

## Erros e alternativas

- Sistema ignorado: comunicaram o como sem o porquê.
- Treinamento esquecido: feito um mês antes do uso.
- Resistência tratada como teimosia: problemas reais não ouvidos.
- Volta ao processo antigo: caminho antigo nunca desligado.

## Segurança

- Dados privados: métricas de adoção agregadas; não exponha pessoas que resistem.
- Permissões: patrocinador aprova o desligamento do processo antigo.
- Valide a entrada (impacto por grupo levantado com as pessoas) e a saída (métricas de adoção).
- Rollback: plano para voltar ao processo antigo se o novo falhar no início.

## Aprovação

- [ ] Impacto por grupo mapeado.
- [ ] Patrocinador visível.
- [ ] Multiplicadores e treinamento.
- [ ] Métricas de adoção.

## Colaboração

- `stakeholder-communication` — para a comunicação da mudança.
- `user-interviews` — para entender as necessidades dos grupos.

## Validação

- Reproduzível: métricas de adoção calculadas da mesma fonte.
- Sucesso: meta de adoção atingida e processo antigo desligado.
- Falha esperada: grupo sem treinamento aparece com baixa adoção.
- Limites: mudança mal desenhada não se resolve com comunicação; ajuste a solução.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a mudança e os grupos afetados.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate opiniões individuais como dados.
- **Interrompa se:** o caminho antigo for desligado sem treinamento.

## Referências

- [Prosci: The ADKAR Model](https://www.prosci.com/methodology/adkar) (consultado em 2026-12-14)
- [Prosci: Change Management Process](https://www.prosci.com/blog/change-management-process)
- [GOV.UK Service Manual: How the live phase works](https://www.gov.uk/service-manual/agile-delivery/how-the-live-phase-works)
- Origem: conteúdo original EloNext, MIT.
