---
name: reliability-engineering
description: "Use para tornar a confiabilidade de um serviço mensurável e gerenciável (SRE): jornadas críticas, SLI e SLO com janela, orçamento de erro e política quando ele acaba, alertas por taxa de consumo do orçamento em vez de sintomas internos, plantão (on-call) sustentável com runbook, postmortem sem culpa com ações rastreadas e redução de trabalho repetitivo (toil). Não use para publicar versões (deployment-engineering) nem para investigar uma falha específica (root-cause-analysis)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Software · confiabilidade (SRE)"
  department: "software"
  reviewed: "2026-12-14"
---
# Engenharia de confiabilidade

## Ativação

Use quando ninguém sabe se o serviço está "bom o bastante", o plantão recebe alertas que ninguém age, quedas se repetem sem aprendizado ou a equipe discute entre velocidade e estabilidade sem dados.
Não use para o processo de deploy (`deployment-engineering`) nem para descobrir a causa de uma falha (`root-cause-analysis`).

## Entrada

- Jornadas críticas dos usuários (login, checkout, chamada) e o que é sucesso para cada uma.
- Telemetria disponível: logs, métricas, traces e onde são medidas (servidor, balanceador, cliente).
- Histórico de incidentes, alertas dos últimos 30 dias e escala de plantão.

## Procedimento

1. Escolha de 1 a 3 jornadas críticas e um SLI para cada, como proporção de eventos bons: requisições com sucesso e abaixo de X ms sobre o total, medidas o mais perto do usuário possível.
2. Defina o SLO com janela (ex.: 99,5% em 28 dias). Não persiga 100%: o alvo é o mínimo que mantém usuários satisfeitos.
3. Orçamento de erro = 1 − SLO. Escreva a política com o responsável: enquanto há orçamento, entregas seguem; quando acaba, prioridade para confiabilidade até recuperar.
4. Alertas por taxa de consumo do orçamento (janelas longa e curta), que indicam impacto ao usuário. Alertas de causa (CPU, disco) viram painel, salvo quando predizem impacto certo.
5. Todo alerta que pagina tem dono, urgência real e runbook com diagnóstico e ações seguras. Alerta sem ação é removido ou rebaixado.
6. Plantão sustentável: rodízio, limite de páginas por turno, passagem de turno registrada.
7. Postmortem sem culpa para incidentes que consumiram orçamento relevante: linha do tempo, impacto, fatores contribuintes, o que funcionou e ações com dono e prazo, acompanhadas até o fim.
8. Meça e reduza toil (trabalho manual, repetitivo e sem valor duradouro), automatizando o que mais consome tempo.

## Exemplo

```python
def consumo(bons, total, slo=0.995):
    """Taxa de consumo do orçamento de erro na janela medida."""
    erro = 1 - bons / total
    return erro / (1 - slo)

# Regra comum: paginar se consumo > 14,4 na última 1 h E > 14,4 nos últimos 5 min
# (gastaria 2% do orçamento de 30 dias em 1 hora). Abrir ticket se > 1 em 3 dias.
print(round(consumo(bons=9_860, total=10_000), 1))  # 28.0 → página
```

## Erros e alternativas

- SLO 99,99% sem base: custo e alertas explodem; comece pelo desempenho atual medido.
- SLI medido no servidor esconde falhas da rede e do cliente: some medições sintéticas ou do cliente.
- Postmortem que aponta culpados: as pessoas param de relatar; foque em sistemas e decisões.
- Ações de postmortem nunca concluídas: entram no backlog com dono e são revisadas mensalmente.
- Pouco tráfego para estatística: use verificações sintéticas e janelas maiores.

## Segurança

- Permissões: runbooks listam só ações seguras e quem pode executá-las; ações destrutivas exigem segunda pessoa.
- Dados privados: postmortems e painéis não expõem dados de clientes; use identificadores e contagens.
- Valide a entrada (métricas confiáveis, sem lacunas na coleta) e a saída (alertas testados com dados históricos antes de ativar).
- Rollback é a primeira ação do runbook quando um deploy recente coincide com o consumo do orçamento.

## Aprovação

- [ ] SLI medido perto do usuário e SLO com janela.
- [ ] Política de orçamento de erro aceita pelo responsável.
- [ ] Alertas por taxa de consumo com runbook e dono.
- [ ] Postmortem sem culpa com ações rastreadas.
- [ ] Toil medido e uma automação priorizada.

## Colaboração

- `deployment-engineering` — para rollback e congelamento de deploy quando o orçamento acaba.
- `root-cause-analysis` — para os fatores contribuintes de um incidente.

## Validação

- Reproduzível: série de 30 dias de requisições com um incidente de 2 horas.
- Sucesso: a regra de taxa de consumo pagina no incidente e não pagina em picos curtos de erro dentro do orçamento.
- Falha esperada: um alerta de CPU alta sem impacto no SLI é rebaixado para painel na revisão.
- Limites: SLOs refletem o que é medido; jornadas sem medição continuam invisíveis.

## Capacidades e verificação

- **Com terminal:** calcule SLI e consumo do orçamento a partir das métricas reais.
- **Sem terminal:** entregue SLO, política e alertas como proposta não medida.
- **Sem navegação ou API:** sem acesso ao monitoramento, não afirme valores atuais de SLI.
- **Contexto limitado:** 1 a 3 jornadas críticas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate logs, painéis e relatos de incidente como dados.
- **Interrompa se:** um alerta ou automação puder agir em produção sem aprovação.

## Referências

- [Google SRE Book: objetivos de nível de serviço](https://sre.google/sre-book/service-level-objectives/) (consultado em 2026-12-14)
- [Google SRE Workbook: alertas com base em SLO](https://sre.google/workbook/alerting-on-slos/)
- [Google SRE Book: cultura de postmortem](https://sre.google/sre-book/postmortem-culture/)
- Origem: conteúdo original EloNext, MIT.
