---
name: dependency-intelligence
description: "Use ao propor uma biblioteca, investigar alertas de dependências ou avaliar a troca de versão de um pacote específico."
---

# Avaliação de dependências

## Ferramentas

Manifestos, lockfiles, gerenciador já adotado, registro oficial, repositório do mantenedor e coordenadas exatas de pacote e versão.

## Procedimento

1. Identifique o requisito que falta e verifique se a plataforma atual já o satisfaz. Mapeie dependências diretas e transitivas, ambientes de produção e desenvolvimento.
2. Confirme nome e origem, integridade, licença na versão escolhida, mantenedores, data da versão estável, suporte ao runtime, scripts de instalação, avisos públicos e mudanças incompatíveis.
3. Meça o custo da alternativa no caminho crítico, no tamanho do pacote e na manutenção. Compare manter, atualizar pontualmente ou evitar a dependência.
4. Se a mudança estiver no escopo, use a versão e o gerenciador do projeto. Examine o lockfile, faça uma instalação reproduzível em local isolado e execute build e testes de consumidores.

## Exemplo

No npm, consulte `npm explain <pacote>` e `npm view <pacote>@<versão> license engines peerDependencies repository.url`. Substitua os campos entre sinais pelo identificador confirmado. Use o registro autorizado.

## Critérios de aprovação

A decisão inclui origem, licença, compatibilidade, riscos, custo, resultado dos testes aplicáveis e plano de reversão. O diff não contém atualizações sem relação com o pedido.

## Tratamento de erros

Se assinatura ou hash divergir, interrompa o uso do artefato e verifique a origem. Se houver conflito entre pares, escolha versões compatíveis sem forçar instalação.

## Limitações

Não envie a árvore privada a serviços externos sem autorização. Um registro sem alertas conhecidos não garante segurança. Evite correções automáticas indiscriminadas.

## Referências oficiais

- [npm explain](https://docs.npmjs.com/cli/commands/npm-explain/)
- [GitHub Advisory Database](https://github.com/advisories)
- [SPDX, licenças](https://spdx.org/licenses/)
