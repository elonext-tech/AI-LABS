# Compatibilidade por plataforma · Platform compatibility

Gerado por `scripts/market.py` a partir de [compatibility.json](compatibility.json). Não edite à mão.

Compatibilidade por plataforma (atualizada em 2026-12-15). Validada = execução real registrada; parcialmente validada = partes conferidas por testes automatizados; simulada = só com respostas fictícias; não testada = sem evidência. Nenhuma plataforma foi executada com modelo real.

Requisitos e limitações para quem vai usar o AI-LABS em cada cliente. The status is backed by the evidence column; platforms without evidence are listed as not tested.

Plataforma / Platform | Situação / Status | Evidência e limitações / Evidence and limitations
---|---|---
MCP (protocolo) | validada | Servidor stdio testado com o SDK oficial 2.3.0: tests/runtime_integrations.py --mcp-only, incluindo plan_task.
OpenAI Codex | parcialmente validada | Codex CLI 0.177.4 carregou as skills de cada departamento (20 de 20, nos 20 departamentos) no prompt montado pelo comando codex debug prompt-input, sem credenciais, em Linux, Windows e macOS (https://github.com/elonext-tech/AI-LABS/actions/runs/49482728658). Com as 400 skills no mesmo projeto, o catálogo lista só 335: instale por departamento. Agentes TOML conferidos por testes estruturais; execução com modelo não testada.
Claude Code | parcialmente validada | As 400 skills passam no validador oficial Agent Skills (skills-ref 0.1.1) em Linux, Windows e macOS (https://github.com/elonext-tech/AI-LABS/actions/runs/49482728658). Exportação para .claude/agents conferida contra a documentação oficial. Carregamento no cliente exige sessão autenticada e não foi testado.
Gemini CLI | parcialmente validada | Gemini CLI 0.73.0 listou as 400 skills (gemini skills list) em Linux, Windows e macOS, sem credenciais (https://github.com/elonext-tech/AI-LABS/actions/runs/49482728658). Exportação para .gemini/agents conferida contra a documentação oficial; carregamento dos agentes e execução com modelo não testados.
GitHub Copilot | simulada | Adaptador de provedor testado só com respostas simuladas.
OpenCode | simulada | Adaptador de provedor testado só com respostas simuladas.
Cursor | não testada | Passagem manual documentada; sem teste.
ChatGPT | não testada | Uso manual das skills por texto documentado; sem teste.
Claude (app) | não testada | Uso manual das skills por texto; sem teste.
Windsurf, Cline | não testada | Clientes com MCP, mas sem teste.
DeepSeek, Qwen, Llama, Mistral, modelos locais | não testada | Sem adaptador nem teste; uso possível por texto ou por um cliente MCP.

Guias por cliente: [docs/platforms](platforms/).
