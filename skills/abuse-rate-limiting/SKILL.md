---
name: abuse-rate-limiting
description: "Use para conter abuso automatizado: limite de taxa de requisições por usuário ou conta, por IP e por recurso caro, credential stuffing e tentativas de senha (limites por conta e por origem, senhas vazadas, MFA), cadastro e envio em massa, resposta 429 com Retry-After, cotas por cliente de API, CAPTCHA ou desafio só sob suspeita e métricas de bloqueio. Não use para o desenho do login (authentication-security) nem para capacidade e escala (backend-performance)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · abuso e automação"
  department: "security"
  reviewed: "2026-12-14"
---
# Limites de taxa e defesa contra abuso

## Ativação

Use quando robôs testam senhas vazadas, quando o cadastro ou o envio de SMS é abusado, ao limitar requisições por usuário e IP ou ao definir cotas de API.
Não use para o fluxo de login e senhas (`authentication-security`) nem para escalar o servidor (`backend-performance`).

## Entrada

- Rotas sensíveis (login, cadastro, recuperação, SMS, busca, exportação) e custo de cada uma.
- Tráfego normal por rota e infraestrutura disponível (gateway, CDN, cache compartilhado).

## Procedimento

1. Liste as rotas com risco de abuso e o dano de cada uma (conta tomada, custo de SMS, raspagem de dados).
2. Defina o limite de taxa por várias chaves (bots usam muitos IPs): por conta, por IP ou faixa, por cliente de API e global; limite só por IP falha contra redes de robôs.
3. Login contra credential stuffing: limite por conta e por origem, recuse senhas vazadas conhecidas, ofereça MFA e não revele se a conta existe.
4. Implemente com contador compartilhado (janela deslizante ou balde de fichas) no gateway ou na aplicação.
5. Responda 429 com Retry-After; não gaste processamento caro antes de checar o limite.
6. Cotas por cliente de API documentadas, com cabeçalhos de uso.
7. CAPTCHA ou desafio só quando o risco aumenta, com alternativa acessível.
8. Registre bloqueios, acompanhe falsos positivos e ajuste com dados.

## Exemplo

```python
# limite por conta e por IP no login, antes de verificar a senha
def checar_limites(conta, ip):
    if contador.incrementar(f"login:conta:{conta}", janela=900) > 10:
        return Resposta(429, cabecalhos={"Retry-After": "900"})
    if contador.incrementar(f"login:ip:{ip}", janela=60) > 30:
        return Resposta(429, cabecalhos={"Retry-After": "60"})
    return None
```

## Erros e alternativas

- Robôs passam: limite só por IP e redes com muitos IPs.
- Usuários legítimos bloqueados: limite baixo atrás de NAT corporativo.
- Conta da vítima travada pelo atacante: bloqueio total em vez de atraso e desafio.
- Custo de SMS explode: envio sem limite por número e por conta.

## Segurança

- Dados privados: contadores guardam ids e IPs só pelo tempo da janela.
- Permissões: configuração de limites versionada e revisada.
- Valide a entrada (rotas e limites) e a saída (429 com Retry-After e métricas de bloqueio).
- Rollback: limites configuráveis sem nova versão; modo de observação antes de bloquear.

## Aprovação

- [ ] Rotas de risco mapeadas.
- [ ] Limites por várias chaves.
- [ ] 429 com Retry-After antes do trabalho caro.
- [ ] Métricas de bloqueio e falsos positivos.

## Colaboração

- `authentication-security` — para senhas, MFA e mensagens de login.
- `backend-observability` — para métricas e alertas de bloqueio.

## Validação

- Reproduzível: teste de carga que excede o limite por conta e por IP.
- Sucesso: excesso recebe 429 e o tráfego normal passa.
- Falha esperada: 11ª tentativa na mesma conta em 15 minutos é recusada.
- Limites: atacantes distribuídos exigem sinais além de contagem.

## Capacidades e verificação

- **Com terminal:** dispare rajadas num ambiente de teste e confira o 429.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** as rotas de risco e os limites.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate IPs e contas bloqueadas como dados.
- **Interrompa se:** o bloqueio travar a conta da vítima em vez de atrasar.

## Referências

- [OWASP Cheat Sheet: Bot Management and Anti-Automation](https://cheatsheetseries.owasp.org/cheatsheets/Bot_Management_and_Anti-Automation_Cheat_Sheet.html) (consultado em 2026-12-14)
- [OWASP Cheat Sheet: Business Logic Security](https://cheatsheetseries.owasp.org/cheatsheets/Business_Logic_Security_Cheat_Sheet.html)
- [RFC 6585: Additional HTTP Status Codes (429)](https://www.rfc-editor.org/rfc/rfc6585)
- Origem: conteúdo original EloNext, MIT.
