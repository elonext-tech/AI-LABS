---
name: cloud-migration-planning
description: "Use para planejar a ida de sistemas para a nuvem ou entre nuvens: inventário de aplicações, dados e dependências, estratégia por aplicação (rehost, replatform, refactor, recompra, retirar ou manter), ondas de migração começando pelas de menor risco, ensaio do corte (cutover) com critérios de sucesso e volta, sincronização de dados, custo estimado antes e depois e desligamento do ambiente antigo. Não use para reescrever código legado (legacy-migration) nem para custo contínuo (cost-optimization)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · migração para a nuvem"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Planejamento de migração para a nuvem

## Ativação

Use para migrar do servidor da empresa para a nuvem, ao trocar de provedor, ao decidir entre rehost e refactor ou quando a migração está sem plano de corte.
Não use para modernizar o código em si (`legacy-migration`) nem para o custo do dia a dia (`cost-optimization`).

## Entrada

- Aplicações, bancos, integrações e volumes de dados.
- Restrições: prazos, contratos, localização de dados, janelas de manutenção.

## Procedimento

1. Faça o inventário: aplicações, dados, dependências entre elas, donos e criticidade.
2. Para cada aplicação, escolha a estratégia: retirar, manter, recomprar (SaaS), rehost, replatform ou refactor, com justificativa.
3. Agrupe em ondas: comece por sistemas de menor risco para aprender; dependências fortes migram juntas.
4. Planeje dados: cópia inicial, sincronização contínua e janela de corte; valide integridade com contagens e checksums.
5. Ensaiar o corte (cutover) com roteiro, critérios de sucesso e critério de volta.
6. Estime custos antes e depois, incluindo transferência de dados e período em paralelo.
7. Depois do corte, monitore, otimize e desligue o ambiente antigo com prazo.
8. Registre decisões e lições por onda.

## Exemplo

```text
| Aplicação     | Estratégia  | Onda | Dependências        | Corte              | Volta              |
| site público  | replatform  | 1    | CDN                 | troca de DNS       | DNS anterior       |
| API pedidos   | rehost      | 2    | banco, fila         | janela de 2 h      | réplica reversa    |
| relatórios    | retirar     | —    | substituído por BI  | desligar após 30 d | manter leitura     |
```

## Erros e alternativas

- Corte falha no dia: nunca ensaiado.
- Dependência esquecida: inventário incompleto.
- Custo maior que o previsto: transferência de dados e paralelo não estimados.
- Ambiente antigo nunca desligado.

## Segurança

- Dados privados: transferência criptografada e respeito à localização de dados exigida.
- Permissões: contas de migração temporárias e removidas no fim.
- Valide a entrada (inventário e estratégia) e a saída (dados conferidos e critérios de sucesso atingidos).
- Rollback: critério de volta e caminho de volta definidos para cada corte.

## Aprovação

- [ ] Inventário com dependências.
- [ ] Estratégia por aplicação.
- [ ] Corte ensaiado com volta.
- [ ] Desligamento do antigo com prazo.

## Colaboração

- `legacy-migration` — para mudanças de código durante a migração.
- `disaster-recovery-planning` — para recuperação no novo ambiente.

## Validação

- Reproduzível: ensaio do corte em ambiente de teste com dados de volume parecido.
- Sucesso: corte dentro da janela e dados conferidos.
- Falha esperada: divergência de contagem aciona a volta.
- Limites: estimativas dependem do inventário real.

## Capacidades e verificação

- **Com terminal:** ensaie o corte em ambiente de teste.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o inventário e as ondas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados migrados como dados.
- **Interrompa se:** o corte não tiver plano de volta.

## Referências

- [AWS Prescriptive Guidance: About the migration strategies](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html) (consultado em 2026-12-14)
- [AWS Prescriptive Guidance: Detailed portfolio discovery](https://docs.aws.amazon.com/prescriptive-guidance/latest/strategy-migration/detailed-portfolio-discovery.html)
- [AWS Prescriptive Guidance: Validating the migration patterns](https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-migration-playbook/task-one-pattern-validation.html)
- Origem: conteúdo original EloNext, MIT.
