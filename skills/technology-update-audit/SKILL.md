---
name: technology-update-audit
description: "Use quando houver pedido de atualização tecnológica ou quando uma decisão depender de versões, suporte, vulnerabilidades, preços ou plugins atuais."
---

# Atualização tecnológica sob demanda

## Ferramentas

Relógio UTC, gerenciador do projeto, documentação do mantenedor, notas de versão, catálogo oficial de integrações e base de avisos de segurança.

## Procedimento

1. Abra uma nova entrada datada no relatório da tarefa. Registre a data UTC com `date -u +%F`, escopo, sistema, arquitetura, versões instaladas e versões fixadas. Localize a última verificação anterior se existir.
2. Consulte a documentação oficial e o registro mantido pelo fornecedor. Diferencie versão estável, prévia, LTS e fim de suporte. Registre URL, data de acesso, data de publicação e versão para cada afirmação material.
3. Compare licenças, mudanças incompatíveis, suporte do runtime, avisos de segurança aplicáveis à versão exata, impacto em desempenho e manutenção. Consulte preços, cotas e dependências transitivas antes de propor serviços externos.
4. Verifique novas técnicas e integrações no catálogo atual, inclusive plugins, skills e servidores MCP. Confirme autoria, distribuição, permissões, autenticação, dados transmitidos e possibilidade de ativação sob demanda.
5. Classifique cada opção em manter, experimentar em isolamento, migrar ou adiar. Justifique o ganho e descreva validação e reversão. Não instale plugins desconhecidos nem atualize produção automaticamente.
6. Finalize com a data da última consulta efetiva por fonte, resultado, pendências e evento que justifica nova pesquisa. Se o projeto não possuir um registro autorizado, entregue a entrada no relatório final.

## Exemplo

Para um projeto Node, compare `node --version` com o calendário oficial de suporte e o campo engines. Para Codex, consulte `codex --version` e `codex --help` antes de assumir que um subcomando está disponível.

## Critérios de aprovação

Cada recomendação tem fonte verificável, data, compatibilidade demonstrada ou pendente, risco, custo e teste previsto. O registro distingue dados consultados de projeções.

## Tratamento de erros

Se uma fonte estiver inacessível, preserve a data da última consulta bem-sucedida e registre a nova tentativa como pendente. Resolva conflitos de versão pelo canal e pela plataforma corretos.

## Limitações

Auditoria por invocação não cria monitoramento contínuo. Não alegue atualidade de preços, versões ou segurança sem consultar as fontes correspondentes.

## Referências oficiais

- [OpenAI Codex](https://developers.openai.com/codex/)
- [Node.js, calendário de versões](https://nodejs.org/en/about/previous-releases)
- [GitHub Advisory Database](https://github.com/advisories)
- [MDN, compatibilidade](https://github.com/mdn/browser-compat-data)
