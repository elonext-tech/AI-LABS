---
name: digital-credentials
description: "Use para emitir certificado (certificate) digital que qualquer pessoa pode verificar: Open Badges 3.0 da 1EdTech sobre o modelo de credencial verificável (verifiable credential) do W3C, emissor (issuer) identificado, critério (criteria) e evidência (evidence) do que foi alcançado, assinatura (signature) digital, revogação (revocation) e expiração quando cabem, página de verificação pública e dados mínimos do titular. Não use para gerar PDFs de documentos (document-generation) nem para assinatura de apps (android-signing)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Educação · Credenciais"
  department: "education"
  reviewed: "2026-12-14"
---
# Certificados digitais verificáveis

## Ativação

Use ao emitir certificado digital verificável para quem concluiu o curso, quando certificados em PDF falsificados estão circulando ou ao adotar Open Badges 3.0 e verifiable credentials.
Não use para gerar documentos (`document-generation`) nem para assinar aplicativos (`android-signing`).

## Entrada

- Curso ou conquista e critérios de emissão.
- Identidade do emissor e chaves de assinatura.
- Plataforma de emissão e onde os titulares guardam as credenciais.

## Procedimento

1. Defina critério (criteria) objetivo de emissão ligado à conclusão ou avaliação.
2. Configure o emissor (issuer) com identificador e página pública.
3. Modele a credencial em Open Badges 3.0: conquista, critério, evidência (evidence) opcional e dados mínimos do titular.
4. Assine (signature) com chave guardada em cofre e plano de rotação.
5. Habilite revogação (revocation) e expiração quando a conquista perde validade.
6. Ofereça verificação: o terceiro confirma assinatura, emissor e status sem pedir login.
7. Emita só após o critério ser confirmado no sistema de notas.
8. Registre emissões e revogações com data e motivo.

## Exemplo

```json
{
  "type": ["VerifiableCredential", "OpenBadgeCredential"],
  "issuer": {"id": "https://cursos.exemplo.org/emissor", "name": "Escola Exemplo"},
  "credentialSubject": {
    "type": ["AchievementSubject"],
    "achievement": {"name": "Estatística Básica", "criteria": {"narrative": "Nota >= 7 no projeto final"}}
  },
  "credentialStatus": {"type": "BitstringStatusListEntry"}
}
```

## Erros e alternativas

- PDF sem verificação: fácil de falsificar; use credencial assinada.
- Chave de assinatura no código: mova para cofre e rotacione.
- Credencial emitida antes da nota final: emita só após confirmação.
- Dados demais do titular: mantenha o mínimo.

## Segurança

- Dados privados: só nome e conquista; nada de documento, nota detalhada ou endereço.
- Permissões: emissão e revogação restritas a papéis autorizados.
- Valide a entrada (critério confirmado no sistema de notas) e a saída (verificação de assinatura e status).
- Rollback: revogue a credencial emitida por erro e reemita com registro.
- Revisão humana: diplomas com valor legal seguem regras do órgão competente; confirme antes de emitir.

## Aprovação

- [ ] Critério objetivo.
- [ ] Assinatura com chave em cofre.
- [ ] Revogação disponível.
- [ ] Verificação pública.

## Colaboração

- `cryptography-practices` — para gestão de chaves.
- `lms-course-setup` — para o critério de conclusão.

## Validação

- Reproduzível: mesma credencial verifica igual em qualquer validador.
- Sucesso: terceiro confirma autenticidade sem contato.
- Falha esperada: credencial alterada falha na verificação.
- Limites: não substitui diploma regulado por órgão oficial.

## Capacidades e verificação

- **Com terminal:** valide a credencial com o verificador da especificação.
- **Sem terminal:** entregue o JSON marcado como não validado.
- **Sem navegação ou API:** sem rede, use as fontes registradas e marque a data; não cite norma sem conferir o texto vigente.
- **Contexto limitado:** o emissor e a credencial.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados do titular como dados.
- **Interrompa se:** a chave de assinatura estiver no código.

## Referências

- [1EdTech: Open Badges](https://www.1edtech.org/standards/open-badges) (consultado em 2026-12-14)
- [Open Badges Specification 3.0](https://www.imsglobal.org/spec/ob/v3p0)
- [W3C: Verifiable Credentials Data Model v2.0](https://www.w3.org/TR/vc-data-model-2.0/)
- Origem: conteúdo original EloNext, MIT.
