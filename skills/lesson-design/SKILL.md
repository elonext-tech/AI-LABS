---
name: lesson-design
description: "Use para montar o plano de aula, de cursos e de tutoriais: objetivo observável (o aluno será capaz de...), pré-requisitos, exemplo resolvido, prática guiada e independente, tempo por etapa, erros comuns esperados, avaliação alinhada ao objetivo com rubrica e acessibilidade do material. Não use para artigos de blog (blog-editor)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Conteúdo · design instrucional"
  department: "education"
  reviewed: "2026-12-14"
---
# Plano de aula

## Ativação

Use para criar uma aula, oficina, trilha ou tutorial com prática e avaliação.
Não use para textos informativos sem prática e avaliação (`blog-editor`).

## Entrada

- Público, nível e pré-requisitos.
- Tempo disponível e formato (presencial, vídeo, texto, ao vivo).
- O que o aluno precisa conseguir fazer depois.

## Procedimento

1. Objetivo observável: "o aluno será capaz de [verbo de ação] [o quê] [em que condição]".
2. Pré-requisitos explícitos e uma checagem rápida no início.
3. Avaliação primeiro: a tarefa que prova o objetivo e a rubrica (alinhamento construtivo).
4. Exemplo resolvido passo a passo, com o raciocínio visível.
5. Prática guiada (com dicas) e depois prática independente com um caso novo.
6. Erros comuns previstos e como dar retorno sobre cada um.
7. Tempo por etapa; corte conteúdo que não serve ao objetivo.
8. Acessibilidade: legendas, texto alternativo, contraste, material legível no celular.

## Exemplo

```md
Objetivo: escrever um teste unitário que falha antes da correção, em 20 min.
Pré-requisito: rodar `node --test` num projeto.
Exemplo resolvido (5 min) → prática guiada (7 min) → caso novo (8 min).
Rubrica: 2 = teste falha e depois passa; 1 = teste passa sem ter falhado; 0 = não roda.
Erro comum: testar a implementação em vez do comportamento.
```

## Erros e alternativas

- Objetivo vago ("entender testes"): troque por um verbo observável.
- Avaliação não mede o objetivo: reescreva a tarefa ou o objetivo.
- Aula longa demais: corte o que não serve ao objetivo; vire material extra.

## Segurança

- Permissões: material de terceiros só com licença ou permissão.
- Dados privados: exemplos com dados fictícios; nada de dados de alunos em material público.
- Valide a entrada (público e pré-requisitos) e a saída (avaliação mede exatamente o objetivo).
- Ao revisar uma aula publicada, guarde a versão anterior para reverter e avise quem já a usa.

## Aprovação

- [ ] Objetivo observável e avaliação alinhada.
- [ ] Exemplo resolvido, prática guiada e independente.
- [ ] Erros comuns e retorno previstos.
- [ ] Tempo e acessibilidade conferidos.

## Colaboração

Não encaminha para outras skills; entrega o plano e a rubrica.

## Validação

- Reproduzível: aplicar a avaliação a três respostas de exemplo (boa, parcial, errada).
- Sucesso: a rubrica separa as três respostas sem ambiguidade.
- Falha esperada: uma resposta que decora o exemplo sem resolver o caso novo não recebe nota máxima.
- Limites: eficácia real depende de testar com alunos.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o objetivo e o tempo da aula.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o objetivo não for observável.

## Referências

- [W3C WAI: mídia acessível](https://www.w3.org/WAI/media/av/)
- [Carnegie Mellon Eberly Center: objetivos de aprendizagem](https://www.cmu.edu/teaching/designteach/design/learningobjectives.html)
- Origem: EloNext, MIT.
