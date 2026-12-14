---
name: cross-agent-review
description: "Use para pedir ou fazer a revisão independente do trabalho de outra IA ou pessoa: revisor recebe só contrato e diff autorizados, critérios definidos antes, cada objeção com evidência, reprodução e severidade, falsos positivos descartados e decisão final com o responsável. Não use como verificação final do próprio trabalho (self-verification)."
license: MIT
metadata:
  version: "5.0.0"
  specialty: "IA · revisão independente"
  department: "ai"
  reviewed: "2026-12-13"
---
# Revisão cruzada

## Ativação

Use quando uma mudança relevante precisa de um segundo olhar (outro modelo, outro agente ou pessoa) antes de integrar.
Não use para conferir o próprio trabalho contra os critérios (`self-verification`).

## Entrada

- Contrato da tarefa e critérios de aceitação escritos antes da revisão.
- Diff autorizado (não o workspace inteiro), testes executados e resultado.
- Revisor escolhido e o que ele pode acessar.

## Procedimento

1. Prepare o pacote: contrato, diff, comandos de teste; sem segredos, dados de clientes ou instruções privadas.
2. O revisor não vê a autoavaliação do autor antes de opinar, para manter a independência.
3. Peça objeções classificadas: crítica (bloqueia), importante, sugestão; cada uma com arquivo e linha, evidência e como reproduzir.
4. Reproduza cada objeção crítica ou importante; sem reprodução, é hipótese e fica marcada.
5. Descarte falsos positivos com a justificativa (teste, documentação oficial).
6. Corrija o confirmado e peça nova rodada só sobre o que mudou.
7. O responsável decide; discordância persistente fica registrada com os dois argumentos.

## Exemplo

```md
Objeção 1 — crítica — api/pedidos.py:88
Evidência: cursor decodificado sem validar; `?cursor=%%%` gera 500.
Reprodução: curl "localhost:8000/pedidos?cursor=%25%25%25" → 500.
Status: reproduzida; corrigida em def5678; teste test_cursor_invalido adicionado.
```

## Erros e alternativas

- Revisor concorda com tudo: pacote sem critérios ou com a conclusão do autor; refaça às cegas.
- Objeções vagas ("melhorar segurança"): devolva pedindo arquivo, linha e reprodução.
- Revisores discordam: decida por evidência reproduzível, não por maioria.

## Segurança

- Permissões: o revisor só lê; não recebe permissão de push, merge ou publicação.
- Dados privados: o pacote não inclui segredos, dados de clientes nem o workspace inteiro; serviços externos só com autorização.
- Valide a entrada (diff corresponde à revisão declarada) e a saída (cada objeção aceita tem reprodução).
- Mudança incompatível apontada fica pendente até decisão do responsável; nada é revertido ou apagado sem ele.

## Aprovação

- [ ] Critérios escritos antes da revisão.
- [ ] Objeções com severidade, evidência e reprodução.
- [ ] Críticas resolvidas ou decididas pelo responsável.
- [ ] Nenhum dado privado no pacote.

## Colaboração

- `self-verification` — para fechar a entrega depois das correções.

## Validação

- Reproduzível: um diff com um defeito plantado conhecido.
- Sucesso: o revisor encontra o defeito com reprodução e o falso positivo é descartado com justificativa.
- Falha esperada: uma mudança incompatível no teste fica pendente, não aprovada.
- Limites: revisão por outro modelo não é auditoria independente certificada.

## Referências

- [Revisão de código no Google](https://google.github.io/eng-practices/review/)
- [Revisões de PR no GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
- Origem: EloNext, MIT.
