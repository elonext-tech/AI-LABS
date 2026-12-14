---
name: test-data-management
description: "Use para que os testes tenham dados previsíveis e seguros: fábrica (factory) de dados com padrões válidos, fixture mínima por teste, isolamento (testes que não dependem de dados compartilhados que mudam) por transação ou banco descartável, semente fixa para dados aleatórios, limpeza (cleanup) garantida, nenhum dado pessoal real e anonimização irreversível quando cópia da produção for inevitável. Não use para testes do banco e migrações em si (database-testing) nem para retenção de dados pessoais em produção (personal-data-retention)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · dados de teste"
  department: "quality"
  reviewed: "2026-12-14"
---
# Gestão de dados de teste

## Ativação

Use quando os testes dependem de dados que mudam no banco compartilhado, ao usar cópia da produção nos testes sem expor clientes ou quando um teste quebra outro por dados sobrando.
Não use para testar migrações e consultas (`database-testing`) nem para prazos de retenção (`personal-data-retention`).

## Entrada

- Entidades usadas nos testes e onde os dados vivem.
- Ambientes e se há cópia de produção.

## Procedimento

1. Crie uma fábrica (factory) por entidade com padrões válidos; cada teste muda só o que importa.
2. Use fixture mínima: só o que o teste precisa, criada no próprio teste.
3. Isole cada teste: transação desfeita ao fim ou banco descartável por execução.
4. Fixe a semente de geradores aleatórios para reproduzir falhas.
5. Garanta limpeza (cleanup) mesmo quando o teste falha.
6. Não use dados pessoais reais; prefira dados sintéticos.
7. Se precisar de cópia da produção, anonimize de forma irreversível antes de sair do ambiente protegido e registre a aprovação.
8. Versione fábricas e sementes junto com os testes.

## Exemplo

```python
import factory
from faker import Faker

Faker.seed(1234)  # semente fixa

class ClienteFactory(factory.Factory):
    class Meta:
        model = Cliente
    nome = factory.Faker("name", locale="pt_BR")
    cpf = factory.Faker("cpf", locale="pt_BR")      # sintético
    ativo = True

def test_cliente_inativo_nao_compra(db_transacao):  # isolamento por transação
    cliente = ClienteFactory(ativo=False)
    assert not pode_comprar(cliente)
```

## Erros e alternativas

- Teste quebra quando outro roda antes: dados compartilhados sem isolamento.
- Falha irreproduzível: dados aleatórios sem semente.
- Vazamento de dados de clientes: cópia da produção sem anonimizar.
- Fixture gigante que ninguém entende: crie no teste o que ele precisa.

## Segurança

- Dados privados: só sintéticos ou anonimizados de forma irreversível.
- Permissões: cópias de produção só com aprovação e em ambiente restrito.
- Valide a entrada (fábricas válidas) e a saída (banco limpo após os testes).
- Rollback: banco descartável recriado a cada execução.

## Aprovação

- [ ] Fábricas por entidade.
- [ ] Isolamento por teste.
- [ ] Semente fixa.
- [ ] Nenhum dado pessoal real.

## Colaboração

- `database-testing` — para bancos descartáveis em testes.
- `personal-data-retention` — para regras de dados pessoais.

## Validação

- Reproduzível: mesma semente gera os mesmos dados.
- Sucesso: testes passam em qualquer ordem.
- Falha esperada: dado pessoal real encontrado bloqueia o uso.
- Limites: anonimização mal feita pode ser revertida; revise com quem cuida da privacidade.

## Capacidades e verificação

- **Com terminal:** rode cada teste isolado e em ordem aleatória.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os dados e as fábricas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais como dados.
- **Interrompa se:** a cópia da produção não estiver anonimizada.

## Referências

- [factory_boy: Examples](https://factoryboy.readthedocs.io/en/stable/examples.html) (consultado em 2026-12-14)
- [ANPD: Estudo técnico sobre anonimização de dados na LGPD](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/documentos-tecnicos-orientativos/estudo_tecnico_sobre_anonimizacao_de_dados_na_lgpd___analise_juridica.pdf/@@display-file/file)
- [Testcontainers](https://testcontainers.com/)
- Origem: conteúdo original EloNext, MIT.
