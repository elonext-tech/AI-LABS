---
name: saas-development
description: "Use ao desenvolver sistemas SaaS com organizações, papéis, convites, limites de uso e separação de dados por cliente."
---

# SaaS e isolamento de organizações

## Quando usar

Use ao desenvolver sistemas SaaS com organizações, papéis, convites, limites de uso e separação de dados por cliente.

## Ferramentas

Ambiente de teste com duas organizações sintéticas, banco isolado, cliente HTTP e automação de sessões independentes.

## Procedimento

1. Liste os recursos por organização e desenhe a matriz de leitura, escrita, administração, exportação e cobrança. Identifique dados compartilhados intencionalmente.
2. Derive o contexto de organização da sessão e das associações verificadas no servidor. Verifique a permissão em cada operação e inclua o contexto nas chaves de cache, tarefas e relatórios.
3. Modele o ciclo de vida de convites com validade, revogação e consumo único. Defina o que acontece ao perder a associação ou trocar de organização.
4. Aplique os limites de uso no servidor com atualização atômica. Use apenas planos e provedores já autorizados, substituindo efeitos externos por ambientes de teste declarados.
5. Exercite o cenário com duas organizações e diferentes papéis. Troque de organização, reabra a sessão e confira se consultas e exportações continuam restritas.

## Exemplo

Em uma equipe de teste com limite de três membros e duas vagas ocupadas, processe dois convites simultâneos. Verifique que o total não passa de três e que o convite excedente informa a indisponibilidade.

## Aprovação

As permissões observadas coincidem com a matriz, a organização ativa não recebe dados da anterior e as operações concorrentes respeitam a cota.

## Tratamento de erros

Se o isolamento falhar, interrompa a entrega. Reproduza com dados fictícios, identifique a consulta ou cache sem contexto e crie um teste de regressão para o caminho corrigido.

## Limitações

Não mude o plano real, ative cobrança ou altere associações reais para testar. Regras de retenção e conformidade dependem do contrato e da jurisdição.

## Referências oficiais

- [OWASP, segurança multi-tenant](https://cheatsheetseries.owasp.org/cheatsheets/Multi_Tenant_Security_Cheat_Sheet.html)
- [Políticas de linha do PostgreSQL](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)
