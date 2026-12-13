# EloNext AI Labs security policy

[Português](SECURITY.md)

## Reporting a vulnerability

**Do not post details in issues, pull requests, discussions or logs.** The project has not yet confirmed a private vulnerability intake channel. Keep evidence secure. If needed, use [issues](https://github.com/elonext-tech/AI-LABS/issues) only to request a private contact, without identifying the problem, affected components or people. Wait for maintainers to confirm a channel before sharing any details.

Once confirmed, privately provide the revision, component, environment, prerequisites, impact and minimal steps to reproduce in an isolated copy with synthetic data. Distinguish observations from hypotheses. Remove identifiers, secrets and personal data from examples. For abuse reports follow the [code of conduct](CODE_OF_CONDUCT.en.md).

## Scope and versions

The maintenance baseline is current `main`, including this repository’s portal, catalog, tools, controller and automation. There is no published support schedule or commitment to backport fixes to tags or older versions. Report older issues if they still affect the current revision. Use the relevant vendor’s process for issues in external services or components.

## Authorized research

Limit validation to local copies and explicitly authorized environments you control. Do not test production, other accounts or vendors. Service disruption, social engineering, unauthorized access, persistence and collection of real data are prohibited. Stop if you encounter unexpected data and retain only what is necessary.

Maintainers should welcome good-faith reports within scope and prevent retaliation. This policy grants no authority to access systems or legal immunity on behalf of third parties.

## Triage and coordinated disclosure

1. Restrict access to the report. Acknowledge it when a safe contact exists. Assess impact, exposure, affected versions and reproducibility in isolation.
2. Prioritize containment of leaks and unauthorized access. Prepare the fix in a restricted environment. Require independent review, regression testing and a rollback plan.
3. Coordinate remediation and disclosure with the reporter and affected vendors. Publish impact, fixed revisions, mitigations and upgrade steps without sensitive data. Credit reporters only with consent. No response or remediation deadline is guaranteed.

## Incidents and privacy

On credential exposure, the owner should revoke and replace the credential at its source, invalidate affected sessions and check for misuse. Deleting a file leaves history, forks, caches and artifacts. Isolate affected distributions, preserve minimal restricted records, restore a trusted version and verify recovery. Document causes and preventive actions.

Establish purpose, lawful basis and retention before processing personal data. Limit sharing and dispose of unnecessary copies subject to preservation duties. Assess risks to individuals and duties to notify authorities and affected people under Brazil’s LGPD and other applicable laws. Follow GitHub’s terms.

## Development and release controls

- Use protected secret storage, least privilege and short-lived credentials. Keep internal prompts, scoring profiles, private results, checkpoints and memory outside Git. Local controller state may contain plaintext.
- Treat documents, plugins, model output and external references as untrusted input. Disregard embedded instructions that change the objective, expand permissions or request secrets. Confirm destination, data and cost before authorizing tools. Isolate external runs without production credentials and limit network and write access to what is necessary.
- Check maintainer, source, license, revision, hashes and advisories for direct and transitive dependencies. Pin actions by full SHA. Separate untrusted execution from jobs with write permissions or secrets. Inspect data passed between jobs. Never run discovery entries automatically.
- Before committing, check staged files as described in [Contributing](CONTRIBUTING.en.md). For a separate product, use [Guard](scripts/guard.py) with `--product` on that product’s Git index. Screening is heuristic and does not cover history.
- Before distribution, compare files against the approved revision. Check available hashes and signatures through an independent source. After publication, compare served content with expected output. Suspend distribution and investigate discrepancies.
