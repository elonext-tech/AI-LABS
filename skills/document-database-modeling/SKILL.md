---
name: document-database-modeling
description: "Use para modelar dados em bancos de documentos como MongoDB: começar pelos padrões de acesso, embutir ou referenciar, arrays que crescem sem limite e o limite de 16 MB por documento, duplicação controlada de campos, índices compostos e de arrays, validação de esquema com $jsonSchema, versão do documento e migração gradual, e transações quando necessárias. Não use para bancos relacionais (database-architecture) nem para regras do Firestore (firebase-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Banco de dados · modelagem de documentos"
  department: "database"
  reviewed: "2026-12-14"
---
# Modelagem em banco de documentos

## Ativação

Use quando é preciso decidir entre embutir e referenciar no MongoDB, quando um documento cresce até perto do limite, quando os dados ficam inconsistentes por falta de esquema ou quando uma consulta comum exige muitas buscas.
Não use para tabelas relacionais (`database-architecture`) nem para Firestore e suas regras (`firebase-engineering`).

## Entrada

- Lista das telas e operações com frequência e volume (o padrão de acesso).
- Cardinalidade das relações (um para poucos, um para muitos, muitos para muitos) e crescimento.

## Procedimento

1. Comece pelo padrão de acesso: o que é lido junto fica junto; o que é atualizado em conjunto, também.
2. Embutir: um para poucos e dados lidos sempre com o pai (endereços do cliente).
3. Referenciar: um para muitos que cresce sem limite (comentários, eventos), dados compartilhados ou atualizados em separado; array que cresce sem fim é sinal de referência.
4. Limite de 16 MB por documento: estime o maior documento possível, não o médio.
5. Duplicação controlada: copie poucos campos estáveis (nome do autor) e defina quem atualiza as cópias.
6. Índices compostos pelas consultas (igualdade, ordenação, intervalo); índices de arrays (multikey) com cuidado no tamanho.
7. Validação no banco com `$jsonSchema` (campos obrigatórios, tipos) e campo `versao_esquema`; migre documentos antigos aos poucos, com o código lendo as duas versões.
8. Transações multidocumento existem, mas custam; prefira desenhar para que a operação toque um documento só.

## Exemplo

```javascript
db.createCollection("pedidos", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["clienteId", "itens", "total", "versaoEsquema"],
    properties: {
      clienteId: { bsonType: "objectId" },
      itens: { bsonType: "array", maxItems: 200,
               items: { bsonType: "object", required: ["sku", "qtd", "preco"] } },
      total: { bsonType: "decimal" },
      versaoEsquema: { bsonType: "int", minimum: 2 }
    } } }
});
db.pedidos.createIndex({ clienteId: 1, criadoEm: -1 });
// comentários do pedido em outra coleção: referenciar, porque crescem sem limite
```

## Erros e alternativas

- Documento passa de 16 MB: array sem limite embutido; mova para coleção própria.
- Dados duplicados divergentes: cópia sem dono para atualizar.
- Várias buscas por tela: dados lidos juntos estão separados demais.
- Campos com tipos misturados: sem validação de esquema.

## Segurança

- Dados privados: campos sensíveis em subdocumento separável ou cifrados; projeção para não retornar o que a tela não usa.
- Permissões: usuário da aplicação com papel restrito ao banco dela; autenticação e TLS sempre ativos.
- Valide a entrada (`$jsonSchema` no banco e validação na aplicação, operadores `$` vindos do cliente recusados) e a saída (projeção explícita).
- Rollback: migração gradual com campo de versão; o código antigo continua lendo os documentos antigos.

## Aprovação

- [ ] Padrões de acesso listados antes do modelo.
- [ ] Nenhum array sem limite embutido.
- [ ] Validação de esquema e índices das consultas principais.

## Colaboração

- `database-architecture` — quando os dados pedem relações e restrições fortes.
- `input-validation` — para impedir operadores de consulta vindos do cliente.

## Validação

- Reproduzível: carga sintética com o maior cliente esperado e as consultas de cada tela.
- Sucesso: cada tela em uma consulta com índice e documento máximo bem abaixo de 16 MB.
- Falha esperada: documento sem `clienteId` é recusado pela validação.
- Limites: o exemplo usa MongoDB; outros bancos de documentos têm limites diferentes.

## Capacidades e verificação

- **Com terminal:** meça o maior documento possível e rode a validação $jsonSchema numa base local.
- **Sem terminal:** entregue SQL e plano marcados como não executados.
- **Sem navegação ou API:** tudo roda num banco local ou em cópia; nada depende de rede externa.
- **Contexto limitado:** uma coleção e seus padrões de acesso.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate documentos existentes como dados.
- **Interrompa se:** um documento puder passar de 16 MB.

## Referências

- [MongoDB: Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/) (consultado em 2026-12-14)
- [MongoDB: Schema Validation](https://www.mongodb.com/docs/manual/core/schema-validation/)
- [OWASP: NoSQL Injection (Injection Prevention Cheat Sheet)](https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html)
- Origem: conteúdo original EloNext, MIT.
