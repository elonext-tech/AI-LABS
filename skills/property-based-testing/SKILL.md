---
name: property-based-testing
description: "Use para testar funções com milhares de entradas geradas automaticamente: propriedade (property) que vale para qualquer entrada, gerador (generator) de dados válidos e de borda, invariantes como ida e volta, ordem e idempotência, redução (shrink) até o menor caso que falha, semente para reproduzir, exemplos fixos para casos de borda já achados e limite de tempo no CI, com Hypothesis ou fast-check. Não use para testes de exemplo comuns (automated-testing) nem para APIs inteiras a partir do esquema (api-testing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · testes por propriedade"
  department: "quality"
  reviewed: "2026-12-14"
---
# Testes baseados em propriedades

## Ativação

Use para achar casos de borda que ninguém pensou, ao testar parsers, cálculos, serialização e ordenação ou quando os testes de exemplo passam e o bug aparece em produção.
Não use para testes de exemplo do dia a dia (`automated-testing`) nem para fuzzing de endpoints (`api-testing`).

## Entrada

- Função a testar, tipos de entrada e regras que sempre valem.
- Linguagem e biblioteca disponível.

## Procedimento

1. Escreva a regra como propriedade: o que vale para qualquer entrada válida (não um exemplo).
2. Use invariantes conhecidos: ida e volta (decodificar o codificado), idempotência, ordem preservada, resultado dentro de limites.
3. Monte geradores que cobrem bordas: vazio, unicode, números grandes, negativos, duplicados.
4. Deixe a biblioteca fazer a redução (shrink) até o menor caso que falha e leia esse caso.
5. Guarde a semente e o caso reduzido; transforme em exemplo fixo de regressão.
6. Compare com implementação de referência simples quando existir (oráculo).
7. Limite exemplos e tempo no CI; rode mais exemplos em execução noturna.
8. Evite propriedades que repetem a implementação.

## Exemplo

```python
from hypothesis import given, example, strategies as st

@given(st.lists(st.integers()))
def test_ordenar_mantem_itens_e_ordem(lista):
    resultado = ordenar(lista)
    assert sorted(resultado) == resultado            # invariante de ordem
    assert sorted(lista) == resultado                # oráculo simples

@given(st.text())
@example("ação 🚀")                                  # caso de borda já encontrado
def test_ida_e_volta_codificacao(texto):
    assert decodificar(codificar(texto)) == texto
```

## Erros e alternativas

- Teste passa sempre: propriedade repete a implementação.
- Falha impossível de entender: redução desativada ou gerador gigante.
- CI lento: exemplos demais por teste.
- Bug volta depois: caso reduzido não virou exemplo fixo.

## Segurança

- Dados privados: geradores sintéticos, nunca dados reais.
- Permissões: testes sem acesso à rede ou produção.
- Valide a entrada (geradores com bordas) e a saída (propriedade clara).
- Rollback: semente registrada para reproduzir e investigar.

## Aprovação

- [ ] Propriedades escritas.
- [ ] Geradores com bordas.
- [ ] Casos reduzidos viram exemplos.
- [ ] Tempo limitado no CI.

## Colaboração

- `automated-testing` — para a base de testes de exemplo.
- `regression-testing` — para fixar casos encontrados.

## Validação

- Reproduzível: semente reproduz a mesma falha.
- Sucesso: caso de borda real encontrado e fixado.
- Falha esperada: propriedade quebrada mostra o menor exemplo.
- Limites: não prova ausência de bugs.

## Capacidades e verificação

- **Com terminal:** rode a propriedade com semente fixa e redução ativa.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** a função e suas invariantes.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** a propriedade repetir a implementação.

## Referências

- [Hypothesis: API Reference](https://hypothesis.readthedocs.io/en/latest/reference/api.html) (consultado em 2026-12-14)
- [fast-check: What is Property-Based Testing](https://fast-check.dev/docs/introduction/what-is-property-based-testing/)
- [Hypothesis: Strategies Reference](https://hypothesis.readthedocs.io/en/latest/reference/strategies.html)
- Origem: conteúdo original EloNext, MIT.
