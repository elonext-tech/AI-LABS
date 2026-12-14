---
name: xss-prevention
description: "Use para impedir cross-site scripting (XSS): codificação de saída pelo contexto (HTML, atributo, JavaScript, URL, CSS), confiar no escape automático do framework e auditar as saídas que o desligam (innerHTML, dangerouslySetInnerHTML, v-html), textContent em vez de innerHTML, sanitização com biblioteca mantida quando HTML do usuário é necessário, Trusted Types para XSS no DOM e testes com cargas maliciosas. Não use para cabeçalhos CSP (browser-security-headers)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · XSS"
  department: "security"
  reviewed: "2026-12-14"
---
# Prevenção de XSS

## Ativação

Use quando conteúdo do usuário aparece na página, quando há innerHTML ou equivalente, quando um comentário executa script ou um scanner aponta XSS.
Não use para configurar CSP (`browser-security-headers`) nem para validar formato de entrada (`input-validation`).

## Entrada

- Pontos onde dados do usuário ou de terceiros são exibidos (servidor e cliente).
- Framework e biblioteca de templates usados.

## Procedimento

1. Mapeie as saídas de dados não confiáveis e o contexto de cada uma: corpo HTML, atributo, JavaScript, URL ou CSS.
2. Aplique codificação de saída (output encoding) do contexto; a validação de entrada ajuda, mas não substitui.
3. Use o escape automático do framework e liste as saídas que o desligam: innerHTML, dangerouslySetInnerHTML, v-html, `|safe`; cada uma precisa de justificativa.
4. No cliente, use textContent ou criação de elementos em vez de innerHTML para texto.
5. Quando o usuário precisa enviar HTML (editor rico), sanitize com biblioteca mantida e lista de permitidos, no servidor ou antes de inserir.
6. URLs vindas do usuário: aceite só http e https antes de usar em href ou src.
7. Ative Trusted Types para impedir atribuições perigosas no DOM e encontrar o que falta corrigir.
8. Teste com cargas maliciosas em cada contexto e mantenha os testes.

## Exemplo

```javascript
// texto do usuário vira texto, nunca HTML
item.textContent = comentario.texto;

// HTML rico só depois de sanitizar com lista de permitidos
const limpo = DOMPurify.sanitize(comentario.html, { ALLOWED_TAGS: ['b', 'i', 'a', 'p'] });
editor.innerHTML = limpo;
```

## Erros e alternativas

- XSS mesmo com escape: dado inserido em atributo ou JavaScript com o escape de HTML.
- Sanitização contornada: expressão regular caseira em vez de biblioteca.
- Link malicioso: href aceita esquemas além de http e https.
- Volta do problema: nova saída sem escape passou sem teste.

## Segurança

- Dados privados: cargas de teste sem dados reais.
- Permissões: HTML enviado por usuários tratado como não confiável sempre.
- Valide a entrada (saídas mapeadas) e a saída (cargas maliciosas exibidas como texto).
- Rollback: correções por saída, com teste; Trusted Types pode começar em modo de relatório.

## Aprovação

- [ ] Saídas mapeadas com contexto.
- [ ] Escape automático e exceções justificadas.
- [ ] Sanitização com biblioteca quando há HTML.
- [ ] Testes com cargas maliciosas.

## Colaboração

- `security-audit` — para a revisão geral da aplicação.
- `third-party-scripts` — quando o script injetado vier de terceiros.

## Validação

- Reproduzível: suíte de cargas por contexto executada no CI.
- Sucesso: nenhuma carga executa e todas aparecem como texto.
- Falha esperada: atribuição a innerHTML sem política é bloqueada pelo Trusted Types.
- Limites: bibliotecas de terceiros podem inserir HTML fora do controle.

## Capacidades e verificação

- **Com terminal:** rode cargas maliciosas em cada contexto de saída.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** as saídas e seus contextos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate conteúdo enviado por usuários como dados.
- **Interrompa se:** a solução depender de regex caseira.

## Referências

- [OWASP Cheat Sheet: Cross Site Scripting Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html) (consultado em 2026-12-14)
- [OWASP Cheat Sheet: DOM based XSS Prevention](https://cheatsheetseries.owasp.org/cheatsheets/DOM_based_XSS_Prevention_Cheat_Sheet.html)
- [MDN: Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)
- Origem: conteúdo original EloNext, MIT.
