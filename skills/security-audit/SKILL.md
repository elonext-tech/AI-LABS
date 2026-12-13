---
name: security-audit
description: "Use para revisar proteções de dados, autorização, autenticação e configurações durante desenvolvimento ou revisão de uma mudança."
---

# Revisão defensiva de segurança

> Escopo: revisão defensiva durante o desenvolvimento (autorização, autenticação, dados pessoais, configuração). Para revisar só o diff de uma entrega e seus workflows, use `security-auditor`.
>
> Scope: defensive review during development (authorization, authentication, personal data, configuration). To review only a delivery diff and its workflows, use `security-auditor`.

## Ferramentas

Código local autorizado, testes de políticas, analisador estático já configurado e dados sintéticos. Preserve o sigilo de qualquer evidência.

## Procedimento

1. Mapeie entradas, dados pessoais, papéis e operações sensíveis. Para cada fronteira de confiança, identifique o componente que valida a ação e registre quem deve ter acesso.
2. Verifique validação no servidor, separação entre contas, menor privilégio e término de sessão. Para formulários autenticados por cookies, confira SameSite e proteção CSRF.
3. Confirme consultas parametrizadas, codificação adequada ao contexto contra XSS, hashes apropriados para senhas, proteção de segredos, políticas de retenção e minimização dos logs.
4. Revise avisos das dependências. Em testes locais isolados, compare operações permitidas e negadas. Registre impacto, evidência redigida, correção e teste de regressão.

## Exemplo

Um teste unitário do serviço passa um usuário comum à operação administrativa com armazenamento em memória. Verifique a recusa e que nenhuma gravação ocorreu. Repita com o papel autorizado.

## Critérios de aprovação

Os controles afetados têm casos positivos e negativos. Nenhum segredo aparece no relatório. Toda lacuna relevante registra risco residual e responsável ou próximo passo.

## Tratamento de erros

Se encontrar material sensível, interrompa sua reprodução e identifique apenas o local e tipo. Oriente a rotação pelo canal seguro. Verifique alertas estáticos antes de classificá-los.

## Limitações

Mantenha o trabalho na revisão defensiva autorizada. Não faça sondagens ofensivas, testes em terceiros ou operações com contas reais. O resultado cobre apenas o escopo analisado.

## Referências oficiais

- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
