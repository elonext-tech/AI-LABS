---
name: estimation-forecasting
description: "Use para responder quando algo fica pronto sem promessa falsa: previsão (forecast) probabilística a partir da vazão (throughput) histórica, simulação de Monte Carlo com intervalo e nível de confiança, itens fatiados em tamanhos parecidos, incerteza e trabalho não planejado considerados, estimativa como faixa (range), atualização a cada semana com dados novos e comunicação em probabilidade, não em data única. Não use para organizar o fluxo do quadro (kanban-flow) nem para montar o roadmap (roadmap-planning)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Gestão e publicação · previsão de prazos"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Estimativas e previsão de prazos

## Ativação

Use quando perguntam quando o projeto fica pronto, quando as estimativas da equipe sempre erram o prazo ou ao comprometer uma data com cliente.
Não use para limites de WIP (`kanban-flow`) nem para priorizar temas (`roadmap-planning`).

## Entrada

- Itens restantes e histórico de entregas (pelo menos 8 a 10 semanas).
- Data desejada e quem vai receber a previsão.

## Procedimento

1. Conte os itens restantes e fatie os grandes em tamanhos parecidos com os históricos.
2. Colete a vazão (throughput) semanal histórica: quantos itens terminaram por semana.
3. Rode uma simulação de Monte Carlo: sorteie semanas do histórico até cobrir os itens, milhares de vezes.
4. Leia o resultado como probabilidade: 50%, 85% e 95% de chance de terminar até cada data.
5. Considere incerteza: itens novos que aparecem (crescimento do escopo) e trabalho não planejado.
6. Comunique em faixa (range) com nível de confiança, nunca uma data única sem probabilidade.
7. Atualize a previsão toda semana com dados novos.
8. Quando a data é fixa, use a simulação para decidir quanto escopo cabe.

## Exemplo

```python
import random

vazao_semanal = [4, 6, 3, 5, 7, 2, 5, 6, 4, 5]   # histórico real de itens por semana
itens_restantes = 38
crescimento = 1.15                                   # escopo costuma crescer 15%

def simular():
    alvo, semanas, feitos = itens_restantes * crescimento, 0, 0
    while feitos < alvo:
        feitos += random.choice(vazao_semanal)
        semanas += 1
    return semanas

random.seed(42)
resultados = sorted(simular() for _ in range(10_000))
for p in (50, 85, 95):
    print(f"{p}% de chance em até {resultados[int(len(resultados) * p / 100) - 1]} semanas")
```

## Erros e alternativas

- Data furada de novo: estimativa única sem incerteza.
- Previsão irreal: histórico curto ou itens de tamanhos muito diferentes.
- Escopo cresce e a data não muda: crescimento não considerado.
- Previsão velha: não atualizada semanalmente.

## Segurança

- Dados privados: só contagens de itens, sem dados de pessoas.
- Permissões: compromissos com clientes passam por quem responde pelo contrato.
- Valide a entrada (histórico suficiente) e a saída (faixa com probabilidade).
- Rollback: previsão anterior guardada para comparar.

## Aprovação

- [ ] Histórico de vazão usado.
- [ ] Faixa com probabilidade.
- [ ] Crescimento de escopo considerado.
- [ ] Atualização semanal.

## Colaboração

- `kanban-flow` — para medir vazão e tempo de ciclo.
- `stakeholder-communication` — para comunicar a previsão.

## Validação

- Reproduzível: mesma semente e histórico dão a mesma previsão.
- Sucesso: entregas caem dentro da faixa de 85% na maioria das vezes.
- Falha esperada: histórico curto gera faixa larga.
- Limites: mudança grande na equipe invalida o histórico.

## Capacidades e verificação

- **Com terminal:** rode a simulação de Monte Carlo com o histórico de vazão.
- **Sem terminal:** entregue o plano e os modelos marcados como não aplicados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o histórico e o escopo.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o histórico for curto demais para prever.

## Referências

- [ProKanban: Flow Forecasting Pocket Guide](https://prokanban.org/forecasting-pocket-guide) (consultado em 2026-12-14)
- [ProKanban: What is Throughput and Why Should You Care](https://prokanban.org/blog/what-is-throughput-and-why-should-you-care)
- [ProKanban: Monte Carlo Simulations, Accuracy, and Unplanned Work](https://prokanban.org/blog/monte-carlo-simulations-accuracy-and-unplanned-work-a-case-study)
- Origem: conteúdo original EloNext, MIT.
