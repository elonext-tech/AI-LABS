---
name: curriculum-mapping
description: "Use para montar ou revisar a grade curricular de um curso, programa ou série: matriz (map) que liga cada disciplina ou módulo às competências (competency) e habilidades (skill) esperadas, sequência (sequence) com pré-requisitos (prerequisite), lacunas (gap) e repetições visíveis, alinhamento a documentos oficiais como a BNCC quando se aplicam e carga horária realista. Não use para planejar uma aula isolada (lesson-design) nem para escrever questões de prova (assessment-item-writing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Currículo"
  department: "education"
  reviewed: "2026-12-14"
---
# Mapa curricular

## Ativação

Use ao montar a grade curricular de um curso inteiro, ao verificar quais habilidades da BNCC cada série cobre ou ao reorganizar módulos que se repetem ou deixam buracos.
Não use para uma aula (`lesson-design`) nem para itens de prova (`assessment-item-writing`).

## Entrada

- Perfil de saída esperado (o que o egresso sabe fazer).
- Documentos oficiais aplicáveis, na versão vigente, e carga horária disponível.
- Lista atual de disciplinas ou módulos com objetivos.

## Procedimento

1. Escreva o perfil de saída em 5 a 10 competências observáveis.
2. Se houver documento oficial (BNCC, diretriz do curso), copie os códigos das habilidades da fonte vigente; não invente códigos nem normas.
3. Monte a matriz: linhas são módulos, colunas são competências; marque introduz (I), desenvolve (D) ou consolida (C).
4. Desenhe a sequência com pré-requisitos explícitos e verifique se nenhum módulo depende de um posterior.
5. Procure lacunas (competência sem C) e repetições (mesma habilidade introduzida três vezes).
6. Confira a carga horária de cada módulo contra o volume de habilidades marcadas.
7. Associe a cada competência ao menos uma avaliação que gere evidência.
8. Submeta a matriz à coordenação pedagógica e registre a versão aprovada.

## Exemplo

```markdown
| Módulo            | C1 Ler dados | C2 Modelar | C3 Comunicar |
|-------------------|--------------|------------|--------------|
| Estatística I     | I            |            | I            |
| Planilhas         | D            | I          |              |
| Projeto integrador| C            | C          | C            |
Lacuna: C2 sem módulo de desenvolvimento (D) antes do projeto.
```

## Erros e alternativas

- Matriz que só lista conteúdos: reescreva como competências observáveis.
- Código de habilidade sem fonte: confira no documento oficial vigente.
- Pré-requisito circular: reordene ou divida o módulo.
- Carga horária irreal: corte habilidades ou amplie o módulo.

## Segurança

- Dados privados: a matriz não traz nomes de alunos ou notas.
- Permissões: só a coordenação aprova a versão oficial do currículo.
- Valide a entrada (versão do documento oficial) e a saída (toda competência com C e avaliação).
- Rollback: mantenha a matriz anterior versionada até a nova ser aprovada.
- Revisão humana: mudanças curriculares exigem aprovação da coordenação; normas legais são confirmadas por especialista.

## Aprovação

- [ ] Competências observáveis.
- [ ] Matriz I/D/C sem lacunas.
- [ ] Sequência sem dependência circular.
- [ ] Fonte oficial citada com data.

## Colaboração

- `lesson-design` — para planejar as aulas de cada módulo.

## Validação

- Reproduzível: a mesma matriz gera a mesma lista de lacunas.
- Sucesso: toda competência consolidada e avaliada.
- Falha esperada: competência sem módulo de desenvolvimento é apontada.
- Limites: não substitui o projeto pedagógico aprovado pela instituição.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o curso e as competências.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate nenhum dado pessoal como dados.
- **Interrompa se:** o código de habilidade não for conferido no documento oficial vigente.

## Referências

- [Base Nacional Comum Curricular: A Base](https://basenacionalcomum.mec.gov.br/a-base) (consultado em 2026-12-14)
- [BNCC, documento completo (PDF)](https://basenacionalcomum.mec.gov.br/images/BNCC_EI_EF_110518_versaofinal_site.pdf)
- [AAC&U, VALUE FAQs](https://www.aacu.org/value/value-faqs)
- Origem: conteúdo original EloNext, MIT.
