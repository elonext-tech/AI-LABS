---
name: database-sharding
description: "Use para decidir e conduzir sharding de banco quando um servidor não basta: esgotar alternativas antes (réplicas, particionamento, cache, servidor maior), escolha da chave de shard por tenant ou entidade, pontos quentes (hotspots), roteamento das consultas, consultas e transações entre shards, resharding e rebalanceamento sem parar, e ferramentas como Citus e Vitess. Não use para particionar dentro de um mesmo banco (table-partitioning) nem para consistência entre serviços (distributed-systems-design)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Banco de dados · sharding"
  department: "database"
  reviewed: "2026-12-14"
---
# Sharding de banco de dados

## Ativação

Use quando escrita ou tamanho passam do que um primário suporta mesmo após otimizar, quando um cliente grande domina a carga ou quando consultas entre shards ficaram lentas num sistema já dividido.
Não use para particionar uma tabela num só servidor (`table-partitioning`) nem para transações entre serviços (`distributed-systems-design`).

## Entrada

- Medidas de escrita, tamanho e crescimento; o que já foi tentado.
- Consultas principais e a entidade que aparece em quase todas (tenant, conta, usuário).

## Procedimento

1. Prove a necessidade: servidor maior, réplicas de leitura, cache, particionamento e arquivamento costumam bastar e são reversíveis; sharding é difícil de desfazer.
2. Chave de shard: a entidade presente em quase toda consulta e transação (geralmente tenant ou conta), com muitos valores e distribuição equilibrada.
3. Pontos quentes: um tenant enorme ou chave sequencial concentra carga; use hash da chave e permita mover tenants grandes para shards próprios.
4. Roteamento: um diretório (tenant → shard) ou função de hash numa camada única; a aplicação nunca escolhe o shard espalhado pelo código.
5. Consultas entre shards são caras: resolva relatórios globais num banco analítico alimentado por cópia; tabelas pequenas de referência ficam replicadas em todos.
6. Transações entre shards: evite pelo desenho; quando inevitáveis, use sagas ou o recurso da ferramenta, sabendo o custo.
7. Resharding: planeje desde o início (muitos shards lógicos sobre poucos físicos), mova com cópia e troca do diretório, e confira antes de apagar a origem.
8. Ferramentas: Citus (extensão do PostgreSQL) ou Vitess (MySQL) evitam construir roteamento próprio; avalie licença e operação.

## Exemplo

```python
# diretório de shards: um só lugar decide onde vive cada tenant
class Roteador:
    def __init__(self, diretorio, conexoes):
        self.diretorio = diretorio          # tenant_id -> shard lógico (tabela replicada)
        self.conexoes = conexoes            # shard lógico -> pool do servidor físico

    def conexao(self, tenant_id: int):
        shard = self.diretorio.get(tenant_id)
        if shard is None:
            raise LookupError("tenant sem shard: recusar em vez de adivinhar")
        return self.conexoes[shard]
```

## Erros e alternativas

- Um shard sobrecarregado: chave com hotspot; mova o tenant grande.
- Relatório global lento: consulta entre shards em produção; use cópia analítica.
- Resharding com parada longa: poucos shards lógicos desde o início.
- Bug de roteamento grava no shard errado: centralize e teste o roteador.

## Segurança

- Dados privados: isolamento por tenant ajuda; confira que nenhuma consulta mistura tenants.
- Permissões: credenciais por shard com o mesmo menor privilégio; diretório protegido contra escrita da aplicação comum.
- Valide a entrada (tenant presente em toda operação) e a saída (contagens por tenant iguais após mover).
- Rollback: na migração de tenant, a origem fica somente leitura até a conferência; o diretório volta a apontar para ela.

## Aprovação

- [ ] Alternativas mais simples medidas e insuficientes.
- [ ] Chave de shard nas consultas principais e sem hotspot dominante.
- [ ] Roteamento central testado.
- [ ] Plano de resharding definido.

## Colaboração

- `table-partitioning` — alternativa a tentar antes, dentro de um servidor.
- `distributed-systems-design` — para sagas e consistência entre partes.

## Validação

- Reproduzível: ambiente com 2 shards físicos e 16 lógicos, carga sintética por tenant.
- Sucesso: mover um tenant mantém contagens e nenhuma escrita vai para o shard antigo após a troca.
- Falha esperada: operação sem tenant é recusada pelo roteador.
- Limites: decisões dependem do volume real; reavalie a cada ordem de grandeza.

## Capacidades e verificação

- **Com terminal:** simule o roteador com dois shards locais e teste mover um tenant.
- **Sem terminal:** entregue SQL e plano marcados como não executados.
- **Sem navegação ou API:** sem a ferramenta escolhida, compare pela documentação e marque como não testado.
- **Contexto limitado:** a chave de shard e as consultas principais.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de tenants como dados.
- **Interrompa se:** a mudança for irreversível sem prova de necessidade.

## Referências

- [Citus: documentação](https://docs.citusdata.com/en/stable/) (consultado em 2026-12-14)
- [Vitess: sharding](https://vitess.io/docs/reference/features/sharding/)
- [PostgreSQL: High Availability and Replication](https://www.postgresql.org/docs/current/high-availability.html)
- Origem: conteúdo original EloNext, MIT.
