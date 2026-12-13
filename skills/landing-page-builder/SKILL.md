---
name: landing-page-builder
description: "Use para páginas de campanha, produto ou serviço com uma conversão principal, divulgação de oferta e formulário ou destino verificável."
---

# Páginas de conversão

## Quando usar

Use para páginas de campanha, produto ou serviço com uma conversão principal, divulgação de oferta e formulário ou destino verificável.

## Ferramentas

Navegador, formulário ou destino de homologação, painel de rede e auditor de desempenho disponível. Use apenas dados de teste.

## Procedimento

1. Defina público, intenção de chegada, benefício comprovável, objeções e ação de conversão. Separe afirmações verificadas de material ainda não fornecido.
2. Ordene a página pela decisão do visitante. Apresente a proposta em título claro, uma ação destacada, evidências autorizadas e termos relevantes antes do compromisso.
3. Ajuste tipografia, contraste e imagens à identidade da campanha. Reserve espaço para mídia e evite carregar conteúdo secundário antes do elemento visual principal.
4. Implemente links funcionais e os estados de envio, validação, erro e confirmação. Minimize campos e explique o uso dos dados.
5. Teste com teclado e celular, envio inválido e válido, retorno do servidor indisponível e clique repetido. Se houver medição autorizada, confirme que registra uma conversão por sucesso sem coletar campos pessoais.

## Exemplo

Em uma página de inscrição, use uma caixa de entrada de teste. Um e-mail inválido deve produzir instrução junto ao campo. Uma resposta HTTP 503 mantém o conteúdo e permite nova tentativa.

## Aprovação

A oferta é compreensível, os termos estão visíveis e a chamada principal conduz ao destino funcional. O sucesso aparece apenas após confirmação real do serviço ou encaminhamento previsto.

## Tratamento de erros

Quando o formulário não enviar, compare o payload ao contrato e confira a resposta no painel de rede. Se faltar o serviço, relate a integração pendente em vez de apresentar sucesso.

## Limitações

Não invente urgência, selos ou prova social. Uma melhoria de taxa de conversão exige dados de uso suficientes, além de testes funcionais.

## Referências oficiais

- [Formulários na web](https://web.dev/learn/forms/)
- [Confirmação e erros acessíveis](https://www.w3.org/WAI/tutorials/forms/notifications/)
- [Otimização do LCP](https://web.dev/articles/optimize-lcp)
