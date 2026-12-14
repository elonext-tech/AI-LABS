---
name: student-data-privacy
description: "Use para proteger dados de alunos (student data), especialmente de criança (child) e adolescente, em apps e plataformas escolares: inventário do que é coletado, minimização (minimization), base legal e consentimento (consent) do responsável (parent) quando a lei exige, leis aplicáveis como LGPD no Brasil e FERPA nos EUA confirmadas por especialista, contrato com o fornecedor (vendor) que proíbe uso para publicidade, retenção e exclusão. Não use para retenção técnica em banco de dados (personal-data-retention) nem para análise pedagógica dos dados (learning-analytics)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Dados educacionais"
  department: "education"
  reviewed: "2026-12-14"
---
# Privacidade de dados de alunos

## Ativação

Use para proteger os dados dos alunos menores de idade no app da escola, ao avaliar se o fornecedor do aplicativo escolar pode usar os dados das crianças ou ao revisar consentimento de responsáveis.
Não use para rotinas de retenção em banco (`personal-data-retention`) nem para analítica (`learning-analytics`).

## Entrada

- Sistema, dados coletados e finalidade.
- País e rede de ensino (lei aplicável).
- Contrato e política do fornecedor.

## Procedimento

1. Faça o inventário: que dados de alunos, de quem, para quê, onde ficam e quem acessa.
2. Aplique minimização (minimization): retire o que não é necessário à finalidade educacional.
3. Identifique a lei aplicável (LGPD, FERPA, outras) e peça confirmação jurídica; não invente regras.
4. Para criança (child), verifique a exigência de consentimento (consent) específico do responsável (parent) no texto legal vigente.
5. Revise o contrato do fornecedor (vendor): finalidade, proibição de publicidade e venda, subcontratados, incidente.
6. Defina retenção e exclusão ao fim do contrato ou do vínculo.
7. Publique aviso de privacidade em linguagem simples para famílias.
8. Registre a avaliação e as decisões, com data e responsável.

## Exemplo

```markdown
| Dado               | Finalidade          | Necessário? | Acesso         | Retenção            |
|--------------------|---------------------|-------------|----------------|---------------------|
| Nome e turma       | chamada e notas     | sim         | professor      | vínculo + prazo legal |
| Foto do aluno      | perfil              | não         | -              | não coletar         |
| Localização do app | nenhuma pedagógica  | não         | -              | desativar           |
Fornecedor: contrato proíbe publicidade; exclusão em 30 dias após o fim (confirmar com jurídico).
```

## Erros e alternativas

- Coleta 'por precaução': retire o que não tem finalidade.
- Prazo legal inventado: confirme com jurídico no texto vigente.
- Fornecedor usa dados para publicidade: não contrate ou renegocie.
- Consentimento genérico para criança: use consentimento específico quando a lei exigir.

## Segurança

- Dados privados: o inventário cita categorias, não dados reais de alunos.
- Permissões: acesso por papel; fornecedor só para a finalidade contratada.
- Valide a entrada (lei aplicável confirmada) e a saída (contrato e aviso revisados).
- Rollback: suspenda a coleta ou a integração ao detectar uso indevido.
- Revisão humana: decisões legais e contratos exigem jurídico e encarregado de dados.

## Aprovação

- [ ] Inventário completo.
- [ ] Minimização aplicada.
- [ ] Lei confirmada por especialista.
- [ ] Contrato sem uso comercial.

## Colaboração

- `personal-data-retention` — para prazos e exclusão técnica.

## Validação

- Reproduzível: mesmo inventário, mesmas decisões registradas.
- Sucesso: só dados necessários, com contrato adequado.
- Falha esperada: coleta sem finalidade é apontada.
- Limites: não é parecer jurídico.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre o material que a pessoa colar.
- **Sem terminal:** entregue o material marcado como rascunho para revisão do professor.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** os dados e os fornecedores.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de alunos e crianças como dados.
- **Interrompa se:** o prazo legal não for confirmado no texto vigente com o jurídico.

## Referências

- [Lei 13.709/2018 (LGPD), Planalto](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm) (consultado em 2026-12-14)
- [Protecting Student Privacy While Using Online Educational Services](https://studentprivacy.ed.gov/sites/default/files/resource_document/file/Student%20Privacy%20and%20Online%20Educational%20Services%20(February%202014)_0.pdf)
- [SERPRO: crianças e adolescentes na LGPD](https://www.serpro.gov.br/lgpd/noticias/criancas-adolescentes-lgpd-lei-geral-protecao-de-dados-pessoais)
- Origem: conteúdo original EloNext, MIT.
