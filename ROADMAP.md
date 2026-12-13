# Roteiro · Roadmap

Prioridades abertas, sem datas prometidas. Cada item vira um PR pequeno com testes. O estado detalhado e as decisões ficam em [docs/progress.md](docs/progress.md).

Open priorities, no promised dates. Each item ships as a small, tested PR. See the progress log for detail.

## Próximos / Next

1. **Revisão e merge da pilha atual** (#14 a #21), na ordem indicada no registro de progresso.
2. **Ensaio real entre provedores.** Rodar `python3 -m orchestration.benchmark --authorize-live-usd` com credenciais e limite de gasto aprovados pelo mantenedor. Até lá, a integração com provedores é testada só com respostas simuladas.
3. **Comparação com e sem skills.** Mesmo conjunto de tarefas sintéticas, com e sem as skills selecionadas, medindo correção, tempo e tokens informados pelo provedor. Depende do item 2.
4. **Skills sobrepostas.** Diferenciar ou marcar como obsoletas, com aprovação e sem apagar conteúdo: `cloudflare-engineer`/`cloudflare-engineering`, `performance-engineer`/`performance-engineering`, `regression-tester`/`regression-testing`, `security-audit`/`security-auditor`, `release-manager`/`release-engineering`/`release-check`.
5. **Descrições em inglês reais** para as skills, hoje genéricas, para melhorar a seleção em inglês.
6. **Busca do portal** alinhada à pontuação do CLI (hoje o JavaScript tem ranking próprio).
7. **Portal em Firefox e WebKit** além do Chromium já coberto.
8. **Documentos institucionais** ainda ausentes (privacidade, governança, suporte), redigidos com o mantenedor para não inventar contatos ou responsabilidades.

## Fora do escopo / Out of scope

- Contornar limites de uso, autenticação ou cobrança de qualquer provedor.
- Executar código de terceiros sem revisão, ou publicar e mesclar automaticamente.
- Guardar dados privados, de clientes ou credenciais neste repositório.
