# Validação prática · Practical validation

Projetos reais que usaram o AI-LABS registram, no próprio repositório, cada skill aplicada em cada tarefa (`docs/ai-labs-usage.json`). `python3 scripts/usage.py REGISTRO --project NOME --write` resume o registro aqui, só com nomes, resultados e notas.

Real projects record each skill applied per task in their own repository; `scripts/usage.py` summarizes that record here.

## ELONEXT WORLD (2026-12-15, AI-LABS `a736420`)

Fonte: `docs/ai-labs-usage.json` no PR 2 de `elonext-tech/ELONEXT-WORLD`. Resumo em [elonext-world.json](elonext-world.json).

- 20 registros: 10 funcionaram, 8 parciais, 2 não usados, nenhuma falha total.
- Funcionaram: `threejs-engineering` (a mais útil), `accessibility-engineering`, `automated-testing`, `browser-security-headers`, `frontend-build-tooling`, `progressive-web-app`, `xss-prevention`, `cinematic-scroll` (conceito B) e `interaction-3d` (conceito A).
- Agentes que contribuíram: `udp_graphics`, `udp_frontend`, `udp_motion`, `udp_security`, `udp_testing`, `udp_accessibility`, `udp_performance`, `udp_release`, e os auditores independentes `graphics_auditor` e `frontend_auditor`.

| Achado | Ação no AI-LABS |
|---|---|
| `gsap-motion` não avisava que `from` deixa o valor final inline | Corrigido (7.0.1) |
| `pbr-materials` sem variante barata para celular e sem o aviso do vidro sobre fundo preto | Corrigido (7.0.1) |
| `motion-performance` não mandava parar o loop com modal ou canvas fora da tela | Corrigido (7.0.1) |
| Nenhuma skill cobria a fonte de publicação do GitHub Pages nem a conferência do endereço público | `deployment-engineering` corrigida (7.0.1) |
| O orquestrador escolheu só frontend para "corrigir publicação" e sugeriu `rendering-strategies`, que não servia | Pendente: muda o roteamento; exige holdout novo escrito antes |
| `cinematic-scroll` sugerida para o conceito A pela palavra "cinematic", sem rolagem; `threejs-engineering` não sugerida | Pendente: mesma regra do holdout |
| Firefox e WebKit só no CI; sem GPU no contêiner; Lighthouse não executado | Limitação de ambiente registrada |

Os resultados dependem do relato do projeto; nenhum modelo foi avaliado de forma independente nesta rodada.
