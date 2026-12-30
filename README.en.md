# <img src="portal/mark.svg" width="26" alt=""> EloNext AI-LABS

<!-- elonext-badges:start -->
[![EloNext Tech](https://img.shields.io/badge/ELONEXT-TECH-111827?style=for-the-badge&logo=github&logoColor=white)](https://github.com/elonext-tech)
[![Language](https://img.shields.io/github/languages/top/elonext-tech/AI-LABS?style=for-the-badge&color=2563EB&label=Language)](https://github.com/elonext-tech/AI-LABS/search?type=code)
[![Last commit](https://img.shields.io/github/last-commit/elonext-tech/AI-LABS/main?style=for-the-badge&color=EA580C&label=Last%20commit)](https://github.com/elonext-tech/AI-LABS/commits/main/)
[![Repository size](https://img.shields.io/github/repo-size/elonext-tech/AI-LABS?style=for-the-badge&color=111827&label=Repository%20size)](https://github.com/elonext-tech/AI-LABS)
[![License](https://img.shields.io/github/license/elonext-tech/AI-LABS?style=for-the-badge&color=2563EB&label=License)](https://github.com/elonext-tech/AI-LABS/blob/main/LICENSE)
<!-- elonext-badges:end -->

<!-- elonext-navigation:start -->
[Portal](https://elonext-tech.github.io/AI-LABS/) · [Catalog](docs/catalog.md) · [Installation](#installation-and-quick-start) · [Governance](docs/governance.md)
<!-- elonext-navigation:end -->


[Português](README.md) · English

AI skills, agents and orchestration organized into 20 departments. Each task gets the smallest team able to do it, the right skills and approval from an auditor who did not do the work. Everything runs locally, with no model or paid service called without authorization.

[Portal](https://elonext-tech.github.io/AI-LABS/) · [Topic index](docs/catalog.md) · [AI guide](docs/ai-guide.md) · [Install](docs/library.md) · [Orchestrator](orchestration/README.md) · [Governance](docs/governance.md) · [JSON](catalog.json)

## What it is

| Layer | What exists | Where |
|---|---|---|
| Skills | 400 first-party procedures, 20 per department | [skills/](skills/) |
| Agents | 60 profiles: planner, executor and auditor in each department | [agents/](agents/) |
| Temporary profiles | 40 (researcher and tester per department), activated only when the level calls for them | [departments.json](orchestration/departments.json) |
| Orchestrator | Levels 1 to 5, from a single agent to cross-department work | [orchestrator.py](orchestration/orchestrator.py) |
| Central functions | Skill selection, coordination, task memory, quality, resources and a cross-platform gateway | [central.py](orchestration/central.py) |
| Testing Lab | Real suites on Linux, Windows and macOS, with results kept in the internal records | [lab.py](orchestration/lab.py) |

The problem it addresses: AI assistants without a procedure deliver work that is hard to verify. Here each request goes through a plan, an executor with bounded retries, tests and an independent auditor, and the task record keeps the evidence.

The portal presents the ecosystem, runs the orchestrator's planner in the browser (parity tested) and keeps the library with search, favorites, comparison and the studio.

## Components and capabilities

The [catalog](catalog.json) contains **587 entries**. Each entry identifies a file in the repository. The count does not measure installations or executions.

- **469 EloNext entries** include 400 skills, 60 TOML profiles, 4 tools, 3 workflows, 1 security checker and 1 plugin manifest.
- **118 third-party entries** include 73 skills, 37 commands and 8 plugin records. The [vendored edition](upstream/README.md) credits the authors and documents adaptations.
- **8,682 external references** live in a [separate index](discovery/references.json). It links to specific revisions of 6,718 skill records and 1,964 plugin records across 11 repositories.



<!-- elonext-architecture:start -->
**Workflow — simplified view**

```mermaid
flowchart LR
 P[Request] --> O[Orchestrator]
 O --> T[Planner]
 T --> E[Executor]
 E --> V[Tests]
 V --> A[Independent auditor]
```
<!-- elonext-architecture:end -->

## Departments, agents and orchestration (AI-LABS 8.0)

The library is organized into 20 departments, with 20 first-party skills and 3 agents (planner, executor, auditor) each: **400 of 400 skills** and **20 of 20 complete departments** (AI and orchestration; software engineering; frontend and web development; backend and APIs; databases; design and user experience; 3D graphics and animation; mobile development; defensive cybersecurity; cloud and infrastructure; real-time communication and streaming; games and interactive experiences; automation and productivity; testing, quality and performance; project management and release; education; marketing and content; business administration; data analysis and market research; financial management). See the [responsibility matrix](docs/departments.md). The count target is met.

In phase 8.0 every agent follows an operating contract: activation level, retry limits, fallbacks without terminal, network or subagents, task record and stops that need a human decision. The executor never approves its own work. The [master orchestrator](orchestration/README.md) picks the smallest team for each task, from a single agent (level 1) to cross-department work (level 5). Two temporary profiles per department, researcher and tester, join only when the level calls for them. Requirements and limitations per platform are in [compatibility](docs/compatibility.md). Shared rules are in [governance](docs/governance.md).

## Platforms

- **Codex** — the `elonext-labs` 4.0.0 [manifest](plugins/elonext/plugin.json) declares skills. The packager includes all 400 first-party skills. Review and configure the [60 agent profiles](agents/) separately.
- **Claude Code, Gemini CLI, GitHub Copilot CLI, OpenCode and Codex CLI** — the controller has experimental adapters tested with simulated responses. Check the client version before authorizing a run.
- **Agent export** — `python3 -c "from orchestration.central import export_agent; print(export_agent('udp_review', 'claude'))"` prints the agent for `.claude/agents/` (Claude Code), or with `'gemini'` for `.gemini/agents/` (Gemini CLI). The formats follow the official docs. Loading in each client is not tested yet. See [compatibility](docs/compatibility.json) for each platform's status.
- **Cursor and other assistants** — hand off context manually. To use a skill in Claude Code, review the Portuguese text and adapt it to your environment. Codex TOML profiles are platform-specific.

## Requirements

Use Git and Python 3.11 or later. Local lookup uses the standard library. On Windows, replace `python3` with `py -3.11 -X utf8` if that version is installed. Searching the GitHub API requires an authenticated GitHub CLI.

## Installation and quick start

### Lookup and dry run

From the root of a reviewed checkout, these commands query the collection or preview installation.

```sh
python3 scripts/labs.py search 3D
python3 scripts/labs.py show udp_graphics
python3 scripts/labs.py compose threejs-engineering shader-development
python3 scripts/labs.py install threejs-engineering
```

### Local checkout

If you need a checkout, the first command creates the `AI-LABS` directory. Enter it and review the revision before running scripts.

```sh
git clone https://github.com/elonext-tech/AI-LABS.git
cd AI-LABS
```

To browse locally, start the server at the repository root and open `http://127.0.0.1:18379/`. It serves the entire directory. Use a checkout free of private files and stop it with Ctrl+C.

```sh
python3 -m http.server 18379 --bind 127.0.0.1
```

### Optional installation

After the dry run, `--apply` checks the content against its catalog hash and writes the skill under `~/.elonext/`. Installation refuses to overwrite an existing file. The [guide](docs/library.md) covers updates with backups, restoration and Codex packaging.

```sh
python3 scripts/labs.py install threejs-engineering --apply
```

## Practical examples

- **3D** — combine [Three.js](skills/threejs-engineering/SKILL.md) and [shaders](skills/shader-development/SKILL.md). Request a viewer for a supplied model and check framing at 360 and 1280 px.
- **Mobile video** — use [WebRTC](skills/webrtc-engineer/SKILL.md) and [Android](skills/android-engineer/SKILL.md) to test whether audio continues after video stops.
- **Content and product** — draft an [article](skills/blog-editor/SKILL.md), design a [chat](skills/chat-design/SKILL.md) or plan market research with [PM Skills](upstream/README.md).
- **Services and delivery** — review [Cloudflare](skills/cloudflare-engineering/SKILL.md) and [Firebase](skills/firebase-engineering/SKILL.md). Define a failing test with [TDD](upstream/engineering/skills/engineering/tdd/SKILL.md), automate [tests](skills/automated-testing/SKILL.md) and run the [release check](skills/release-check/SKILL.md).

## Repository layout

- [skills/](skills/), [agents/](agents/) and [plugins/](plugins/) contain first-party resources.
- [upstream/](upstream/) holds third-party files. [discovery/](discovery/) maintains indexes and search tools.
- [scripts/](scripts/) contains the CLI and the generator for [index.html](index.html). [portal/](portal/) supplies styles, fonts and browser scripts.
- [orchestration/](orchestration/) controls local tasks. [docs/](docs/), [tests/](tests/) and [.github/workflows/](.github/workflows/) hold guides, tests and automation.

### Static portal

The first command regenerates `index.html` and `docs/catalog.md`. The second creates a new directory named `destino` containing public assets. Review the output before publishing.

```sh
python3 scripts/market.py
python3 scripts/site.py destino
```

## Agent orchestration

The [controller](orchestration/README.md) records the objective, allowed files and progress in SQLite and JSON checkpoints. A task can move to another authorized provider after quota exhaustion or temporary failure. When no route is available, the controller waits. See the [handoff guide](skills/agent-handoff/SKILL.md).

No provider is authorized by default. Approve data sharing and cost before enabling an external client. A local reservation cannot cap provider charges. Review the diff in the separate worktree and run project tests before accepting a proposal. Integration into the original branch is manual.

## External resource discovery

Query the local index without calling the API.

```sh
python3 scripts/references.py threejs
```

The [daily discovery workflow](.github/workflows/discovery.yml) prepares metadata for review. Check each file’s [source, revision and license](discovery/README.md) before importing it. Discovery neither executes the resources it finds nor approves publication.

## Tests and validation

The suite creates temporary data. The checker validates the catalog, local links and Git index. Run both commands in a clean checkout.

```sh
python3 -m unittest discover -s tests
python3 scripts/check.py
```

[Continuous integration](.github/workflows/check.yml) runs the full suite on Ubuntu. Windows, macOS and Ubuntu also run the quality and orchestration tests with explicit UTF-8 settings. The [portal tests](tests/portal_browser.py) require separate installations of Playwright and Chromium. `python3 scripts/standards.py` checks the publication standards in [governance](docs/governance.md): promotional signatures, temporary files, unfinished code, portal links and counts.

## Security and privacy

This repository is public. Keep credentials, personal data and private instructions out of files, examples and prompts. Store controller state in a private directory outside Git. Proposals can contain plaintext code. [Guard](scripts/guard.py) scans only the Git index. See the [guide](docs/guide.md) and [security policy](SECURITY.md).

## Known limitations

- The studio matches keywords and reviews requests using rules. Chat generates text only when a local browser model is available. Otherwise it searches the catalog.
- Some guides are short checklists. Compare the scope of similarly named resources before combining instructions. Validate experimental features in the target environment.

## Contributing

Read the [guidelines](CONTRIBUTING.md) and [code of conduct](CODE_OF_CONDUCT.md). Include authorship, licensing, a reproducible example and test evidence in the pull request.

## Licensing and credits

First-party code is released under the [MIT license](LICENSE). [PM Skills](upstream/pm-skills/LICENSE) by Paweł Huryn and [guides](upstream/engineering/LICENSE) by Matt Pocock retain their licenses. Manrope uses the [SIL Open Font License](portal/Manrope-OFL.txt). See the [third-party notices](upstream/README.md) and [brand guidelines](branding/README.md).

Developed by EloNext Tech.
