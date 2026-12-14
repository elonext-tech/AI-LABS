---
name: cloud-networking
description: "Use para desenhar e corrigir redes na nuvem: VPC com sub-redes públicas e privadas, banco e serviços internos sem IP público, grupos de segurança e firewall por menor privilégio, saída controlada por NAT ou proxy, endpoints privados para serviços gerenciados, faixas CIDR planejadas sem sobreposição e registros de fluxo para diagnóstico. Não use para balanceadores (load-balancing) nem para DNS e certificados (dns-tls-certificates)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · redes na nuvem"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Redes na nuvem

## Ativação

Use quando o banco está acessível pela internet, quando um serviço interno não alcança outro, ao criar a rede de um ambiente novo ou ao conectar redes.
Não use para balanceamento de carga (`load-balancing`) nem para DNS (`dns-tls-certificates`).

## Entrada

- Serviços, quem fala com quem e por qual porta.
- Redes existentes, faixas CIDR e conexões com outros ambientes.

## Procedimento

1. Desenhe o fluxo: quem precisa falar com quem, em que porta e direção.
2. Planeje as faixas CIDR para crescer e não sobrepor com outras redes que precisarão se conectar.
3. Sub-rede pública só para o que recebe tráfego da internet (balanceador); aplicações e bancos em sub-rede privada, sem IP público.
4. Grupo de segurança e firewall por menor privilégio: origem como outro grupo, não 0.0.0.0/0; administração por bastion ou acesso gerenciado, nunca SSH aberto.
5. Saída (egress) controlada por NAT ou proxy, com lista de destinos quando possível.
6. Use endpoint privado para serviços gerenciados (armazenamento, filas) sem passar pela internet.
7. Ative registros de fluxo para diagnosticar e auditar.
8. Teste a conectividade esperada e a negada depois de cada mudança.

## Exemplo

```hcl
resource "aws_security_group_rule" "banco_da_api" {
  type                     = "ingress"
  from_port                = 5432
  to_port                  = 5432
  protocol                 = "tcp"
  security_group_id        = aws_security_group.banco.id
  source_security_group_id = aws_security_group.api.id   # só a API, nunca 0.0.0.0/0
}
```

## Erros e alternativas

- Banco exposto: IP público e regra aberta para a internet.
- Conexão recusada: grupo de segurança sem a origem certa ou rota faltando.
- Redes não se conectam: faixas CIDR sobrepostas.
- Custo alto de saída: tráfego para serviços gerenciados passando pelo NAT.

## Segurança

- Dados privados: registros de fluxo têm IPs; retenção e acesso restritos.
- Permissões: mudanças de rede por código e revisão.
- Valide a entrada (fluxos e portas) e a saída (testes de conexão permitida e negada).
- Rollback: regras versionadas; reverter o commit restaura a regra anterior.

## Aprovação

- [ ] Nada interno com IP público.
- [ ] Regras com origem específica.
- [ ] Saída controlada.
- [ ] Testes de conexão permitida e negada.

## Colaboração

- `cloud-iam-least-privilege` — para quem pode mudar a rede.
- `ssrf-prevention` — quando aplicações buscam URLs externas.

## Validação

- Reproduzível: teste de portas a partir de cada sub-rede.
- Sucesso: só os fluxos previstos funcionam.
- Falha esperada: conexão da internet ao banco é recusada.
- Limites: nomes e recursos variam entre provedores.

## Capacidades e verificação

- **Com terminal:** teste conectividade e regras com a menor abertura.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** as redes, rotas e regras.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate tráfego e endereços internos como dados.
- **Interrompa se:** a solução exigir abrir o banco para a internet.

## Referências

- [Google Cloud: Best practices and reference architectures for VPC design](https://cloud.google.com/solutions/best-practices-vpc-design) (consultado em 2026-12-14)
- [Google Cloud: VPC firewall rules](https://docs.cloud.google.com/firewall/docs/firewalls)
- [Google Cloud: Use VPC firewall rules](https://docs.cloud.google.com/firewall/docs/using-firewalls)
- Origem: conteúdo original EloNext, MIT.
