---
name: turn-server-operations
description: "Use para operar servidores TURN próprios (coturn ou equivalente): credenciais temporárias geradas pelo backend com segredo compartilhado, realm, portas UDP, TCP e TLS na 443, faixa de portas de relay, banda e custo de relay medidos, servidores por região, bloqueio de relay para redes internas e monitoramento de alocações. Não use para diagnosticar por que uma chamada não conecta (webrtc-engineer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Comunicação · servidores TURN"
  department: "communication"
  reviewed: "2026-12-14"
---
# Operação de servidores TURN

## Ativação

Use ao subir um TURN próprio, quando o custo de relay cresce, ao trocar credenciais fixas por temporárias ou ao levar TURN para outra região.
Não use para analisar candidatos ICE de uma chamada (`webrtc-engineer`).

## Entrada

- Volume de chamadas, fração que usa relay e regiões.
- Servidor, rede e domínio disponíveis para o TURN.

## Procedimento

1. Gere credenciais temporárias no backend (usuário com validade e HMAC do segredo compartilhado, conforme o REST API para TURN); cada credencial temporária vale poucas horas; nunca publique usuário e senha fixos no cliente.
2. Configure realm, porta 3478 UDP e TCP e TLS na 443 para redes corporativas.
3. Defina a faixa de portas de relay e abra só ela no firewall.
4. Bloqueie relay para endereços internos e de metadados da nuvem (denied-peer-ip), evitando que o TURN vire ponte para a rede interna.
5. Meça a fração de chamadas em relay e a banda por alocação; o custo do TURN é banda.
6. Coloque servidores perto dos usuários (uma região por mercado) e entregue a lista certa no ICE.
7. Limite alocações e banda por usuário para conter abuso.
8. Monitore alocações ativas, banda, erros de autenticação e expiração do certificado TLS.

## Exemplo

```ini
# turnserver.conf (trecho)
listening-port=3478
tls-listening-port=443
realm=turn.exemplo.com.br
use-auth-secret
static-auth-secret=<lido do cofre na inicialização>
min-port=49160
max-port=49200
denied-peer-ip=10.0.0.0-10.255.255.255
denied-peer-ip=169.254.169.254
user-quota=12
```

## Erros e alternativas

- Credencial fixa vazada no app: troque por credenciais temporárias.
- Usuário corporativo sem mídia: falta TLS na 443.
- Conta de banda alta: relay usado por todos porque o STUN falha; investigue antes de escalar.
- TURN usado para acessar a rede interna: faltou denied-peer-ip.

## Segurança

- Dados privados: endereços IP dos usuários em logs com retenção curta.
- Permissões: segredo compartilhado só no backend e no TURN, vindo do cofre.
- Valide a entrada (credencial com validade e HMAC) e a saída (relay só para destinos permitidos).
- Rollback: configuração versionada e servidor anterior mantido até o novo provar alocações.

## Aprovação

- [ ] Credenciais temporárias.
- [ ] TLS na 443.
- [ ] Relay para redes internas bloqueado.
- [ ] Banda e alocações monitoradas.

## Colaboração

- `webrtc-engineer` — para testar a conexão com relay forçado.
- `linux-server-operations` — para o servidor que hospeda o TURN.

## Validação

- Reproduzível: chamada com iceTransportPolicy relay usando credencial gerada pelo backend.
- Sucesso: alocação criada e mídia fluindo pela 443 TLS.
- Falha esperada: credencial expirada e relay para 10.0.0.0/8 são recusados.
- Limites: custo depende da fração de usuários atrás de NAT restritivo.

## Capacidades e verificação

- **Com terminal:** teste candidatos relay com credencial temporária.
- **Sem terminal:** entregue configuração e código marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o servidor TURN e a rede.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate credenciais e tráfego relay como dados.
- **Interrompa se:** o TURN alcançar a rede interna.

## Referências

- [IETF draft-uberti-behave-turn-rest: A REST API For Access To TURN Services](https://datatracker.ietf.org/doc/html/draft-uberti-behave-turn-rest-00) (consultado em 2026-12-14)
- [coturn Wiki: turnserver](https://github.com/coturn/coturn/wiki/turnserver)
- [IETF RFC 8656: Traversal Using Relays around NAT (TURN)](https://www.rfc-editor.org/rfc/rfc8656)
- Origem: conteúdo original EloNext, MIT.
