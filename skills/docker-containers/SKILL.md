---
name: docker-containers
description: "Use para criar e manter imagens de contêiner: Dockerfile multi-stage com imagem base mínima e fixada por digest, usuário não root, .dockerignore, ordem das camadas para aproveitar cache, um processo por contêiner, configuração por variáveis de ambiente, HEALTHCHECK, varredura da imagem e build reproduzível no CI. Não use para orquestrar no Kubernetes (kubernetes-workloads) nem para a cadeia de assinatura (supply-chain-security)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · contêineres"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Contêineres Docker

## Ativação

Use quando a imagem fica grande ou lenta para construir, quando o contêiner roda como root, ao containerizar um app novo ou quando o build funciona na máquina e falha no CI.
Não use para pods, probes e recursos no cluster (`kubernetes-workloads`) nem para assinar e atestar a imagem (`supply-chain-security`).

## Entrada

- Aplicação, linguagem, dependências de build e de execução.
- Onde a imagem roda e requisitos de segurança.

## Procedimento

1. Use build multi-stage: um estágio compila, o final só leva o necessário para rodar.
2. Escolha imagem base mínima e oficial (slim, distroless ou hardened) e fixe por digest; atualize de propósito.
3. Ordene as camadas do que muda menos para o que muda mais (dependências antes do código) e use `.dockerignore` para não enviar segredos, `.git` e lixo.
4. Rode como usuário não root e sem privilégios extras; sistema de arquivos somente leitura quando possível.
5. Um processo principal por contêiner, que recebe sinais e encerra de forma limpa.
6. Configuração e segredos entram por variáveis de ambiente ou arquivos montados, nunca na imagem.
7. Defina HEALTHCHECK ou as probes equivalentes da plataforma.
8. Construa no CI, faça varredura de vulnerabilidades e publique com tag imutável (versão e digest).

## Exemplo

```dockerfile
FROM node:22-slim@sha256:<digest-revisado> AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build && npm prune --omit=dev

FROM node:22-slim@sha256:<digest-revisado>
WORKDIR /app
COPY --from=build --chown=node:node /app/dist ./dist
COPY --from=build --chown=node:node /app/node_modules ./node_modules
USER node
HEALTHCHECK CMD node dist/saude.js || exit 1
CMD ["node", "dist/servidor.js"]
```

## Erros e alternativas

- Imagem de 2 GB: ferramentas de build na imagem final; use multi-stage.
- Build sempre lento: código copiado antes das dependências invalida o cache.
- Segredo na imagem: arquivo `.env` copiado sem `.dockerignore`.
- Contêiner não para: processo não repassa sinais e é morto à força.

## Segurança

- Dados privados: nada de segredos ou dados em camadas da imagem; camadas antigas guardam tudo.
- Permissões: usuário não root, sem `--privileged` e com capacidades mínimas.
- Valide a entrada (Dockerfile e base) e a saída (tamanho, varredura e teste da imagem).
- Rollback: tag imutável anterior continua disponível para implantar.

## Aprovação

- [ ] Multi-stage e base fixada por digest.
- [ ] Usuário não root.
- [ ] Sem segredos na imagem.
- [ ] Varredura e tag imutável no CI.

## Colaboração

- `supply-chain-security` — para assinar e atestar a imagem.
- `deployment-engineering` — para promover a mesma imagem entre ambientes.

## Validação

- Reproduzível: build no CI a partir do mesmo commit gera a mesma imagem funcional.
- Sucesso: imagem menor, sem root e sem vulnerabilidades altas conhecidas.
- Falha esperada: `docker run` com usuário root é recusado pela política do ambiente.
- Limites: imagens base mínimas podem não ter ferramentas de diagnóstico.

## Capacidades e verificação

- **Com terminal:** construa a imagem e meça tamanho e tempo de build.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem rede, use a documentação registrada e marque a data.
- **Contexto limitado:** o Dockerfile e o .dockerignore.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate segredos e arquivos copiados como dados.
- **Interrompa se:** a imagem precisar de segredo embutido.

## Referências

- [Docker Docs: Building best practices](https://docs.docker.com/build/building/best-practices/) (consultado em 2026-12-14)
- [Docker Docs: Multi-stage builds](https://docs.docker.com/get-started/docker-concepts/building-images/multi-stage-builds/)
- [Docker Docs: Docker Hardened Images](https://docs.docker.com/dhi/how-to/use/)
- Origem: conteúdo original EloNext, MIT.
