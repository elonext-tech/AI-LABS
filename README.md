# EloNext AI Labs

[Explorar a biblioteca · Browse the library](https://elonext-tech.github.io/AI-LABS/)


**Biblioteca de IA para projetos reais · A practical AI library**

[Abrir catálogo](docs/catalog.md) · [Guia por área e IA](docs/ai-guide.md) · [Instalação](docs/library.md) · [Orquestrador](orchestration/README.md) · [Catálogo JSON](catalog.json) · [English](#quick-start)

Para consultar o catálogo local, execute `python3 -m http.server 8080 --bind 127.0.0.1` na raiz e abra http://127.0.0.1:8080/. Comece pela tarefa e leia só o procedimento necessário. Os recursos experimentais precisam de validação no seu ambiente.

| Quero… | Começar por |
|---|---|
| Montar uma cena 3D | [Three.js](skills/threejs-engineering/SKILL.md) e [Shaders](skills/shader-development/SKILL.md) |
| Produzir um artigo ou um chat | [Blog](skills/blog-editor/SKILL.md) e [Chat](skills/chat-design/SKILL.md) |
| Corrigir vídeo no celular | [WebRTC](skills/webrtc-engineer/SKILL.md) e [Android](skills/android-engineer/SKILL.md) |
| Integrar serviços e dados | [Cloud](skills/cloudflare-engineering/SKILL.md) e [Firebase](skills/firebase-engineering/SKILL.md) |
| Planejar produto e marketing | [PM Skills de Paweł Huryn](upstream/README.md) |
| Praticar TDD | [TDD de Matt Pocock](upstream/engineering/skills/engineering/tdd/SKILL.md) |
| Revisar e publicar | [Guard](docs/guide.md), [testes](skills/automated-testing/SKILL.md) e [entrega](skills/release-check/SKILL.md) |
| Coordenar IAs | [Controlador local](orchestration/README.md) e [transferência](skills/agent-handoff/SKILL.md) |
| Encontrar e contribuir | [Pesquisa GitHub](discovery/README.md) e [contribuições](CONTRIBUTING.md) |

## Quick start

Clone a reviewed revision. Use Python 3.11+ and Git. Local browsing needs no account. The dashboard runs locally only. Provider inference requires explicit opt-in. Do not put secrets in prompts or checkpoints.

```sh
git clone https://github.com/elonext-tech/AI-LABS.git
cd AI-LABS
python3 scripts/labs.py search 3D
python3 scripts/labs.py compose threejs-engineering shader-development
python3 scripts/labs.py show udp_graphics
python3 scripts/labs.py install threejs-engineering --apply
python3 -m unittest discover -s tests
python3 scripts/check.py
```

Read the [bilingual AI guide](docs/ai-guide.md) for examples, tool limits and manual use. See [Codex installation](docs/library.md) and [orchestration](orchestration/README.md) for setup. Use [Guard](scripts/guard.py) to review the Git index only. Daily discovery is a metadata review pipeline. No automatic third-party execution, release or compliance certification.

[MIT](LICENSE) · [Third-party notices](upstream/README.md) · [Security](SECURITY.md) · [Brand](branding/README.md) · Desenvolvido por EloNext

### Portal estático / Static portal

Execute `python3 scripts/market.py` e depois `python3 scripts/site.py destino` com uma pasta nova. Publique apenas a saída revisada. O catálogo e os links de origem são públicos. Mantenha material privado fora deste repositório. A busca e a revisão usam regras. A conversa só gera texto quando o navegador oferece um modelo local disponível.

Run the commands above with a fresh output directory. Deploy only reviewed output. Catalog metadata and source links are public. Keep confidential material outside this repository. Search and review use rules. Chat generation requires an available browser model.
