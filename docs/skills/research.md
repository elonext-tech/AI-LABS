# Pesquisa de referências · Reference research

Fontes lidas em clones rasos, sem executar código, em 2026-12-13. Apenas técnicas e estruturas foram comparadas. Nenhum texto foi copiado. Cada fonte mantém sua licença.

Sources were read from shallow clones without running any code. Only techniques and structure were compared; no text was copied.

| Repositório | Revisão | Licença | Skills | O que foi observado |
|---|---|---|---:|---|
| [anthropics/skills](https://github.com/anthropics/skills) | `c82f95b` | por skill (LICENSE.txt) | 20 | árvores de decisão, reconhecimento antes da ação, arquivos de referência sob demanda |
| [cloudflare/skills](https://github.com/cloudflare/skills) | `a1a43d2` | Apache-2.0 | 25 | consultar a documentação atual em vez de memória, tabela de antipadrões, inspeção do projeto antes do comando |
| [firebase/agent-skills](https://github.com/firebase/agent-skills) | `2b37ae2` | Apache-2.0 | 15 | auditoria de regras com lista obrigatória e escala de severidade |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `18e8440` | ver repositório | 9 | regras por prioridade, documento compilado separado do índice |
| [obra/superpowers](https://github.com/obra/superpowers) | `522986d` | MIT | 15 | "lei de ferro", sinais de alerta, verificação antes de declarar conclusão |
| [microsoft/skills](https://github.com/microsoft/skills) | `97ff865` | MIT | 216 | modos de criação e revisão, formato fixo de saída, checklist rápido |

Mediana de tamanho dessas 300 skills: 8.671 caracteres. A média das skills EloNext antes da revisão era 1.498. A meta adotada (até 6.500 por arquivo e núcleo carregado sob demanda) busca a profundidade das referências com menos contexto.

## Técnicas adotadas · Techniques adopted

1. Conferir a versão instalada e a documentação oficial antes de afirmar APIs (Cloudflare, Firebase).
2. Reconhecer o ambiente antes de agir e registrar a evidência do resultado (Anthropic, Superpowers).
3. Não declarar conclusão sem a saída do comando de verificação (Superpowers).
4. Antipadrões e sinais de alerta em forma de lista curta (Cloudflare, Superpowers).
5. Material extenso fora do núcleo, carregado sob demanda (especificação Agent Skills, Anthropic, Vercel).

## Comparação por skill · Per-skill comparison

As linhas abaixo são acrescentadas quando cada grupo é revisado. Uma skill só aparece aqui depois de comparada com uma referência equivalente lida nesta pesquisa.

| Skill EloNext | Referência lida | Técnica aproveitada | Diferença mantida |
|---|---|---|---|
| `cloudflare-engineering` | cloudflare/skills `workers-best-practices`, `wrangler` | inspecionar a versão do Wrangler e os tipos gerados antes de agir; streaming em vez de bufferizar; `waitUntil`; `nodejs_compat` só quando necessário | inclui custo, ambientes, rollback por versões e segurança em uma só página; sem arquivos de referência externos |
| `performance-engineering` | cloudflare/skills `web-perf` | quantificar impacto, ser específico e não recomendar mudança sem ganho | independente de MCP do navegador; exige linha de base com dispersão e dados de campo |
| `regression-testing` | obra/superpowers `test-driven-development` | o teste de regressão precisa falhar pelo motivo certo antes da correção | foco em impacto sobre consumidores, linha de base e `git bisect`, não no ciclo TDD completo |
| `frontend-engineering` | vercel-labs/agent-skills `react-best-practices` | regras por prioridade: eliminar cascatas de requisições e reduzir bundle antes de micro-otimizações | independente de framework; inclui corrida de respostas, foco e estado na URL |
| `visual-regression` | anthropics/skills `webapp-testing` | reconhecer a página estabilizada antes de agir ou capturar | referências versionadas, máscaras e limiar justificado |
| `accessibility-engineering` | vercel-labs/agent-skills `web-design-guidelines` | revisar contra uma fonte de regras atual, não de memória | usa WCAG 2.2 e ARIA APG como fonte; teste manual obrigatório além do automático |
| `premium-web-design` | anthropics/skills `frontend-design`; microsoft/skills `frontend-design-review` | plano de tokens antes do código, revisão do plano contra o briefing para eliminar escolhas padrão, crítica por capturas, ousadia concentrada em um elemento | lista própria de sinais de página genérica; piso de acessibilidade e direitos de imagem como critério de aprovação |
| `mobile-app-engineering` | vercel-labs/agent-skills `react-native-skills` | prioridade para virtualização de listas e animação só de transformação e opacidade | cobre também permissões, armazenamento seguro, deep links e requisitos de privacidade das lojas, para várias pilhas |
