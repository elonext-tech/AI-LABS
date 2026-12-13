---
name: cloudflare-engineering
description: Use em mudanças de Workers, Pages, cache de borda e bindings de armazenamento do Cloudflare, incluindo análise de custo e compatibilidade do runtime.
---

# Cloudflare Workers e Pages

> Escopo: mudanças em Workers, Pages, bindings, cache de borda e custo. Para comparar só o contrato entre o Worker e dois clientes, use `cloudflare-engineer`.
>
> Scope: Workers, Pages, bindings, edge cache and cost changes. To compare only the Worker-client contract, use `cloudflare-engineer`.

Ferramentas — Wrangler fixado no projeto, cliente HTTP e testes do runtime quando existentes.

1. Leia wrangler.toml ou wrangler.jsonc. Confira main, compatibility_date, ambientes, rotas e bindings. Compare o contrato de entrada e saída com os consumidores. Se o código remoto estiver ausente, registre a lacuna.
2. Confirme que os bindings de teste são locais, sem acesso remoto, e que o código não realiza chamadas externas reais. Em projetos npm com Wrangler disponível, inicie `npx --no-install wrangler dev --local --ip 127.0.0.1 --port 8787` em ambiente descartável.
3. Use `curl -i http://127.0.0.1:8787/` e consulte as rotas reais do serviço. Verifique métodos aceitos, rejeição de entrada inválida, origem permitida, respostas privadas sem cache compartilhado e ausência de credenciais nos logs.
4. Simule timeout no adaptador de origem. Verifique que a repetição não duplica efeitos. Calcule chamadas por evento, bytes e CPU com uma carga pequena reproduzível.

**Aprovação.** Cada rota testada satisfaz o contrato. Uma resposta privada nunca reaparece para outra identidade. Preserve o plano selecionado.

**Falhas e limites.** Se faltar binding, crie apenas uma fixture local autorizada ou marque o caso pendente. Não use deploy para diagnosticar. Latência local não mede distribuição global.

[Desenvolvimento local](https://developers.cloudflare.com/workers/development-testing/) · [Configuração](https://developers.cloudflare.com/workers/wrangler/configuration/) · [Limites](https://developers.cloudflare.com/workers/platform/limits/)
