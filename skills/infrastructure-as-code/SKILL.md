---
name: infrastructure-as-code
description: "Use para criar e mudar infraestrutura por código com Terraform ou OpenTofu: estado remoto com bloqueio e criptografia, plan revisado em PR antes do apply, módulos pequenos com versões fixadas, variáveis por ambiente, detecção de drift e importação de recursos criados no console, sem segredos no código nem no estado exposto. Não use para permissões em si (cloud-iam-least-privilege) nem para deploy da aplicação (deployment-engineering)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · IaC"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Infraestrutura como código

## Ativação

Use para parar de criar recursos no console, quando alguém mudou algo à mão e o Terraform quer desfazer, ao organizar estado e módulos ou ao revisar um plan.
Não use para desenhar políticas de acesso (`cloud-iam-least-privilege`) nem para publicar a aplicação (`deployment-engineering`).

## Entrada

- Recursos existentes, provedores de nuvem e ambientes.
- Ferramenta (Terraform ou OpenTofu), versão e onde o estado fica hoje.

## Procedimento

1. Estado remoto com bloqueio (lock) e criptografia, um por ambiente; nunca estado local compartilhado nem no Git.
2. Fixe versões da ferramenta, dos provedores e dos módulos.
3. Todo mudança passa por PR com o `plan` anexado e revisão humana; o `apply` roda do CI com o plan aprovado.
4. Módulos pequenos e coesos; variáveis por ambiente; nada copiado entre ambientes.
5. Detecte drift periodicamente com `plan`; mudança feita no console vira código ou é revertida, com registro.
6. Recursos existentes entram por importação, nunca recriados por engano.
7. Segredos vêm de cofre; o estado pode conter valores sensíveis e tem acesso restrito.
8. Proteja recursos críticos contra destruição acidental e revise qualquer `destroy` no plan.

## Exemplo

```hcl
terraform {
  required_version = "~> 1.9"
  backend "s3" {
    bucket       = "exemplo-estado-terraform"
    key          = "producao/rede.tfstate"
    region       = "sa-east-1"
    encrypt      = true
    use_lockfile = true
  }
}
resource "aws_db_instance" "principal" {
  # ...
  lifecycle { prevent_destroy = true }
}
```

## Erros e alternativas

- Estado corrompido: dois applies ao mesmo tempo sem bloqueio.
- Recurso recriado e dados perdidos: mudança que força substituição não notada no plan.
- Plan diferente do apply: apply local sem revisão.
- Segredo exposto: valor sensível no estado com acesso amplo.

## Segurança

- Dados privados: estado com acesso restrito e criptografado; segredos vêm de cofre.
- Permissões: o CI aplica com papel dedicado; pessoas leem o plan.
- Valide a entrada (plan revisado) e a saída (apply igual ao plan e sem drift depois).
- Rollback: reverter o commit e aplicar; recursos com dados têm proteção contra destruição.

## Aprovação

- [ ] Estado remoto com bloqueio.
- [ ] Plan revisado em PR antes do apply.
- [ ] Versões fixadas.
- [ ] Drift verificado periodicamente.

## Colaboração

- `cloud-iam-least-privilege` — para as permissões que o código cria.
- `environment-management` — para separar ambientes.

## Validação

- Reproduzível: `plan` sem mudanças logo após o apply.
- Sucesso: mudanças só pelo PR e sem drift.
- Falha esperada: apply concorrente espera ou falha pelo bloqueio.
- Limites: alguns recursos não suportam importação completa.

## Capacidades e verificação

- **Com terminal:** rode plan e revise substituições antes do apply.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o módulo e o estado.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate estado com valores sensíveis como dados.
- **Interrompa se:** o apply local não tiver revisão.

## Referências

- [HashiCorp: State remote storage](https://developer.hashicorp.com/terraform/language/state/remote) (consultado em 2026-12-14)
- [HashiCorp: terraform plan command reference](https://developer.hashicorp.com/terraform/cli/commands/plan)
- [HashiCorp: Backend Type s3](https://developer.hashicorp.com/terraform/language/backend/s3)
- [OpenTofu: Documentation](https://opentofu.org/docs/)
- Origem: conteúdo original EloNext, MIT.
