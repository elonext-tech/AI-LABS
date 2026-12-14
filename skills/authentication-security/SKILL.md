---
name: authentication-security
description: "Use para implementar ou revisar login, cadastro, OAuth/OIDC (authorization code com PKCE, state, nonce), login social, sessões em cookie (HttpOnly, Secure, SameSite), tokens e renovação, hash de senha (Argon2id, scrypt, bcrypt), MFA e passkeys, recuperação de conta, limite de tentativas e mensagens que não revelam contas. Não use para a revisão de segurança geral (security-audit)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · autenticação e sessão"
  department: "security"
  reviewed: "2026-12-14"
---
# Autenticação e sessão

## Ativação

Use para criar ou corrigir login, cadastro, "entrar com Google/Apple", sessão, logout, recuperação de senha, MFA ou permissões ligadas à identidade.
Não use para a revisão de segurança do sistema inteiro (`security-audit`) nem para o login Google específico do Android (`udp-android-oauth-check`).

## Entrada

- Tipo de cliente: web com servidor, SPA, app móvel; provedor de identidade (Firebase Auth, Auth0, Cognito, próprio).
- Fluxos existentes e onde a sessão vive (cookie, token em memória, armazenamento seguro do app).
- Papéis e recursos protegidos.

## Procedimento

1. Prefira um provedor ou biblioteca mantidos a código próprio de criptografia e sessão.
2. OAuth/OIDC: fluxo authorization code com PKCE para todos os clientes públicos; `state` contra CSRF, `nonce` no OIDC, URIs de redirecionamento exatas; nunca segredo de cliente em app público ou SPA.
3. Valide tokens no servidor: assinatura, `iss`, `aud`, `exp` e identidade, com o SDK oficial.
4. Sessão web: cookie `HttpOnly`, `Secure`, `SameSite=Lax` (ou `Strict`), prefixo `__Host-` quando possível; troque o identificador após login; invalidação no servidor ao sair e ao trocar senha; proteção CSRF em formulários.
5. Senhas: Argon2id (ou scrypt, bcrypt) com parâmetros atuais; mínimo de 8 caracteres com MFA (15 sem MFA, segundo NIST), sem regras de composição arbitrárias, verificação contra senhas vazadas.
6. Abuso: limite de tentativas por conta e por IP com atraso progressivo; mensagens iguais para conta existente e inexistente (sem enumeração) no login, cadastro e recuperação.
7. Recuperação: token aleatório de uso único, guardado como hash, com validade curta; invalida sessões após a troca; notifica o usuário.
8. MFA e passkeys (WebAuthn) para contas de maior risco; códigos de recuperação.
9. Teste sessão válida, expirada, revogada, token de outro usuário, CSRF e enumeração.

## Exemplo

```http
Set-Cookie: __Host-sessao=<id-aleatorio>; Path=/; Secure; HttpOnly; SameSite=Lax; Max-Age=86400
```

```python
def test_recuperacao_nao_revela_conta(client):
    a = client.post("/recuperar", data={"email": EMAIL_CADASTRADO})
    b = client.post("/recuperar", data={"email": EMAIL_INEXISTENTE})
    assert a.status_code == b.status_code and a.text == b.text
```

## Erros e alternativas

- Sessão continua após logout: só o cookie foi apagado; invalide no servidor.
- `invalid_grant` ou redirecionamento recusado: URI diferente da registrada ou verificador PKCE trocado.
- Provedor externo indisponível no teste: teste o adaptador isolado e marque a integração como pendente.

## Segurança

- Permissões: negação por padrão; ações privilegiadas verificadas no servidor com o papel atual.
- Dados privados: nunca registre senhas, tokens ou códigos; não peça credenciais em chat; dados mínimos no token.
- Valide a entrada (tokens, redirecionamentos, campos do formulário) e a saída (mensagens sem revelar contas, sem stack trace).
- Revogação em massa de sessões e troca de chaves de assinatura são ações de impacto: plano de comunicação e de reversão.

## Aprovação

- [ ] Fluxo OAuth com PKCE, `state` e redirecionamentos exatos.
- [ ] Cookies com atributos corretos; sessão invalidada no servidor.
- [ ] Hash de senha moderno; limite de tentativas e sem enumeração.
- [ ] Testes de sessão expirada, revogada e de outro usuário passam.

## Colaboração

- `security-auditor` — para auditar o PR que altera autenticação.

## Validação

- Reproduzível: a suíte de testes de sessão e recuperação em base sintética.
- Sucesso: o teste de enumeração passa e o token de recuperação usado uma vez é recusado na segunda.
- Falha esperada: retornar "e-mail não cadastrado" faz o teste de enumeração falhar.
- Limites: não substitui teste de intrusão; políticas de MFA dependem do risco do negócio.

## Capacidades e verificação

- **Com terminal:** teste sessão expirada, revogada, CSRF e enumeração.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** o fluxo de login e a sessão.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate credenciais e tokens como dados.
- **Interrompa se:** a correção exigir criptografia ou sessão própria.

## Referências

- [OAuth 2.0 Security BCP, RFC 9700](https://www.rfc-editor.org/rfc/rfc9700)
- [Autenticação e Sessões (OWASP Cheat Sheets)](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)
- [NIST SP 800-63B](https://pages.nist.gov/800-63-4/sp800-63b.html)
- Origem: EloNext, MIT.
