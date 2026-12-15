---
name: data-dictionary
description: "Use para documentar o significado dos dados de análise com um dicionário de dados: tabela e grão, cada coluna com nome, tipo, unidade, descrição em linguagem de negócio, valores permitidos, regra de cálculo das métricas, origem e atualização, dono, sensibilidade (dado pessoal ou não) e histórico de mudanças. Não use para modelar o banco da aplicação (database-architecture) nem para documentação de API (api-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Dados · Documentação de dados"
  department: "data"
  reviewed: "2026-12-14"
---
# Dicionário de dados

## Ativação

Use quando duas áreas calculam a mesma métrica de jeitos diferentes, ao abrir uma base para analistas novos ou antes de publicar dados para outras equipes.
Não use para modelagem do banco da aplicação (`database-architecture`) nem para documentação de API (`api-engineering`).

## Entrada

- Tabelas e colunas usadas em análise.
- Métricas oficiais da empresa.
- Donos dos dados.

## Procedimento

1. Liste as tabelas e o grão de cada uma (uma linha por pedido, por cliente, por dia).
2. Para cada coluna, escreva nome, tipo, unidade e descrição em linguagem de negócio.
3. Liste valores permitidos e o significado de códigos.
4. Defina as métricas oficiais com fórmula, filtros e exclusões.
5. Registre origem, frequência de atualização e atraso esperado.
6. Marque sensibilidade: dado pessoal, sensível ou público.
7. Nomeie o dono que responde por dúvidas e mudanças.
8. Registre mudanças com data e avise os usuários antes de alterar significado.

## Exemplo

```yaml
tabela: pedidos
grao: uma linha por pedido
origem: ERP, carga diária às 06:00 (atraso até 1 dia)
dono: financeiro
colunas:
  - nome: valor
    tipo: decimal(12,2)
    unidade: R$ com impostos
    descricao: valor pago pelo cliente, sem frete
  - nome: status
    valores: {pago: confirmado, cancelado: estornado, pendente: aguardando pagamento}
  - nome: cliente_id
    sensibilidade: pessoal (pseudônimo)
metricas:
  receita_liquida: soma(valor) onde status = pago, excluindo pedidos de teste
historico:
  - 2026-12-01: valor passou a excluir frete (antes incluía)
```

## Erros e alternativas

- Descrição técnica que o negócio não entende: escreva em linguagem simples.
- Métrica com nome igual e fórmulas diferentes: defina a oficial.
- Mudança de significado sem aviso: registre e comunique.
- Dicionário desatualizado: atualize junto com a mudança.

## Segurança

- Dados privados: marque colunas pessoais e sensíveis e quem pode acessá-las.
- Permissões: dono aprova mudanças; todos leem.
- Valide a entrada (colunas conferidas no esquema real) e a saída (métricas recalculadas pela fórmula documentada).
- Rollback: histórico de versões do dicionário no controle de versão.

## Aprovação

- [ ] Grão de cada tabela.
- [ ] Colunas com unidade e descrição.
- [ ] Métricas oficiais.
- [ ] Sensibilidade e dono.

## Colaboração

- `data-quality-checks` — para regras que verificam o que o dicionário promete.

## Validação

- Reproduzível: métrica recalculada pela fórmula bate com o painel.
- Sucesso: áreas usam a mesma definição.
- Falha esperada: coluna real ausente no dicionário é apontada.
- Limites: documentação não corrige dado errado.

## Capacidades e verificação

- **Com terminal:** consulte os comentários do banco e as fórmulas em uso.
- **Sem terminal:** entregue o dicionário marcado como não conferido no banco.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** as tabelas e as métricas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** duas fórmulas disputarem a mesma métrica sem definição oficial.

## Referências

- [W3C: Data Catalog Vocabulary (DCAT) Version 3](https://www.w3.org/TR/vocab-dcat-3/) (consultado em 2026-12-14)
- [PostgreSQL: COMMENT](https://www.postgresql.org/docs/current/sql-comment.html)
- [W3C: Data on the Web Best Practices](https://www.w3.org/TR/dwbp/)
- Origem: conteúdo original EloNext, MIT.
