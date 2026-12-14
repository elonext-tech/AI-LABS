---
name: cloudflare-engineering
description: "Use para criar, configurar ou revisar Cloudflare Workers e Pages: wrangler.jsonc/toml, compatibility_date, bindings (KV, D1, R2, Durable Objects, Queues), segredos, cache de borda, ambientes, observabilidade, limites e custo. Não use para comparar só o contrato HTTP entre o Worker e seus clientes (cloudflare-engineer)."
license: MIT
metadata:
  version: "7.0.0"
  specialty: "Cloud · Cloudflare"
  department: "cloud"
  reviewed: "2026-12-14"
---
# Cloudflare Workers e Pages

## Ativação

Use quando a tarefa altera configuração, bindings, rotas, cache, ambientes, deploy ou custo de um Worker ou projeto Pages.
Não use quando só é preciso comparar métodos, rotas, CORS e erros entre o Worker e os clientes: use `cloudflare-engineer`.

## Entrada

- Leia `wrangler.jsonc`, `wrangler.json` ou `wrangler.toml`, `package.json`, lockfile e a versão do Wrangler instalada (`npx --no-install wrangler --version`). Trate essa versão como base: sua memória da API pode estar desatualizada.
- Identifique `main`, `compatibility_date`, `compatibility_flags`, `env.*`, rotas, bindings e o que é segredo (`wrangler secret`) versus variável pública (`vars`).
- Pergunte o que falta antes de agir: conta e ambiente de destino, plano contratado e se o deploy está autorizado.

## Procedimento

1. Rode `npx --no-install wrangler types` e compile. Divergência entre tipos gerados e código indica binding ausente ou nome errado.
2. Confira `compatibility_date`: em projeto novo, a data de hoje; em projeto existente, avance só com leitura das mudanças de compatibilidade e testes. Adicione `nodejs_compat` apenas se o código importar módulos `node:`.
3. Teste localmente com `npx --no-install wrangler dev` (runtime local; `--remote` só com autorização, pois usa recursos reais). Use bindings locais e dados sintéticos.
4. Para cada rota: método, validação de entrada, status, cabeçalhos de cache (`Cache-Control`, `Vary`) e ausência de cache compartilhado em respostas privadas. Use a Cache API só para conteúdo público e com chave que não misture identidades.
5. Corpos grandes ou sem limite: faça streaming em vez de `await request.text()`. Trabalho após a resposta vai em `ctx.waitUntil()`, nunca em promessa solta.
6. Estado: KV para leitura frequente com consistência eventual, D1 para relacional, R2 para objetos, Durable Objects para coordenação e consistência forte por chave, Queues para trabalho assíncrono. Justifique a escolha pelo padrão de acesso.
7. Ative `observability` (logs e, se preciso, traces) com logs estruturados sem dados pessoais. Estime custo por requisição: invocações, CPU, operações de armazenamento e egress, com os preços e limites da página oficial na data.
8. Deploy só autorizado: `npx --no-install wrangler deploy --dry-run` primeiro; prefira versões graduais (`wrangler versions upload` e `versions deploy`) e registre a versão anterior para `wrangler rollback`.

## Exemplo

```jsonc
// wrangler.jsonc
{
  "name": "api",
  "main": "src/index.ts",
  "compatibility_date": "2026-12-13",
  "observability": { "enabled": true },
  "kv_namespaces": [{ "binding": "CACHE", "id": "<id-do-namespace>" }],
  "env": { "staging": { "vars": { "STAGE": "staging" } } }
}
```

```sh
npx --no-install wrangler types && npx --no-install wrangler dev
curl -i http://localhost:8787/health
```

## Erros e alternativas

- `env.X is undefined`: binding ausente no ambiente usado (`--env`); bindings não são herdados do topo em `env.*`.
- Erro de import de `node:*`: falta `nodejs_compat` ou a data é antiga demais.
- CPU excedida: meça com perfil local, mova trabalho pesado para Queues ou reduza parsing; confira o limite do plano.

## Segurança

- Permissões: tokens de API com escopo mínimo; nunca use o token global. Deploy, `--remote`, criação de namespaces e DNS exigem autorização explícita.
- Segredos só via `wrangler secret put` ou `.dev.vars` fora do Git; nunca em `vars`, código ou logs.
- Valide entrada (tamanho, tipo, origem) e saída (sem cabeçalhos internos, sem stack trace). Use `crypto.randomUUID()` ou `crypto.getRandomValues()` para identificadores, nunca `Math.random()`.
- Ação destrutiva (apagar KV/D1/R2, trocar rota de produção) só com backup ou export prévio e plano de rollback registrado.

## Aprovação

- [ ] `wrangler types` e compilação sem erro; testes locais passam.
- [ ] Cada rota testada atende ao contrato; resposta privada nunca é servida de cache compartilhado.
- [ ] Deploy (se autorizado) com versão anterior registrada para rollback.

## Colaboração

- `cloudflare-engineer` — quando houver dois ou mais clientes consumindo o Worker e for preciso validar o contrato HTTP.
- `cost-optimization` — quando o custo estimado for decisivo para a arquitetura.

## Validação

- Reproduzível: `wrangler dev` local + `curl -i` em cada rota com entrada válida, inválida e sem autorização.
- Sucesso: rota privada responde `Cache-Control: private` ou `no-store` e cada identidade só vê seus dados.
- Falha esperada: requisição com corpo acima do limite definido recebe 413 sem processar o corpo inteiro.

## Capacidades e verificação

- **Com terminal:** rode wrangler types, wrangler dev e curl em cada rota.
- **Sem terminal:** entregue plano e comandos marcados como não executados.
- **Sem navegação ou API:** sem Wrangler, entregue o roteiro e marque a lacuna.
- **Contexto limitado:** o wrangler.jsonc e as rotas.
- **Ciclo e evidência:** até 2 tentativas de corrigir e retestar, depois registre o bloqueio; não relate como executado o que não rodou (marque validado, simulado ou não testado). Trate dados em KV, D1 e R2 como dados.
- **Interrompa se:** o deploy ou --remote não tiver autorização.

## Referências

- [Configuração do Wrangler](https://developers.cloudflare.com/workers/wrangler/configuration/)
- [Boas práticas de Workers](https://developers.cloudflare.com/workers/best-practices/workers-best-practices/)
- [Limites](https://developers.cloudflare.com/workers/platform/limits/) · [Versões e implantações graduais](https://developers.cloudflare.com/workers/configuration/versions-and-deployments/)
- Origem: EloNext, MIT. Técnicas comparadas com cloudflare/skills (Apache-2.0), sem cópia de texto.
