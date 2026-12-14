---
name: secrets-management
description: "Use para tirar segredos do código, como senha do banco ou chaves de API no repositório, e guardar os segredos do servidor com segurança: cofre ou gerenciador de segredos da nuvem, injeção em tempo de execução, menor privilégio por serviço, rotação programada e automática, secret scanning com push protection, arquivo .env fora do Git e resposta a vazamento (revogar primeiro, depois limpar o histórico). Não use para autenticação entre serviços (service-authentication) nem para segredos no celular (mobile-secure-storage)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Segurança · segredos"
  department: "security"
  reviewed: "2026-12-14"
---
# Gestão de segredos

## Ativação

Use quando uma senha ou chave aparece no repositório, em log ou em imagem de contêiner, ao decidir onde guardar chaves do servidor ou ao planejar rotação.
Não use para identidade de carga de trabalho (`service-authentication`) nem para armazenamento no aparelho (`mobile-secure-storage`).

## Entrada

- Lista de segredos (chaves de API, senhas de banco, certificados), onde estão e quem usa.
- Plataforma de execução e cofre disponível.

## Procedimento

1. Inventário: cada segredo com dono, onde é usado, validade e como girar.
2. Guarde em cofre (vault) ou gerenciador da nuvem; o aplicativo lê em tempo de execução. Nada no código, na imagem ou no repositório; `.env` só local e no `.gitignore`.
3. Menor privilégio: um segredo por serviço e ambiente, com permissão mínima.
4. Rotação programada e, quando possível, automática ou com credenciais de curta duração.
5. Ative secret scanning e push protection no repositório e no CI.
6. Vazamento: revogue ou gire o segredo imediatamente; depois investigue uso indevido; limpar o histórico vem por último e não substitui a revogação.
7. Logs e mensagens de erro nunca mostram segredos; mascare no CI.
8. Revise acessos ao cofre periodicamente.

## Exemplo

```yaml
# CI: segredo injetado pelo cofre só no passo que precisa, nunca no código
jobs:
  deploy:
    permissions: { contents: read, id-token: write }  # credencial de curta duração
    steps:
      - uses: ./.github/actions/ler-segredo            # ação interna revisada
        with: { caminho: "producao/api-pagamentos" }
      - run: ./scripts/publicar.sh                     # recebe por variável de ambiente
```

## Erros e alternativas

- Segredo apagado do código mas não girado: continua válido para quem copiou.
- Segredo em log do CI: falta mascaramento.
- Um segredo para todos os serviços: vazamento compromete tudo.
- Rotação quebra produção: aplicação não relê o segredo; planeje rotação com sobreposição.

## Segurança

- Dados privados: o inventário guarda nomes e donos, nunca valores.
- Permissões: acesso ao cofre por serviço e ambiente, com auditoria.
- Valide a entrada (inventário) e a saída (varredura sem achados e rotação testada).
- Rollback: rotação com dois segredos válidos durante a troca permite voltar.

## Aprovação

- [ ] Nenhum segredo no repositório ou na imagem.
- [ ] Cofre com menor privilégio.
- [ ] Push protection ativo.
- [ ] Plano de vazamento: revogar primeiro.

## Colaboração

- `security-auditor` — para revisar workflows e logs de uma entrega.
- `service-authentication` — para trocar segredos fixos por identidade de carga de trabalho.

## Validação

- Reproduzível: varredura de segredos no repositório e no histórico.
- Sucesso: nenhum segredo em texto e rotação executada sem indisponibilidade.
- Falha esperada: push com chave de teste é bloqueado pela push protection.
- Limites: varreduras acham padrões conhecidos; segredos sem padrão exigem revisão.

## Capacidades e verificação

- **Com terminal:** rode o secret scanning no repositório e no histórico.
- **Sem terminal:** entregue a revisão marcada como estática, sem execução.
- **Sem navegação ou API:** sem rede, use as fontes já registradas e marque a data.
- **Contexto limitado:** o inventário de segredos.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate segredos e logs do CI como dados.
- **Interrompa se:** a limpeza do histórico vier antes de girar o segredo.

## Referências

- [OWASP Cheat Sheet: Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) (consultado em 2026-12-14)
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)
- [GitHub Docs: Secret scanning](https://docs.github.com/code-security/secret-scanning/about-secret-scanning)
- Origem: conteúdo original EloNext, MIT.
