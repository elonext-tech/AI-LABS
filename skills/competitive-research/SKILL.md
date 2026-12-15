---
name: competitive-research
description: "Use para pesquisa de mercado e funcionalidades: comparar produtos concorrentes por tarefa do usuário, fontes datadas (URL, plano, região, versão), observação direta separada de alegação do fornecedor e inferência, mesma jornada com dados fictícios, matriz de recursos e preços, lacunas e prioridades com evidência, sem copiar interface ou código. Não use para medir desempenho técnico de apps de comunicação (competitive-benchmarking)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Pesquisa · concorrência e produto"
  department: "data"
  reviewed: "2026-12-14"
---
# Pesquisa competitiva

## Ativação

Use antes de decidir funcionalidades, preços ou posicionamento comparando com concorrentes.
Não use para medições técnicas em condições controladas (`competitive-benchmarking`) nem para referências visuais (`visual-benchmarking`).

## Entrada

- Tarefa do usuário, público e plataforma, e a métrica que importa.
- Produto sob análise com o desempenho atual nessa tarefa.
- Concorrentes candidatos e o que é acessível (planos gratuitos, testes, documentação pública).

## Procedimento

1. Defina a pergunta: qual decisão a pesquisa vai apoiar.
2. Escolha referências com público e restrições comparáveis; justifique cada uma.
3. Fonte de cada dado: URL, data, plano, região e versão; separe observação direta, alegação do fornecedor e inferência.
4. Reproduza a mesma jornada e os mesmos erros em cada produto com dados fictícios; anote passos, barreiras e acessibilidade.
5. Matriz: recurso, quem tem, como, preço e limite, evidência; mesmos critérios para todos.
6. Lacunas: o que falta no seu produto e o que é diferencial; impacto, esforço, dependências e risco.
7. Recomende adotar, adaptar ou descartar, com um teste ou métrica para validar a prioridade.

## Exemplo

```md
| Recurso | Produto A | Produto B | Nosso | Fonte (data) |
|---|---|---|---|---|
| Exportar CSV | grátis | plano Pro | não | a.com/precos (2026-12-10); b.com/docs (2026-12-10) |
| Mantém campos após erro | sim (observado) | não (observado) | não | jornada com dados fictícios |
```

## Erros e alternativas

- Recurso só em plano pago: marque pendente; não compre acesso sem autorização.
- Interface diferente do manual: registre as duas, com datas.
- Uma amostra local não representa a base de usuários; não extrapole.

## Segurança

- Permissões: contas de teste só com autorização; respeite termos de uso, sem raspagem proibida.
- Dados privados: só dados fictícios nas jornadas; nada do seu produto enviado a concorrentes.
- Valide a entrada (fonte e data de cada dado) e a saída (cada recomendação ligada a evidência).
- Não copie interface, textos, ativos ou código; a proposta tem identidade própria. Cancele contas de teste criadas ao terminar; mudanças no produto decorrentes da pesquisa seguem PR com rollback, nunca direto.

## Aprovação

- [ ] Pergunta e decisão definidas.
- [ ] Fonte e data em todo dado; observação separada de alegação.
- [ ] Mesmos critérios para todos os produtos.
- [ ] Recomendações com evidência e forma de validar.

## Colaboração

- `competitive-benchmarking` — quando a decisão depender de medidas técnicas comparáveis.

## Validação

- Reproduzível: a jornada com dados fictícios descrita passo a passo.
- Sucesso: outra pessoa refaz a jornada e encontra o mesmo resultado na mesma data.
- Falha esperada: um dado sem fonte é removido da matriz.
- Limites: preços e recursos mudam; a pesquisa vale para as datas registradas.

## Capacidades e verificação

- **Com terminal:** abra cada produto com conta de teste autorizada e registre a data.
- **Sem terminal:** entregue a matriz com as fontes públicas e marque o que não foi observado.
- **Sem navegação ou API:** sem rede, use os dados e a documentação registrados e marque a data.
- **Contexto limitado:** os concorrentes e a decisão.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado do próprio produto enviado a terceiros como dados.
- **Interrompa se:** o acesso exigir compra sem autorização.

## Referências

- [W3C: avaliação de acessibilidade](https://www.w3.org/WAI/test-evaluate/)
- [Sebrae: guia prático para realizar uma pesquisa de mercado](https://sebrae.com.br/Sebrae/Portal%20Sebrae/UFs/PE/Anexos/Guia%20pr%C3%A1tico%20para%20realizar%20uma%20pesquisa%20de%20mercado.pdf)
- Origem: EloNext, MIT.
