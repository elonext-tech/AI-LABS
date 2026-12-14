---
name: load-balancing
description: "Use para distribuir tráfego entre servidores com segurança: balanceador de camada 7 ou camada 4 conforme o caso, verificação de saúde (health check) que reflete se a instância pode atender, drenagem de conexões (draining) no deploy, timeouts coerentes entre balanceador e aplicação, terminação TLS, sessões sem depender de afinidade, distribuição por zonas e cabeçalhos de IP real confiáveis. Não use para DNS (dns-tls-certificates) nem para escalonamento (autoscaling-capacity)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · balanceamento"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Balanceamento de carga

## Ativação

Use ao distribuir tráfego entre vários servidores, quando usuários perdem a sessão ao trocar de servidor, quando o deploy causa erros 502 ou ao configurar health checks.
Não use para registros de DNS (`dns-tls-certificates`) nem para decidir quantas réplicas (`autoscaling-capacity`).

## Entrada

- Serviços atrás do balanceador, protocolos e padrões de tráfego.
- Configuração atual de health check, timeouts e sessão.

## Procedimento

1. Escolha camada 7 (HTTP: rotas, cabeçalhos, TLS) ou camada 4 (TCP/UDP: desempenho, protocolos não HTTP).
2. Health check que reflete se a instância consegue atender (rota de prontidão), sem derrubar todas por dependência compartilhada.
3. No deploy, retire a instância do balanceador e aguarde a drenagem (draining) antes de parar.
4. Timeouts coerentes: o balanceador espera mais que a aplicação, e conexões ociosas da aplicação duram mais que as do balanceador.
5. Termine TLS no balanceador com certificado gerenciado; criptografe até a aplicação quando exigido.
6. Sessão fora da instância (armazenamento compartilhado ou token) em vez de afinidade (sticky); round robin ou menor número de conexões conforme o caso.
7. Distribua entre zonas de disponibilidade.
8. Confie em cabeçalhos de IP real só quando vêm do balanceador.

## Exemplo

```text
Grupo de destino "api":
  health check: GET /pronto a cada 10 s, 3 falhas = fora, 2 sucessos = dentro
  deregistration delay (draining): 30 s   # maior que a requisição mais longa esperada
  idle timeout do balanceador: 60 s; keep-alive da aplicação: 75 s
  algoritmo: menor número de requisições pendentes
  zonas: a, b, c · TLS: certificado gerenciado, TLS 1.2+
```

## Erros e alternativas

- Erros 502 no deploy: instância parada antes da drenagem.
- 502 aleatórios: keep-alive da aplicação menor que o timeout do balanceador.
- Sessão perdida: estado na memória da instância.
- Todas as instâncias fora: health check depende do banco que oscilou.

## Segurança

- Dados privados: logs de acesso com IPs têm retenção definida.
- Permissões: mudanças por código e revisão.
- Valide a entrada (configuração) e a saída (deploy com tráfego e sem erros).
- Rollback: configuração anterior versionada.

## Aprovação

- [ ] Health check adequado.
- [ ] Drenagem no deploy.
- [ ] Timeouts coerentes.
- [ ] Sessão sem afinidade e várias zonas.

## Colaboração

- `service-lifecycle` — para encerramento gracioso na aplicação.
- `dns-tls-certificates` — para domínio e certificado do balanceador.

## Validação

- Reproduzível: deploy com tráfego contínuo de teste.
- Sucesso: zero erros durante o deploy.
- Falha esperada: instância com prontidão falhando deixa de receber tráfego.
- Limites: recursos e nomes variam entre provedores.

## Capacidades e verificação

- **Com terminal:** faça deploy de teste e confira drenagem e 502.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o balanceador e os alvos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate tráfego e sessões como dados.
- **Interrompa se:** a mudança exigir produção sem autorização.

## Referências

- [AWS: Health checks for Application Load Balancer target groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-health-checks.html) (consultado em 2026-12-14)
- [AWS: Edit target group attributes for your Application Load Balancer](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html)
- [AWS: Register targets with your Application Load Balancer target group](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/target-group-register-targets.html)
- Origem: conteúdo original EloNext, MIT.
