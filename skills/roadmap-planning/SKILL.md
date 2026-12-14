---
name: roadmap-planning
description: "Use para montar e manter um roadmap de produto que orienta sem prometer datas falsas: roadmap por resultado (outcome) e problema, não por lista de funcionalidades, horizontes agora, próximo e depois (now, next, later) com mais certeza no curto prazo, temas ligados à estratégia, critérios de priorização explícitos, dependências e capacidade visíveis, versão para cada público e revisão (review) trimestral com dados. Não use para ordenar o backlog da sprint (backlog-management) nem para prever datas (estimation-forecasting)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · roadmap"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Planejamento de roadmap

## Ativação

Use ao montar o roadmap do produto para o próximo ano, quando o roadmap está cheio de datas que nunca se cumprem ou ao alinhar diretoria e equipe sobre prioridades.
Não use para o backlog do dia a dia (`backlog-management`) nem para previsão de prazos (`estimation-forecasting`).

## Entrada

- Estratégia, metas e problemas conhecidos dos usuários.
- Capacidade das equipes e compromissos já assumidos.

## Procedimento

1. Parta dos resultados (outcome) desejados e problemas dos usuários, não de funcionalidades.
2. Agrupe em temas ligados à estratégia e às metas do período.
3. Organize em horizontes agora, próximo e depois (now, next, later): detalhe só o agora.
4. Escreva critérios de priorização (valor, urgência, esforço, risco) e aplique a todos os temas.
5. Mostre dependências entre equipes e confira contra a capacidade.
6. Use datas só para compromissos externos reais, com previsão probabilística por trás.
7. Faça versões por público: diretoria (temas e resultados), equipe (detalhe), clientes (sem promessas internas).
8. Revise (review) a cada trimestre com dados de uso e resultados alcançados.

## Exemplo

```markdown
| Agora (este trimestre) | Próximo | Depois |
|---|---|---|
| Reduzir abandono no checkout (meta: -20%) | Pagamento recorrente | Marketplace de parceiros |
| Agendamento sem ligação | App do profissional | Integração com planos de saúde |
Critérios: impacto na meta do ano · urgência · esforço · risco
Revisão: primeira semana de cada trimestre, com métricas de uso.
```

## Erros e alternativas

- Roadmap vira lista de promessas: funcionalidades com datas sem previsão.
- Tudo é prioridade: faltam critérios explícitos.
- Roadmap irreal: capacidade e dependências ignoradas.
- Documento morto: sem revisão periódica.

## Segurança

- Dados privados: roadmap externo sem planos confidenciais nem nomes de clientes.
- Permissões: quem responde pelo produto aprova mudanças de tema.
- Valide a entrada (metas e dados de uso) e a saída (temas ligados a resultados medíveis).
- Rollback: versões anteriores guardadas com o motivo das mudanças.

## Aprovação

- [ ] Temas por resultado.
- [ ] Horizontes agora, próximo e depois.
- [ ] Critérios de priorização escritos.
- [ ] Revisão trimestral marcada.

## Colaboração

- `okr-goal-setting` — para ligar temas a metas.
- `stakeholder-communication` — para comunicar o roadmap.

## Validação

- Reproduzível: mesmos critérios aplicados por outra pessoa dão ordem parecida.
- Sucesso: temas do agora entregues com resultado medido.
- Falha esperada: tema sem resultado medível não entra.
- Limites: roadmap muda com aprendizado; isso é esperado.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o quadro ou planilha que a pessoa colar.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os objetivos e a capacidade.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o roadmap prometer datas sem previsão.

## Referências

- [GOV.UK Service Manual: Developing a roadmap](https://www.gov.uk/service-manual/agile-delivery/developing-a-roadmap) (consultado em 2026-12-14)
- [GOV.UK Service Manual: Planning in agile](https://www.gov.uk/service-manual/agile-delivery/planning-agile)
- [ProKanban: Forecasting a Roadmap with Flow Metrics](https://prokanban.org/blog/forecasting-a-roadmap-with-flow-metrics)
- Origem: conteúdo original EloNext, MIT.
