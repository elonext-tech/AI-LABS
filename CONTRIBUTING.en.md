# Contributing to EloNext AI Labs

[Português](CONTRIBUTING.md)

## Choose a change

Check the [issues](https://github.com/elonext-tech/AI-LABS/issues), [pull requests](https://github.com/elonext-tech/AI-LABS/pulls) and [catalog](docs/catalog.md). Look for overlap by purpose. Agree on scope before a large change. Follow the [code of conduct](CODE_OF_CONDUCT.en.md).

- For a routine bug, provide the revision, platform, minimal steps, expected result and actual behavior. Use synthetic data. Follow the [security policy](SECURITY.en.md) for suspected vulnerabilities.
- For a feature, describe the user, task, alternatives, compatibility impact and a testable acceptance criterion.

## Environment and layout

Use Git, Python 3.11 or later and a reviewed checkout of `main`. See the [README](README.md) and [local guide](docs/library.md). On Windows use `py -3.11 -X utf8` if installed. Inspect the checkout and look for existing resources before installing anything.

```sh
git status --short
python3 scripts/labs.py search 3D
```

Create a short topic branch such as `docs/catalog-guide` or `fix/mobile-tabs`. Write small commits with an action and an object. Preserve others’ work and define how to roll back the change.

- Place guides in `skills/<name>/SKILL.md`, TOML profiles in `agents/` and manifests in `plugins/`. Register resources in the [catalog](catalog.json) with author, version, license, dependencies and hash.
- Keep tools in `scripts/`, the controller in `orchestration/` and regression cases in `tests/`. Follow module style, use explicit UTF-8, validate inputs and handle failures without logging sensitive data.
- Edit the `scripts/market.html` template and assets in `portal/`. Update documentation in both languages and the [changelog](CHANGELOG.md) for material changes.

## Accountability and provenance

Submitters must review every line, including AI output, test behavior and confirm redistribution rights. Describe generated portions and human validation in the PR. An agent cannot approve its own work. Follow [AGENTS.md](AGENTS.md) and keep a human accountable for the submission.

Never transfer proprietary skills, private prompts, working memory, internal settings, personal or customer data, credentials or confidential intellectual property to this or any other public repository. Use independent, authorized examples. Preserve existing product APIs, data and behavior.

Justify new dependencies. Record origin, immutable revision, integrity, permissions and direct and transitive licenses. Check maintenance and known advisories. Test in isolation before incorporation. Preserve [notices](THIRD_PARTY_NOTICES.en.md) and provenance in `upstream/`. Without clear permission, retain only a permitted reference.

## Validation and review

After reviewing changed source files, use `python3 scripts/refresh.py` only if hashes in `catalog.json` need updating. For catalog or portal changes, `python3 scripts/market.py` rewrites `index.html` and `docs/catalog.md`. Inspect the generated files.

Stage only intended files in Git. Run these checks from the root. The suite uses temporary files.

```sh
git diff --cached --check
git diff --cached
python3 -m unittest discover -s tests
python3 scripts/check.py
python3 .github/verify.py
```

Add regression cases for fixes. For interfaces, test keyboard navigation, focus, contrast, zoom and small screens. Compare transfer size and interaction time under the same conditions. See the [browser tests](tests/portal_browser.py) and disclose simulated devices.

Open a PR with the objective, related issue, affected files, risks, evidence, limitations and rollback plan. Request independent review. Before approval, confirm relevant tests, compatibility, privacy, licensing and resolution of comments. Block release if authorization is missing or a serious failure remains.
