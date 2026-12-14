---
name: bug-reporting-triage
description: "Use para escrever relatórios de bug que alguém consegue reproduzir e para organizar a fila: título específico, passos numerados para reproduzir, resultado esperado e obtido, ambiente e versão, evidência (captura, vídeo, log), severidade separada de prioridade, busca por duplicados antes de abrir, triagem regular com dono e prazo e fechamento com teste de regressão. Não use para descobrir a causa raiz (root-cause-analysis) nem para incidentes em produção (incident-response)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Qualidade · triagem de bugs"
  department: "quality"
  reviewed: "2026-12-14"
---
# Relato e triagem de bugs

## Ativação

Use quando um relatório de bug que ninguém consegue reproduzir, quando a fila de bugs está enorme sem prioridade ou ao combinar como a equipe registra defeitos.
Não use para investigar a causa (`root-cause-analysis`) nem para incidente em andamento (`incident-response`).

## Entrada

- Bug observado, ambiente e evidências.
- Ferramenta de chamados e quem faz a triagem.

## Procedimento

1. Procure duplicados antes de abrir; se existir, acrescente sua evidência ao existente.
2. Escreva título específico: o que falha, onde e quando.
3. Liste passos numerados mínimos para reproduzir a partir de um estado conhecido.
4. Descreva o resultado esperado e o obtido, separados.
5. Informe ambiente: versão do app, navegador ou aparelho, conta de teste, horário.
6. Anexe evidência (captura, vídeo, log) sem dados pessoais.
7. Na triagem, defina severidade (dano) e prioridade (quando corrigir) separadamente, com dono e prazo.
8. Feche só com teste de regressão ou motivo registrado (não reproduz, por design, duplicado).

## Exemplo

```markdown
Título: Pagamento duplicado ao tocar duas vezes em "Pagar" no Android (v3.4.1)
Passos:
1. Entrar com a conta de teste QA-07
2. Adicionar 1 item e abrir o checkout
3. Tocar duas vezes rápido em "Pagar"
Esperado: um pedido, botão desabilitado após o primeiro toque
Obtido: dois pedidos e duas cobranças (ids 8812 e 8813)
Ambiente: Android 12, app 3.4.1, rede 4G, 14/12 10:32 BRT
Evidência: video-pagar.mp4, log do app anexado
Severidade: crítica · Prioridade: P1 · Dono: time-checkout
```

## Erros e alternativas

- Não reproduz: passos vagos ou estado inicial desconhecido.
- Fila infinita: sem triagem regular.
- Tudo é urgente: severidade confundida com prioridade.
- Bug reabre: fechado sem teste de regressão.

## Segurança

- Dados privados: evidências sem dados de clientes; mascare antes de anexar.
- Permissões: bugs de segurança vão para canal restrito, não para a fila pública.
- Valide a entrada (passos testados por outra pessoa) e a saída (correção verificada).
- Rollback: reabra o bug se a regressão voltar.

## Aprovação

- [ ] Passos reproduzíveis.
- [ ] Esperado e obtido.
- [ ] Severidade e prioridade separadas.
- [ ] Fechamento com teste.

## Colaboração

- `root-cause-analysis` — para investigar a causa.
- `vulnerability-disclosure` — para bugs de segurança.

## Validação

- Reproduzível: outra pessoa segue os passos e vê o bug.
- Sucesso: fila com dono e prazo em cada item crítico.
- Falha esperada: relatório sem passos volta ao autor.
- Limites: bugs intermitentes pedem logs e mais dados.

## Capacidades e verificação

- **Com terminal:** reproduza o bug seguindo só os passos do relatório.
- **Sem terminal:** entregue os testes e o plano marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o relatório e a fila.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados pessoais nas evidências como dados.
- **Interrompa se:** o relatório trouxer dados pessoais sem mascarar.

## Referências

- [Mozilla: Bug Writing Guidelines](https://bugzilla.mozilla.org/page.cgi?id=bug-writing.html) (consultado em 2026-12-14)
- [Firefox Source Docs: Filing good bugs](https://firefox-source-docs.mozilla.org/contributing/filing-good-bugs.html)
- [MDN: When and how to file bugs with browsers](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Web_mechanics/File_browser_bugs)
- Origem: conteúdo original EloNext, MIT.
