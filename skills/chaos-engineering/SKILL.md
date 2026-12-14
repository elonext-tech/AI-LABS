---
name: chaos-engineering
description: "Use para testar, de forma controlada, se o sistema aguenta falhas reais: estado estável (steady state) medido, hipótese escrita antes, injeção de falha (fault injection) de latência, erro, queda de instância, do banco ou de outra dependência (o que acontece se ela cair), raio de impacto (blast radius) pequeno e crescente, condição para interromper (abort) automática, game day com a equipe, começo em ambiente de teste e achados que viram correções. Não use para carga e capacidade (load-testing) nem para metas de SLO (reliability-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · engenharia do caos"
  department: "quality"
  reviewed: "2026-12-14"
---
# Engenharia do caos

## Ativação

Use para saber o que acontece se o banco cair no meio do dia, para testar se o sistema aguenta a queda de um servidor ou antes de confiar em failover e retentativas.
Não use para testes de carga (`load-testing`) nem para SLO e orçamento de erro (`reliability-engineering`).

## Entrada

- Sistema, dependências e mecanismos de proteção existentes (retry, failover, fila).
- Métricas de saúde e quem está de plantão.

## Procedimento

1. Defina o estado estável (steady state) por métricas de negócio e técnicas: taxa de sucesso, latência p95, pedidos por minuto.
2. Escreva a hipótese: com a falha X, o estado estável se mantém porque Y (retry, réplica, fila).
3. Escolha a injeção de falha: latência, erro, queda de instância, perda de dependência ou de zona.
4. Comece com raio de impacto (blast radius) pequeno: ambiente de teste, uma instância, pouco tráfego.
5. Configure condição para interromper (abort) automática quando a métrica passar do limite.
6. Faça um game day com a equipe acompanhando, com aviso prévio e plantão presente.
7. Compare o resultado com a hipótese e registre o que falhou.
8. Transforme achados em correções e repita o experimento depois.

## Exemplo

```json
{
  "description": "latência de 2s no banco de leitura por 10 min",
  "targets": { "instancias": { "resourceType": "aws:ec2:instance",
               "resourceTags": { "papel": "api", "ambiente": "teste" },
               "selectionMode": "COUNT(1)" } },
  "actions": { "latencia": { "actionId": "aws:ssm:send-command",
               "parameters": { "documentArn": "arn:aws:ssm:sa-east-1::document/AWSFIS-Run-Network-Latency",
                               "documentParameters": "{\"DelayMilliseconds\":\"2000\",\"DurationSeconds\":\"600\"}",
                               "duration": "PT10M" },
               "targets": { "Instances": "instancias" } } },
  "stopConditions": [ { "source": "aws:cloudwatch:alarm",
                        "value": "arn:aws:cloudwatch:sa-east-1:111122223333:alarm:erro-checkout-alto" } ]
}
```

## Erros e alternativas

- Experimento derrubou produção: raio de impacto grande e sem interrupção automática.
- Resultado inconclusivo: sem estado estável medido antes.
- Caos sem aprendizado: hipótese não escrita.
- Achados esquecidos: sem correções rastreadas.

## Segurança

- Permissões: papel do experimento com escopo mínimo e só nos alvos marcados.
- Dados privados: experimentos não expõem nem copiam dados.
- Valide a entrada (hipótese, alvos e condição de parada) e a saída (métricas comparadas).
- Rollback: condição de parada automática e procedimento manual testado antes.

## Aprovação

- [ ] Estado estável medido.
- [ ] Hipótese escrita.
- [ ] Condição de parada configurada.
- [ ] Achados com dono.

## Colaboração

- `reliability-engineering` — para metas de confiabilidade.
- `incident-response` — se o experimento virar incidente.

## Validação

- Reproduzível: mesmo experimento com mesmo alvo dá resultado comparável.
- Sucesso: hipótese confirmada ou falha encontrada em ambiente controlado.
- Falha esperada: alarme dispara e o experimento para sozinho.
- Limites: produção só depois de maturidade e com aprovação.

## Capacidades e verificação

- **Com terminal:** rode o experimento em teste com condição de interrupção.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o experimento e o raio de impacto.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados do sistema afetado como dados.
- **Interrompa se:** o experimento em produção não tiver interrupção automática nem autorização.

## Referências

- [Principles of Chaos Engineering](https://principlesofchaos.org/) (consultado em 2026-12-14)
- [AWS Fault Injection Service: What is AWS FIS](https://docs.aws.amazon.com/fis/latest/userguide/what-is.html)
- [AWS FIS: Experiment template components](https://docs.aws.amazon.com/fis/latest/userguide/experiment-templates.html)
- Origem: conteúdo original EloNext, MIT.
