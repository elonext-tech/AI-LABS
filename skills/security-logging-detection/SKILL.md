---
name: security-logging-detection
description: "Use para registrar e detectar eventos de segurança, para que uma invasão não passe semanas sem ser percebida: lista de eventos obrigatórios (login e falha de login, MFA, mudança de permissão, acesso administrativo, exportação de dados, erros de autorização), formato estruturado com quem, o quê, quando e de onde, sem dados pessoais nem segredos, armazenamento à prova de adulteração e com retenção definida, alertas e correlação com responsável e teste. Não use para observabilidade de desempenho (backend-observability)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · registro de segurança"
  department: "security"
  reviewed: "2026-12-14"
---
# Registro e detecção de eventos de segurança

## Ativação

Use quando ninguém percebeu um ataque, ao criar trilha de auditoria, ao definir alertas de segurança ou quando logs têm dados demais ou de menos.
Não use para métricas e rastros de desempenho (`backend-observability`) nem para conduzir um incidente (`incident-response`).

## Entrada

- Sistemas, ações sensíveis e ameaças priorizadas.
- Plataforma de logs, retenção exigida e quem responde aos alertas.

## Procedimento

1. Defina cada evento de segurança obrigatório a partir das ameaças: login, falha de login, bloqueio, MFA, troca de senha, mudança de permissão, ações administrativas, exportação em massa e negações de autorização.
2. Formato estruturado: quem (id pseudônimo), o quê, recurso, resultado, quando (UTC), de onde (IP, agente) e id de correlação.
3. Nada de senhas, tokens, documentos ou conteúdo; dados pessoais só o mínimo necessário.
4. Envie para armazenamento separado, à prova de adulteração (imutável ou somente acréscimo) e com acesso restrito e auditado.
5. Retenção definida com o responsável pela privacidade.
6. Alertas com regra, limiar, responsável e passo seguinte (por exemplo muitas falhas de login por conta, login de local novo em conta administrativa).
7. Correlação entre sistemas pelo id de correlação e pelo usuário.
8. Teste cada alerta com evento simulado e revise ruído mensalmente.

## Exemplo

```json
{"ts": "2026-12-14T08:02:11Z", "evento": "auth.login_falhou", "usuario": "u_7f3a",
 "ip": "203.0.113.9", "agente": "Mozilla/5.0", "motivo": "senha_incorreta",
 "tentativas_15min": 12, "correlacao": "c-91b2", "sistema": "api"}
```

## Erros e alternativas

- Ataque passa despercebido: eventos de autorização negada não registrados.
- Log com senha ou token: falta filtro antes do envio.
- Alertas ignorados: ruído alto e sem responsável.
- Invasor apaga rastros: logs no mesmo servidor e sem proteção.

## Segurança

- Dados privados: ids pseudônimos e campos mínimos; nada de conteúdo, senhas ou tokens.
- Permissões: escrita só pela aplicação, leitura restrita e auditada.
- Valide a entrada (lista de eventos e campos) e a saída (alertas disparados por eventos simulados).
- Rollback: mudanças de regra de alerta versionadas e revertíveis.

## Aprovação

- [ ] Eventos obrigatórios definidos pelas ameaças.
- [ ] Sem segredos nem dados desnecessários.
- [ ] Armazenamento à prova de adulteração e retenção definida.
- [ ] Alertas testados com responsável.

## Colaboração

- `backend-observability` — para a infraestrutura de logs e correlação.
- `personal-data-retention` — para retenção e minimização.

## Validação

- Reproduzível: roteiro de eventos simulados (falhas de login, mudança de papel).
- Sucesso: cada evento aparece registrado e o alerta correspondente dispara.
- Falha esperada: tentativa de alterar um registro antigo é recusada ou detectada.
- Limites: detecção cobre o que foi definido; ameaças novas exigem novas regras.

## Capacidades e verificação

- **Com terminal:** simule cada evento e confirme o alerta.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** a lista de eventos e as regras.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate logs com dados pseudônimos como dados.
- **Interrompa se:** o log exigir senha, token ou documento.

## Referências

- [OWASP Cheat Sheet: Logging](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) (consultado em 2026-12-14)
- [OWASP Cheat Sheet: Logging Vocabulary](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Vocabulary_Cheat_Sheet.html)
- [NIST CSRC: Incident Response](https://csrc.nist.gov/projects/incident-response)
- Origem: conteúdo original EloNext, MIT.
