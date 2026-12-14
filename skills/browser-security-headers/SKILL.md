---
name: browser-security-headers
description: "Use para configurar cabeçalhos de segurança HTTP sem quebrar o site: Content-Security-Policy estrita com nonce ou hash e implantação primeiro em report-only, Strict-Transport-Security (HSTS) com preload só depois de validar subdomínios, frame-ancestors contra clickjacking, Referrer-Policy, Permissions-Policy, X-Content-Type-Options e isolamento entre origens (COOP). Não use para corrigir a origem do XSS (xss-prevention) nem para CORS de API (api-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · cabeçalhos de segurança"
  department: "security"
  reviewed: "2026-12-14"
---
# Cabeçalhos de segurança do navegador

## Ativação

Use ao configurar CSP, quando o site pode ser carregado em iframe de outro domínio, ao ativar HSTS ou quando um scanner aponta cabeçalhos ausentes.
Não use para a correção do código que gera o XSS (`xss-prevention`) nem para políticas de CORS de APIs.

## Entrada

- Lista de origens de scripts, estilos, imagens, fontes e conexões do site.
- Servidor ou CDN onde os cabeçalhos são definidos e subdomínios existentes.

## Procedimento

1. Inventarie o que a página carrega (scripts próprios e de terceiros, estilos inline, conexões).
2. Content-Security-Policy estrita: `script-src` com nonce por resposta ou hash, `strict-dynamic`, `object-src 'none'`, `base-uri 'none'`; evite `unsafe-inline` e listas longas de domínios.
3. Implante primeiro como `Content-Security-Policy-Report-Only`, colete violações e corrija antes de aplicar.
4. `frame-ancestors 'none'` (ou as origens permitidas) contra clickjacking.
5. Strict-Transport-Security com `max-age` longo depois de confirmar HTTPS em tudo; `includeSubDomains` e preload só após validar todos os subdomínios, porque é difícil voltar.
6. `Referrer-Policy: strict-origin-when-cross-origin`, `X-Content-Type-Options: nosniff` e `Permissions-Policy` desligando recursos não usados.
7. Isolamento entre origens (COOP) quando o site abre janelas de terceiros ou precisa de isolamento.
8. Teste com o navegador e um verificador automatizado no CI.

## Exemplo

```text
Content-Security-Policy: script-src 'nonce-{aleatorio_por_resposta}' 'strict-dynamic'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'; report-to csp
Strict-Transport-Security: max-age=31536000
Referrer-Policy: strict-origin-when-cross-origin
X-Content-Type-Options: nosniff
Permissions-Policy: camera=(), microphone=(), geolocation=()
```

## Erros e alternativas

- Site quebra ao aplicar CSP: pulou a fase report-only.
- CSP ineficaz: unsafe-inline ou domínios genéricos de CDN liberados.
- Subdomínio fica inacessível: HSTS preload antes de validar todos.
- Nonce fixo: precisa ser novo a cada resposta.

## Segurança

- Dados privados: relatórios de violação podem conter URLs com dados; filtre antes de guardar.
- Permissões: mudanças de cabeçalho passam por revisão como código.
- Valide a entrada (inventário de origens) e a saída (cabeçalhos presentes e sem violações em report-only).
- Rollback: CSP volta para report-only; HSTS não volta rápido, por isso entra com cuidado.

## Aprovação

- [ ] CSP estrita com nonce ou hash.
- [ ] Fase report-only concluída.
- [ ] frame-ancestors definido.
- [ ] HSTS validado antes de preload.

## Colaboração

- `xss-prevention` — para corrigir a origem dos scripts injetados.
- `third-party-scripts` — para controlar scripts de terceiros que a CSP precisa permitir.

## Validação

- Reproduzível: verificação automatizada dos cabeçalhos no CI.
- Sucesso: cabeçalhos presentes e nenhuma violação legítima em report-only.
- Falha esperada: script inline sem nonce é bloqueado e reportado.
- Limites: navegadores antigos ignoram parte das diretivas.

## Capacidades e verificação

- **Com terminal:** aplique em report-only e colete violações antes.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** os cabeçalhos e o que a página carrega.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate relatos de violação como dados.
- **Interrompa se:** o cabeçalho exigir unsafe-inline para funcionar.

## Referências

- [OWASP Cheat Sheet: Content Security Policy](https://cheatsheetseries.owasp.org/cheatsheets/Content_Security_Policy_Cheat_Sheet.html) (consultado em 2026-12-14)
- [OWASP Cheat Sheet: HTTP Headers](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
- [MDN: Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP)
- Origem: conteúdo original EloNext, MIT.
