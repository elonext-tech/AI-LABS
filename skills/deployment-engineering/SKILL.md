---
name: deployment-engineering
description: Use para preparar builds, ambientes de homologação, publicação autorizada e retorno à versão anterior em pipelines de entrega.
---

# Implantação verificável

Ferramentas — Git, executor de CI do projeto, gerenciador do lockfile e verificador de integridade compatível.

1. Confira `git status --short` e `git rev-parse HEAD`. Identifique ambiente de destino, regras de proteção, identidade de execução, limites de custo, dependências de infraestrutura e revisão anterior disponível.
2. Em ambiente isolado, reproduza o pipeline da revisão usando instalação congelada. Exemplo — apenas para npm com lockfile e scripts correspondentes, execute `npm ci`, `npm test` e `npm run build`. Verifique que a suíte executou casos reais.
3. Associe o artefato à revisão e registre SHA-256. Examine a lista de arquivos e exclua segredos. Se houver migração, separe expansão compatível de remoções e documente como restaurar os dados sem perda.
4. Publique só no destino autorizado. Valide a revisão servida, uma operação funcional, métricas de erro e recuperação. Promova o mesmo artefato aprovado, sem recompilar com configuração diferente.

**Aprovação.** A revisão, o checksum, o ambiente e a operação verificada coincidem. Diferencie compilação, implantação e homologação.

**Falhas e limites.** Suspenda a promoção diante de regressão. Restaure a versão anterior apenas se o plano autorizado e a compatibilidade dos dados permitirem. Sem acesso, entregue o artefato e liste o passo externo pendente.

[Ambientes de entrega GitHub](https://docs.github.com/en/actions/deployment/targeting-different-environments) · [Proveniência](https://slsa.dev/spec/v1.0/provenance)
