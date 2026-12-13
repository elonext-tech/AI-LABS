---
name: authentication-security
description: Use para implementar ou revisar login, OAuth, cookies, sessões, recuperação de conta e permissões por recurso em código próprio.
---

# Autenticação e autorização

Ferramentas — bibliotecas oficiais do provedor, testes locais de integração, perfis descartáveis do navegador e armazenamento de segredos do ambiente.

1. Modele o ciclo de vida da sessão e as fronteiras de confiança. Liste quais campos vêm do token verificado e quais vêm do formulário. Defina acesso mínimo por papel e recurso, negando por padrão.
2. Verifique no servidor emissor, público, assinatura, expiração e identidade com o SDK oficial. Para OAuth, revise redirecionamentos exatos, PKCE e state conforme o fluxo, além de nonce quando aplicável. Nunca inclua segredo de cliente em aplicativo público.
3. Para sessões em cookie, examine Secure, HttpOnly, SameSite, proteção CSRF, troca de identificador após login e invalidação ao sair. Preserve políticas mais restritivas existentes.
4. Em uma base sintética, teste sessão válida, expirada, revogada e conta sem autorização. Exemplo — quem pode editar seu perfil não pode alterar o papel administrativo. Verifique o estado persistido depois de uma recusa.

**Aprovação.** Ações privilegiadas dependem de verificação no servidor. As negativas não modificam dados e logs omitem tokens e dados pessoais. Registre casos por papel.

**Falhas e limites.** Se a integração externa estiver indisponível, teste o adaptador isolado e marque a identidade externa como pendente. Não solicite credenciais em chat nem reduza a proteção para passar testes.

[OAuth Security BCP](https://www.rfc-editor.org/rfc/rfc9700) · [Sessões](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html) · [Autorização](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html)
