---
name: lms-course-setup
description: "Use para configurar um curso no ambiente virtual de aprendizagem (LMS), como o Moodle: estrutura por semanas ou tópicos, inscrição (enrol) e papéis (role) com menor privilégio, grupos (group), conclusão (completion) de atividades e do curso, livro de notas (gradebook) com categorias e pesos, restrições de acesso, backup antes de mudanças e teste com conta de aluno. Não use para integrar ferramentas externas (lti-tool-integration) nem para empacotar conteúdo SCORM ou xAPI (elearning-packaging)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · LMS"
  department: "education"
  reviewed: "2026-12-14"
---
# Configuração de curso no ambiente virtual

## Ativação

Use ao configurar curso no Moodle com conclusão de atividades, ao organizar o ambiente virtual de aprendizagem da escola ou quando notas e conclusões aparecem erradas.
Não use para integrações LTI (`lti-tool-integration`) nem para pacotes SCORM e xAPI (`elearning-packaging`).

## Entrada

- Plataforma e versão.
- Plano do curso, avaliações e pesos.
- Turmas, papéis e prazos.

## Procedimento

1. Faça backup do curso antes de qualquer mudança estrutural.
2. Defina formato (semanas ou tópicos) e nomeie seções pelo objetivo, não só pela data.
3. Configure inscrição (enrol) e papéis (role): aluno, professor, tutor; dê o menor privilégio necessário.
4. Crie grupos (group) por turma quando houver mais de uma.
5. Ative conclusão (completion) por atividade com critério claro (ver, enviar, nota mínima).
6. Monte o livro de notas (gradebook) com categorias e pesos iguais ao plano.
7. Use restrições de acesso para liberar conteúdo por data ou conclusão.
8. Teste tudo com uma conta de aluno antes de abrir o curso.

## Exemplo

```markdown
Curso: Introdução à Estatística (Moodle 4.x)
Seção 1 Ler dados: vídeo (conclusão: ver), quiz (conclusão: nota >= 6)
Livro de notas: Quizzes 40% | Projeto 60%
Restrição: Seção 2 libera após conclusão do quiz da Seção 1
Teste: conta aluno.teste vê só a Seção 1 no primeiro dia
```

## Erros e alternativas

- Pesos do livro de notas diferentes do plano: alunos veem nota errada.
- Conclusão manual esquecida: curso nunca conclui.
- Professor com papel de administrador: reduza o privilégio.
- Mudança sem backup: restaure a cópia anterior.

## Segurança

- Dados privados: notas e mensagens só visíveis ao aluno e a quem ensina.
- Permissões: papéis com menor privilégio; administrador só para a equipe de TI.
- Valide a entrada (pesos e critérios do plano) e a saída (teste com conta de aluno).
- Rollback: restaure o backup do curso se a mudança quebrar notas ou conclusões.
- Revisão humana: alteração de notas lançadas exige registro e autorização do professor.

## Aprovação

- [ ] Backup feito.
- [ ] Papéis com menor privilégio.
- [ ] Conclusão e notas conferidas.
- [ ] Teste com conta de aluno.

## Colaboração

- `lesson-design` — para a estrutura pedagógica das seções.

## Validação

- Reproduzível: backup e restauração testados.
- Sucesso: aluno de teste vê o que deve e conclui o curso.
- Falha esperada: peso errado aparece no teste.
- Limites: recursos variam por versão e plugins da plataforma.

## Capacidades e verificação

- **Com terminal:** configure num curso de teste antes do curso real.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o curso e o plano de ensino.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate notas e dados de alunos como dados.
- **Interrompa se:** a mudança no curso não tiver backup.

## Referências

- [MoodleDocs: Activity completion](https://docs.moodle.org/503/en/Activity_completion) (consultado em 2026-12-14)
- [MoodleDocs: Course completion settings](https://docs.moodle.org/502/en/Course_completion_settings)
- [MoodleDocs: Using Activity completion](https://docs.moodle.org/503/en/Using_Activity_completion)
- Origem: conteúdo original EloNext, MIT.
