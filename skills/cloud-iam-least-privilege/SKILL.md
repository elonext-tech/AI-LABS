---
name: cloud-iam-least-privilege
description: "Use para controlar quem e o que acessa a conta de nuvem: papéis por serviço com políticas de menor privilégio, credenciais temporárias no lugar de chaves de acesso de longa duração, MFA para pessoas, conta raiz trancada, separação de contas por ambiente, revisão de acesso periódica com dados de uso e alertas para mudanças de permissão. Não use para autorização dentro da aplicação (api-authorization) nem para segredos (secrets-management)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · IAM na nuvem"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Acesso na nuvem com menor privilégio

## Ativação

Use quando a aplicação usa permissão de administrador, ao revisar quem tem acesso à conta, ao criar papéis para serviços ou quando há chaves de acesso antigas espalhadas.
Não use para permissões dentro do produto (`api-authorization`) nem para guardar segredos (`secrets-management`).

## Entrada

- Contas, pessoas, serviços e permissões atuais.
- Registros de uso de permissões, se disponíveis.

## Procedimento

1. Inventarie identidades: pessoas, serviços, CI e terceiros, com dono de cada uma.
2. Pessoas entram por SSO com MFA e papéis por função; nada de usuário compartilhado.
3. Tranque a conta raiz: MFA, sem chaves de acesso e uso só em emergência.
4. Serviços e CI usam papéis com credenciais temporárias (identidade de carga de trabalho, OIDC); elimine toda chave de acesso de longa duração.
5. Escreva políticas com menor privilégio: ações e recursos específicos; comece pelo uso registrado e corte o que não é usado.
6. Separe contas ou projetos por ambiente; produção com acesso mais restrito e aprovação para elevar.
7. Faça revisão de acesso periódica e remova permissões e identidades sem uso.
8. Alerte para mudanças de política, criação de chaves e uso da conta raiz.

## Exemplo

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": ["s3:GetObject", "s3:PutObject"],
    "Resource": "arn:aws:s3:::exemplo-uploads-producao/usuarios/*"
  }]
}
```

## Erros e alternativas

- Vazamento vira desastre: chave de administrador usada pela aplicação.
- Chave antiga esquecida: credencial de longa duração sem dono.
- Permissão acumulada: ninguém revisa e só se adiciona.
- Uso da conta raiz no dia a dia.

## Segurança

- Dados privados: relatórios de acesso com nomes ficam restritos.
- Permissões: mudanças de IAM por código e revisão; elevação temporária com aprovação.
- Valide a entrada (inventário e uso) e a saída (políticas mínimas testadas e sem chaves de longa duração).
- Rollback: políticas versionadas; reduzir permissão primeiro em modo de análise quando a plataforma permite.

## Aprovação

- [ ] Inventário com dono.
- [ ] Conta raiz trancada e MFA para pessoas.
- [ ] Credenciais temporárias para serviços.
- [ ] Revisão de acesso periódica.

## Colaboração

- `secrets-management` — para segredos que ainda existirem.
- `service-authentication` — para identidade de carga de trabalho entre serviços.

## Validação

- Reproduzível: relatório de permissões não usadas e de chaves de acesso.
- Sucesso: nenhum serviço com administrador e nenhuma chave de longa duração sem justificativa.
- Falha esperada: ação fora da política é negada e registrada.
- Limites: nomes e recursos variam entre provedores.

## Capacidades e verificação

- **Com terminal:** simule a política e confira acessos negados.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** os papéis e as políticas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate identidades e chaves como dados.
- **Interrompa se:** a aplicação precisar de chave de administrador.

## Referências

- [AWS IAM: Prepare for least-privilege permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/getting-started-reduce-permissions.html) (consultado em 2026-12-14)
- [AWS IAM: Policies and permissions](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_policies.html)
- [Google Cloud: Use IAM securely](https://cloud.google.com/iam/docs/using-iam-securely)
- Origem: conteúdo original EloNext, MIT.
