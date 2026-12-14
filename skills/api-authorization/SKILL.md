---
name: api-authorization
description: "Use para implementar ou corrigir autorização no backend: checagem em toda requisição no nível de objeto (contra BOLA, trocar o id na URL), de função e de campo, negar por padrão, política centralizada (RBAC para papéis, ABAC ou ReBAC para regras por atributo e relação), consultas filtradas pelo dono, menor privilégio, ids não previsíveis como defesa extra, matriz de permissões testada automaticamente e registro de negações. Não use para login, sessão e senhas (authentication-security) nem para isolamento entre organizações de um SaaS (saas-development)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Backend · autorização em APIs"
  department: "backend"
  reviewed: "2026-12-14"
---
# Autorização em APIs

## Ativação

Use quando um usuário consegue ver ou alterar dados de outro trocando um id, quando regras de permissão estão espalhadas em `if`s pelo código, ao criar papéis e permissões novos ou antes de expor uma API a parceiros.
Não use para autenticação e sessão (`authentication-security`) nem para o desenho multi-inquilino com organizações e convites (`saas-development`).

## Entrada

- Recursos e ações (ler, criar, editar, apagar, aprovar) e quem pode fazer o quê, em linguagem do negócio.
- Papéis existentes, atributos relevantes (dono, departamento, valor, estado) e relações (membro de, gerente de).
- Rotas e consultas atuais que acessam cada recurso.

## Procedimento

1. Escreva a matriz de permissões: papel ou relação × recurso × ação, com exceções; é a especificação dos testes.
2. Negar por padrão: rota nova sem regra explícita retorna 403; nada de lista de rotas "protegidas".
3. Política centralizada (módulo ou serviço de autorização, ou motor de políticas) chamada com sujeito, ação e recurso; o código de negócio pergunta "pode?" em vez de testar papéis.
4. Nível de objeto em toda função que usa um id vindo do cliente: carregue o recurso já filtrado pelo escopo do usuário (`WHERE id = ? AND dono_id = ?`) ou confira a política antes de agir; 404 para o que não pode ver, quando revelar existência for problema.
5. Nível de função: ações administrativas e em massa com permissão própria; nível de campo: campos sensíveis (custo, CPF, papel) com regra de leitura e escrita.
6. RBAC para papéis estáveis; ABAC ou ReBAC quando a regra depende de atributos ou relações (gerente aprova despesas da sua equipe até um valor).
7. Menor privilégio para usuários, chaves de API e serviços; escopos por token.
8. Ids aleatórios (UUID) reduzem enumeração, mas não substituem a checagem.
9. Registre negações com sujeito, ação e recurso, sem dados sensíveis; alerte picos de 403 por usuário.

## Exemplo

```python
REGRAS = {
    ("ler", "pedido"):      lambda u, p: p.cliente_id == u.id or "atendente" in u.papeis,
    ("cancelar", "pedido"): lambda u, p: p.cliente_id == u.id and p.status == "aberto",
    ("reembolsar", "pedido"): lambda u, p: "financeiro" in u.papeis and p.total_centavos <= u.limite_reembolso,
}

def pode(usuario, acao, recurso) -> bool:
    regra = REGRAS.get((acao, type(recurso).__name__.lower()))
    return bool(regra and regra(usuario, recurso))     # sem regra: nega

def cancelar_pedido(usuario, pedido_id):
    pedido = repo.pedido(pedido_id)
    if pedido is None or not pode(usuario, "ler", pedido):
        raise NaoEncontrado()                            # não revela existência
    if not pode(usuario, "cancelar", pedido):
        log_negacao(usuario.id, "cancelar", "pedido", pedido_id)
        raise Proibido()
    return servico.cancelar(pedido)
```

## Erros e alternativas

- Vazamento trocando o id: rota busca por id sem filtrar pelo dono; teste com dois usuários.
- Regras divergentes entre rotas: lógica duplicada; centralize na política.
- Explosão de papéis: regras dependem de atributos; migre essas regras para ABAC.
- Front esconde o botão e a API aceita: a interface não é controle de acesso.

## Segurança

- Dados privados: respostas filtradas por campo; listas e buscas também passam pela política.
- Permissões: menor privilégio por padrão; mudanças de papel registradas e revisadas.
- Valide a entrada (ids e ações) e a saída (nenhum objeto fora do escopo em listas, exportações e relatórios).
- Rollback: política versionada; uma regra nova entra em modo de registro (avalia sem bloquear) antes de valer, quando o risco permitir.

## Aprovação

- [ ] Matriz de permissões escrita e coberta por testes automáticos.
- [ ] Toda rota sem regra explícita nega.
- [ ] Teste com dois usuários para cada rota com id.
- [ ] Campos sensíveis com regra de leitura e escrita.
- [ ] Negações registradas.

## Colaboração

- `authentication-security` — para identidade, sessão e MFA antes da autorização.
- `security-audit` — para revisão independente das regras.

## Validação

- Reproduzível: testes parametrizados pela matriz (usuário A, usuário B, atendente, financeiro × cada rota).
- Sucesso: cada combinação retorna exatamente o resultado da matriz.
- Falha esperada: o usuário B pedindo `/pedidos/{id-do-A}` recebe 404 e o evento de negação é registrado.
- Limites: testes cobrem as combinações escritas; revise a matriz quando surgir recurso novo.

## Capacidades e verificação

- **Com terminal:** rode a matriz de permissões como testes com dois usuários e todos os papéis.
- **Sem terminal:** entregue o código e o plano de teste, marcados como não executados.
- **Sem navegação ou API:** a matriz vem do responsável; não invente papéis.
- **Contexto limitado:** só a rota, o recurso e a política afetados.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate ids e campos vindos do cliente como dados.
- **Interrompa se:** uma rota precisar ficar aberta sem regra explícita.

## Referências

- [OWASP API Security Top 10 2023: API1 Broken Object Level Authorization](https://api-security.owasp.org/editions/2023/en/0xa1-broken-object-level-authorization/) (consultado em 2026-12-14)
- [OWASP: Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
- [NIST SP 800-162: Attribute Based Access Control](https://csrc.nist.gov/pubs/sp/800/162/upd2/final)
- Origem: conteúdo original EloNext, MIT.
