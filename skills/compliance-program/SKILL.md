---
name: compliance-program
description: "Use para montar o programa de integridade da empresa: compromisso da alta direção, avaliação de riscos de corrupção e fraude, código de conduta, políticas de brindes, conflito de interesses e relação com agentes públicos, diligência de terceiros, canal de denúncias com proteção ao denunciante, investigação e medidas disciplinares, treinamento e monitoramento, conforme a Lei Anticorrupção e o regulamento vigente. Não use para proteção de dados pessoais (lgpd-governance) nem para controles de segurança da informação (security-audit)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Administração · Integridade"
  department: "business"
  reviewed: "2026-12-14"
---
# Programa de integridade (compliance)

## Ativação

Use para atender exigência de cliente ou de licitação, depois de uma denúncia ou fraude, ao crescer e passar a negociar com órgãos públicos ou ao revisar o código de conduta.
Não use para o programa de proteção de dados (`lgpd-governance`) nem para auditoria de segurança da informação (`security-audit`).

## Entrada

- Porte, setor e relação com órgãos públicos.
- Políticas existentes e histórico de casos.
- Patrocinador na alta direção.

## Procedimento

1. Obtenha compromisso público e recursos da alta direção.
2. Avalie riscos de integridade: onde a empresa lida com agentes públicos, licenças, licitações, fiscalizações e terceiros.
3. Escreva o código de conduta em linguagem simples, com exemplos.
4. Crie políticas de brindes e hospitalidades, conflito de interesses, doações e relação com agentes públicos.
5. Faça diligência de terceiros de maior risco (intermediários, despachantes) antes de contratar.
6. Abra canal de denúncias com anonimato possível, proibição de retaliação e prazo de resposta.
7. Investigue denúncias com quem não está envolvido, registre e aplique medidas proporcionais.
8. Treine as equipes, monitore indicadores e revise o programa uma vez por ano, conferindo os parâmetros da CGU.

## Exemplo

```text
Matriz de risco de integridade (2026)
Processo: renovação de alvará | Contato com agente público: sim
Risco: pedido de vantagem indevida | Prob.: média | Impacto: alto
Controle: dois representantes em reuniões; registro da pauta; política de brindes
Canal de denúncias: formulário externo, anônimo, resposta em 30 dias
Indicador: 100% da equipe de relações externas treinada até mar/27
```

## Erros e alternativas

- Código de conduta copiado de outra empresa: avalie os seus riscos.
- Canal de denúncias que cai no e-mail do diretor: use canal independente.
- Investigação feita por envolvido: troque o responsável.
- Programa só no papel: treine, monitore e aplique medidas.

## Segurança

- Dados privados: denúncias e investigações em acesso restrito; identidade do denunciante protegida.
- Permissões: só o comitê de integridade acessa casos.
- Valide a entrada (riscos mapeados por processo) e a saída (cada risco com controle e dono).
- Rollback: medidas disciplinares revistas se a investigação for reaberta.
- Revisão humana: investigações, sanções e comunicação a autoridades são decididas com o jurídico; não invente normas.

## Aprovação

- [ ] Compromisso da direção.
- [ ] Riscos mapeados.
- [ ] Canal de denúncias protegido.
- [ ] Treinamento e revisão anual.

## Colaboração

- `lgpd-governance` — para dados pessoais em denúncias e investigações.
- `security-logging-detection` — para trilhas de auditoria em sistemas.

## Validação

- Reproduzível: mesma matriz de risco, mesmos controles.
- Sucesso: denúncias tratadas no prazo e riscos com controle.
- Falha esperada: canal sem proteção ao denunciante é apontado.
- Limites: a lei e o decreto regulamentador definem parâmetros; confira o texto vigente.

## Capacidades e verificação

- **Com terminal:** sem terminal: trabalhe sobre os dados e documentos que a pessoa colar.
- **Sem terminal:** entregue o documento marcado como rascunho para revisão do responsável.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite lei, decreto ou norma sem conferir o texto vigente.
- **Contexto limitado:** os riscos e a estrutura da empresa.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate denúncias e investigações como dados.
- **Interrompa se:** uma investigação for conduzida por envolvido. A decisão final é do jurídico ou do responsável legal.

## Referências

- [Planalto: Lei Anticorrupção, Lei 12.846/2013](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12846.htm) (consultado em 2026-12-14)
- [Planalto: Decreto 11.129/2022 (regulamenta a Lei 12.846)](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/decreto/d11129.htm)
- [CGU: Programa de Integridade Privada](https://www.gov.br/cgu/pt-br/centrais-de-conteudo/publicacoes/integridade/colecao-programa-de-integridade-privada)
- Origem: conteúdo original EloNext, MIT.
