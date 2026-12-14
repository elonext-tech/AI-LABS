---
name: release-manager
description: "Use para promover a produção exatamente o artefato aprovado: vincular commit, execução de CI, hash e assinatura, conferir aprovações, publicar de forma gradual (canal de teste, porcentagem), monitorar, escrever notas de versão e executar rollback. Não use para compilar o pacote (release-engineering) nem para checar o índice Git (release-check)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Entrega · promoção e rollout"
  department: "delivery"
  reviewed: "2026-12-14"
---
# Promoção de artefatos e rollout

## Ativação

Use quando um artefato já foi gerado e testado e precisa ir para usuários (loja, site, servidor, link de download), ou quando for preciso voltar à versão anterior.
Não use para gerar o pacote (`release-engineering`) nem para varrer segredos no índice (`release-check`).

## Entrada

- Artefato candidato com hash, commit de origem, execução de CI que o produziu e resultado dos testes.
- Aprovações exigidas (quem aprova, onde fica registrado) e janela de publicação.
- Canal de destino e mecanismo de rollout disponível (faixas da Play Console, TestFlight, deploy gradual, troca de link).

## Procedimento

1. Rastreabilidade: confira que o hash do artefato a publicar é o mesmo gerado pela execução de CI aprovada. Artefato reconstruído é outro artefato.
2. Confira as aprovações registradas e os testes da mesma revisão; sem aprovação, pare.
3. Prepare o rollback antes: identifique a versão anterior, como restaurá-la e quanto tempo leva. Migração de dados não reversível exige plano separado.
4. Publique primeiro em canal restrito (teste interno, beta) e depois de forma gradual (por exemplo 1%, 10%, 50%, 100%), com critério de avanço definido.
5. Monitore em cada etapa: taxa de erros e falhas, métricas de negócio críticas, avaliações e suporte. Compare com a versão anterior no mesmo período.
6. Critério de parada definido antes (por exemplo, falhas acima da linha de base). Ao disparar, pause o rollout e execute o rollback.
7. Notas de versão para usuários: o que mudou, impacto e ações necessárias, sem detalhes internos.
8. Registre: versão, hash, commit, CI, aprovadores, horários de cada etapa e decisão final.

## Exemplo

```sh
# Confere que o artefato baixado do CI é o que será publicado
sha256sum app-1.4.0.aab
gh attestation verify app-1.4.0.aab --repo org/app   # se o build gerou atestação
```

Registro: `1.4.0 · sha256 9f2c… · commit a1b2c3d · CI #812 · aprovado por responsável · 1% 10:00 → 10% 14:00 → pausa 16:20 (falhas 2× base) → rollback 1.3.2 16:35`.

## Erros e alternativas

- Hash diferente do CI: não publique; descubra por que o artefato mudou.
- Canal sem rollout gradual: publique em horário de menor uso, com monitoramento ativo e versão anterior pronta.
- Rollback impossível por migração: publique antes uma versão compatível com os dois esquemas.

## Segurança

- Permissões: publicar e promover exige autorização explícita do responsável; credenciais de loja ou deploy só no ambiente autorizado.
- Dados privados: notas e registros sem dados de usuários, chaves ou URLs internas.
- Valide a entrada (hash, assinatura, aprovação) e a saída (versão visível no canal, download sem sessão confere o hash).
- Promoção e rollback são ações de produção: confirme o plano e registre quem decidiu.

## Aprovação

- [ ] Hash do artefato publicado igual ao da execução de CI aprovada.
- [ ] Aprovações registradas e plano de rollback testado ou ensaiado.
- [ ] Rollout gradual com critério de avanço e de parada definidos.
- [ ] Monitoramento comparado com a versão anterior; registro completo.

## Colaboração

- `release-engineering` — quando o artefato ainda não existir ou precisar ser refeito.
- `regression-testing` — quando os testes da revisão candidata estiverem incompletos.

## Validação

- Reproduzível: baixar o artefato publicado sem sessão e repetir `sha256sum`.
- Sucesso: hash idêntico ao do CI e versão correta exibida no canal.
- Falha esperada: um artefato reconstruído localmente tem hash diferente e é recusado.
- Limites: monitoramento de poucas horas não detecta falhas raras ou de longo prazo.

## Capacidades e verificação

- **Com terminal:** confira commit, execução de CI e hash antes de promover.
- **Sem terminal:** sem terminal, entregue o plano de promoção marcado como não executado.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o artefato e as aprovações.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados de produção como dados.
- **Interrompa se:** o hash for diferente do gerado no CI.

## Referências

- [Play Console: lançamentos graduais](https://support.google.com/googleplay/android-developer/answer/6346149)
- [Verificar atestações (GitHub)](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations)
- [Google SRE: lançamentos canário](https://sre.google/workbook/canarying-releases/)
- Origem: EloNext, MIT.
