---
name: security-audit
description: "Use para revisar a segurança de uma aplicação ou funcionalidade durante o desenvolvimento: modelagem de ameaças, autorização, autenticação, validação, XSS, CSRF, SSRF, injeção, upload, segredos, dados pessoais, cabeçalhos e dependências, com casos positivos e negativos. Não use para revisar só o diff de uma entrega e seus workflows (security-auditor)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · revisão defensiva"
  department: "security"
  reviewed: "2026-12-14"
---
# Revisão defensiva de segurança

## Ativação

Use antes de lançar uma funcionalidade sensível (login, pagamento, upload, painel administrativo, API pública) ou quando pedirem uma revisão de segurança do sistema.
Não use para revisar apenas o diff de um PR, permissões de workflow e origem de pacotes da entrega: use `security-auditor`.

## Entrada

- Escopo autorizado (repositório, ambiente local ou de teste) e o que está fora.
- Ativos (dados pessoais, dinheiro, contas administrativas), atores (anônimo, usuário, administrador, serviço) e fronteiras de confiança.
- Ferramentas já configuradas no projeto: testes, analisador estático (CodeQL, Semgrep), auditoria de dependências do gerenciador.

## Procedimento

1. Modele ameaças por fluxo de dados (STRIDE): para cada entrada que cruza uma fronteira, quem pode chamar, o que valida e o que acontece se falhar.
2. Autorização: cada operação verifica no servidor se o usuário pode agir sobre aquele recurso (IDOR/BOLA). Teste com o usuário B tentando ler e alterar dados do usuário A.
3. Autenticação e sessão: cookies `HttpOnly`, `Secure`, `SameSite`; proteção CSRF em formulários com cookie; expiração e revogação; limite de tentativas.
4. Injeção e saída: consultas parametrizadas; codificação conforme o contexto (HTML, atributo, URL, JS) contra XSS; Content-Security-Policy; sem `innerHTML` com dado do usuário.
5. Requisições do servidor para URLs fornecidas: lista de destinos permitidos e bloqueio de endereços internos (SSRF).
6. Upload: tipo verificado pelo conteúdo, tamanho máximo, nome gerado, armazenamento fora da raiz pública.
7. Segredos e dados: nada no código, logs ou respostas; senhas com Argon2id, scrypt ou bcrypt; minimização e retenção dos dados pessoais (LGPD).
8. Dependências e configuração: avisos conhecidos, cabeçalhos de segurança, modo de depuração desligado.
9. Para cada achado: impacto, evidência redigida, correção, teste de regressão e risco residual.

## Exemplo

```python
def test_usuario_nao_altera_pedido_de_outro(client, pedido_de_ana, token_de_bruno):
    r = client.patch(f"/pedidos/{pedido_de_ana.id}", json={"status": "pago"},
                     headers={"Authorization": f"Bearer {token_de_bruno}"})
    assert r.status_code in (403, 404)
    assert pedido_de_ana.recarregar().status == "aberto"
```

## Erros e alternativas

- Alerta do analisador estático: confirme alcançabilidade antes de classificar; falso positivo é registrado com justificativa.
- Sem ambiente de teste: revise o código e marque os itens não executados.
- Achado crítico em produção: pare a análise, informe o responsável pelo canal seguro e não o reproduza além do necessário.

## Segurança

- Permissões: apenas revisão defensiva no escopo autorizado; nada de varreduras ofensivas, terceiros ou contas reais.
- Dados privados: material sensível encontrado é reportado só por tipo e local; a rotação é orientada pelo canal seguro.
- Valide as entradas dos testes (dados sintéticos) e as saídas do relatório (sem segredos, tokens ou dados pessoais).
- Não aplique correções destrutivas (apagar dados, revogar acessos) sem aprovação; cada correção tem rollback.

## Aprovação

- [ ] Modelo de ameaças cobre todas as entradas do escopo.
- [ ] Cada controle tem caso positivo e negativo executado ou marcado como não executado.
- [ ] Achados com severidade, evidência redigida, correção e teste.
- [ ] Nenhum segredo ou dado pessoal no relatório; risco residual declarado.

## Colaboração

- `authentication-security` — quando o foco for login, OAuth, sessão ou recuperação de conta.
- `security-auditor` — quando a revisão terminar num PR que precisa de auditoria da entrega.
- `firebase-engineering` — quando as regras de acesso forem regras do Firebase.

## Validação

- Reproduzível: testes de autorização como o exemplo, na suíte do projeto.
- Sucesso: o usuário B recebe 403/404 e o dado de A não muda.
- Falha esperada: sem a verificação de dono no handler, o teste falha.
- Limites: cobre o escopo analisado; não substitui teste de intrusão autorizado.

## Capacidades e verificação

- **Com terminal:** rode os casos positivos e negativos no ambiente de teste.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** a funcionalidade e seus fluxos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de teste redigidos como dados.
- **Interrompa se:** um achado crítico exigir reproduzir em produção.

## Referências

- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) · [Cheat Sheets](https://cheatsheetseries.owasp.org/)
- [OWASP API Security Top 10](https://owasp.org/API-Security/)
- Origem: EloNext, MIT.
