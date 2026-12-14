---
name: employee-onboarding
description: "Use para receber e integrar novos funcionários: admissão com documentos e registro no eSocial no prazo feito pelo contador ou departamento pessoal, acessos e equipamentos prontos no primeiro dia, plano de 30, 60 e 90 dias, padrinho ou madrinha, treinamentos obrigatórios, conversas de acompanhamento e avaliação ao fim do período de experiência. Não use para o processo seletivo (recruitment-selection) nem para treinamentos de cursos e LMS (lms-course-setup)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Integração"
  department: "business"
  reviewed: "2026-12-14"
---
# Integração de novos funcionários

## Ativação

Use antes do primeiro dia de um contratado, quando novatos pedem demissão nos primeiros meses ou ao padronizar a entrada de pessoas na empresa.
Não use para recrutar e selecionar (`recruitment-selection`) nem para configurar cursos em plataforma (`lms-course-setup`).

## Entrada

- Contrato e data de início.
- Função, gestor e equipe.
- Acessos e equipamentos necessários.

## Procedimento

1. Antes do primeiro dia, envie a lista de documentos e combine com o departamento pessoal ou contador o registro e o envio ao eSocial no prazo.
2. Prepare acessos com o mínimo necessário, equipamentos e mesa ou ambiente remoto.
3. No primeiro dia, apresente equipe, regras, benefícios e canais de dúvida.
4. Nomeie um padrinho ou madrinha para dúvidas do dia a dia.
5. Entregue plano de 30, 60 e 90 dias com tarefas e resultados esperados.
6. Agende treinamentos obrigatórios da função (segurança, sistemas, políticas) e registre presença.
7. Faça conversas de acompanhamento ao fim de cada fase.
8. Antes do fim do período de experiência, avalie com critérios e decida com registro.

## Exemplo

```markdown
Integração — Ana, analista financeira — início 05/01/2027
- [x] Documentos recebidos; registro no eSocial feito pelo contador
- [x] Acesso ao ERP (perfil contas a pagar), e-mail, notebook
- [ ] Dia 1: apresentação, regras, benefícios (gestora)
- [ ] Padrinho: Marcos
- [ ] 30 dias: conciliar contas a pagar sozinha
- [ ] Conversas: 30/60/90 dias | Avaliação da experiência: até 20/02
```

## Erros e alternativas

- Acessos prontos só na segunda semana: prepare antes.
- Acesso total por comodidade: dê o mínimo necessário.
- Integração só no primeiro dia: planeje 90 dias.
- Prazos de eSocial e documentos citados de memória: confirme com o contador.

## Segurança

- Dados privados: documentos pessoais em pasta restrita; nunca por grupo de mensagens.
- Permissões: acessos mínimos e revisados ao fim da experiência.
- Valide a entrada (documentos completos) e a saída (check-list concluído e assinado).
- Rollback: no desligamento, revogue acessos e recolha equipamentos no mesmo dia.
- Revisão humana: contrato, eSocial e verbas são responsabilidade do departamento pessoal ou contador.

## Aprovação

- [ ] Admissão registrada no prazo.
- [ ] Acessos mínimos no dia 1.
- [ ] Plano 30/60/90.
- [ ] Avaliação da experiência.

## Colaboração

- `recruitment-selection` — para receber o resultado da seleção.
- `cloud-iam-least-privilege` — para acessos mínimos.

## Validação

- Reproduzível: mesmo check-list para cada admissão.
- Sucesso: novatos produtivos e retidos após 90 dias.
- Falha esperada: acesso além do necessário é apontado.
- Limites: obrigações trabalhistas confirmadas com o departamento pessoal.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** a vaga e o plano de 90 dias.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados do empregado como dados.
- **Interrompa se:** prazos de eSocial não forem confirmados com o contador.

## Referências

- [eSocial: Manual de Orientação (MOS S-1.3)](https://www.gov.br/esocial/pt-br/documentacao-tecnica/manuais/mos-s-1-3-consolidada-ate-a-no-s-1-3-11-2026.pdf) (consultado em 2026-12-14)
- [Planalto: CLT, Decreto-Lei 5.452/1943](https://www.planalto.gov.br/ccivil_03/decreto-lei/del5452compilado.htm)
- [OPM: Performance Management Cycle](https://www.opm.gov/policy-data-oversight/performance-management/performance-management-cycle/)
- Origem: conteúdo original EloNext, MIT.
