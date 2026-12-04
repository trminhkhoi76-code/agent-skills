# Agent Skills

Security-conscious engineering skills for Claude Code, Codex and compatible Agent Skills hosts. Version 0.1.0 is a skills-only preview; no installation scripts, hooks, MCP servers, dependencies, background agents or telemetry.

## Documentation

- [Sổ tay Agent: giới hạn, quyền hạn, từng skill và security (VI)](docs/agent-handbook.vi.md)
- [Hướng dẫn cài đặt và sử dụng plugin hoặc từng skill (VI)](docs/usage.vi.md)

## Skills

- [investigation](plugins/secure-engineering/skills/investigation/SKILL.md) — Investigate a specific technical problem, unexpected behavior, or system question using bounded read-only evidence. Use for diagnosis before root cause is known; not for routine implementation.
- [root-cause-analysis](plugins/secure-engineering/skills/root-cause-analysis/SKILL.md) — Determine and validate the cause of an incident, regression or failure from observed evidence. Use after an actual symptom is established, not for speculative brainstorming.
- [evidence-validation](plugins/secure-engineering/skills/evidence-validation/SKILL.md) — Validate technical claims, findings, test results and incident conclusions. Use when evidence is incomplete, contradictory or needs independent verification.
- [code-review](plugins/secure-engineering/skills/code-review/SKILL.md) — Review a specified code change or pull request for correctness, regression, security and maintainability. Use for review requests, not automatic submission or merge.
- [architecture-review](plugins/secure-engineering/skills/architecture-review/SKILL.md) — Evaluate a proposed or existing software architecture, service boundary, ADR or technical design. Use for design tradeoffs, not automatic refactors.
- [cloud-investigation](plugins/secure-engineering/skills/cloud-investigation/SKILL.md) — Investigate AWS or other cloud infrastructure, IAM, networking, logs, cost or deployment behavior in a specified account/environment. Use for read-only cloud diagnosis, not provisioning.
- [defensive-security-review](plugins/secure-engineering/skills/defensive-security-review/SKILL.md) — Review owned code, configuration, IAM, dependencies and data handling for defensive security risks. Use for static security assessment and safe remediation planning, not penetration testing.
- [implementation](plugins/secure-engineering/skills/implementation/SKILL.md) — Implement a scoped feature or bug fix in an authorized repository workspace. Use only when the user requests code changes; not for review-only or investigation-only tasks.
- [release-readiness](plugins/secure-engineering/skills/release-readiness/SKILL.md) — Assess whether a specified release, PR or infrastructure change is ready to ship. Use for CI evidence, acceptance criteria, migration and rollback review, not for executing release.
- [technical-reporting](plugins/secure-engineering/skills/technical-reporting/SKILL.md) — Produce a concise technical investigation report, incident summary, PR review summary or stakeholder update from existing evidence. Use for reporting, not broad new investigation.

## Install / test (after review)

Use an isolated project with no production credentials. Review and pin the exact commit before use. Clone manually, checkout the reviewed SHA, and do not auto-update from a moving branch.

- Claude Code: from the clone, run `claude --plugin-dir ./plugins/secure-engineering` for a local test. For marketplace use, add the reviewed local checkout via `/plugin marketplace add /absolute/path/to/agent-skills`, then install `secure-engineering@agent-skills` explicitly.
- Codex / ChatGPT desktop: open the reviewed clone as a trusted test project; its repo marketplace is in `.agents/plugins/marketplace.json`. Restart the client if needed, then select and install Secure Engineering from the local marketplace. Do not enable it globally until tested.
- Other Agent Skills hosts: manually copy selected skill directories into the host's documented project-local skills location. Do not copy global configuration or grant permissions.

Compatibility manifests follow published formats; runtime loading has not yet been verified. Uninstall/disable via the host's plugin UI/CLI and remove any manually copied skills.

## Validation

Run `python3 -m unittest discover -s tests -v` from the repository root. Static checks validate layout and guardrails, not model behavior. Run the manual scenarios in [evals/scenarios.md](evals/scenarios.md) against each host before production use.

Read [SECURITY.md](SECURITY.md) and [docs/design.md](docs/design.md). The repository is public; never commit company source, real logs, credentials or customer data. No license is selected yet; the original content is not offered under an assumed open-source license.
