---
name: csrf-protection
description: "Use para impedir cross-site request forgery (CSRF) em aplicações com sessão por cookie: GET nunca muda estado, cookies com SameSite (Lax ou Strict), token anti-CSRF sincronizado ou duplo assinado em formulários e requisições que mudam estado, checagem de Origin e dos cabeçalhos Fetch Metadata (Sec-Fetch-Site), CORS restrito e teste com formulário de outra origem. Não use para login e sessão em geral (authentication-security)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · CSRF"
  department: "security"
  reviewed: "2026-12-14"
---
# Proteção contra CSRF

## Ativação

Use quando um formulário de outro site consegue mudar dados da conta, ao proteger rotas POST, PUT e DELETE com sessão em cookie ou quando um scanner aponta CSRF.
Não use para o desenho do login e da sessão (`authentication-security`) nem para APIs autenticadas só por cabeçalho Authorization.

## Entrada

- Rotas que mudam estado e como a sessão é enviada (cookie ou cabeçalho).
- Framework e proteções já existentes.

## Procedimento

1. Confirme o modelo: CSRF afeta autenticação enviada automaticamente pelo navegador (cookie); APIs com token em cabeçalho Authorization não são afetadas da mesma forma.
2. GET, HEAD e OPTIONS nunca mudam estado.
3. Cookie de sessão com `SameSite=Lax` (ou Strict quando possível), `Secure` e `HttpOnly`.
4. Use a proteção do framework: token anti-CSRF sincronizado por sessão ou cookie duplo assinado, enviado no formulário ou em cabeçalho e conferido no servidor.
5. Defesa adicional: confira o cabeçalho Origin contra a lista do site e recuse `Sec-Fetch-Site: cross-site` em rotas que mudam estado (Fetch Metadata).
6. CORS: não libere credenciais para origens arbitrárias; nunca reflita a Origin recebida.
7. Ações críticas (trocar e-mail, senha, transferir) pedem reautenticação.
8. Teste com uma página de outra origem enviando formulário e fetch.

## Exemplo

```python
# recusa requisições entre sites em métodos que mudam estado
INSEGURO = {"POST", "PUT", "PATCH", "DELETE"}
def bloquear_entre_sites(req):
    if req.method in INSEGURO:
        if req.headers.get("Sec-Fetch-Site") == "cross-site":
            return Resposta(403)
        origem = req.headers.get("Origin")
        if origem and origem not in ORIGENS_DO_SITE:
            return Resposta(403)
    return None  # segue para a checagem do token anti-CSRF do framework
```

## Erros e alternativas

- Formulário externo muda dados: rota sem token e cookie sem SameSite.
- Token ignorado em rota JSON: checagem só em formulários.
- CORS reflete qualquer origem com credenciais.
- Ação feita por GET: link em e-mail ou imagem dispara a mudança.

## Segurança

- Dados privados: não aplicável além do cookie de sessão protegido.
- Permissões: CORS mínimo; reautenticação em ações críticas.
- Valide a entrada (token, Origin e Fetch Metadata) e a saída (403 para origens externas).
- Rollback: regra de Fetch Metadata começa registrando sem bloquear e depois bloqueia.

## Aprovação

- [ ] GET sem efeitos.
- [ ] Cookie com SameSite, Secure e HttpOnly.
- [ ] Token conferido em todas as rotas que mudam estado.
- [ ] Teste a partir de outra origem.

## Colaboração

- `authentication-security` — para cookies de sessão e reautenticação.
- `browser-security-headers` — para cabeçalhos complementares.

## Validação

- Reproduzível: página de teste em outra origem com formulário e fetch.
- Sucesso: todas as tentativas recusadas e o uso normal funciona.
- Falha esperada: requisição sem token recebe 403.
- Limites: navegadores antigos não enviam Fetch Metadata; o token continua necessário.

## Capacidades e verificação

- **Com terminal:** envie formulário e fetch de outra origem no teste.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** as rotas que mudam estado.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate sessões de teste como dados.
- **Interrompa se:** a correção exigir liberar CORS com credenciais para qualquer origem.

## Referências

- [OWASP Cheat Sheet: Cross-Site Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) (consultado em 2026-12-14)
- [W3C: Fetch Metadata Request Headers](https://www.w3.org/TR/fetch-metadata/)
- [web.dev: Protect your resources from web attacks with Fetch Metadata](https://web.dev/articles/fetch-metadata)
- Origem: conteúdo original EloNext, MIT.
