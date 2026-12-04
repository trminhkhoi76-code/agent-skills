# Design and provenance

## Goals
Answer the actual problem first, verify before concluding, keep scope small and explicitly expose missing data. Use a compact skills-only package with portable and host-specific manifests. One task-specific skill is preferred; add another only if it solves a real missing step. Never chain skills by default.

## Reference
Claude-BugHunter (https://github.com/elementalsouls/Claude-BugHunter) inspired the separation of methodology, evidence validation, reporting and scope. This is an original implementation of general engineering principles, not a fork or copy of its instructions or code. No offensive tooling, autopilot, persistence, MCP or installer is imported.
Standards: https://agentskills.io/specification ; https://developers.openai.com/plugins/build/plugins ; https://code.claude.com/docs/en/plugins/manifest-reference .

## Policy precedence
Host and organization controls and user authorization are authoritative; skills constrain their own proposed workflow and never grant access. A conflicting or ambiguous operation is blocked pending clarification; safe analysis may continue. Runtime restrictions must be enforced outside the plugin.

## Evidence / output
Problem -> Conclusion -> Evidence -> Impact -> Missing information -> Actions. A conclusion is confirmed only if evidence is direct and sufficient. Other states remain explicit. Report evidence source and revision/time, not raw secret values. Stop when the decision is supported; avoid comprehensive but irrelevant discovery.

## Maintenance
Review skill triggers, keep each skill focused, preserve guardrail text across all skills, bump all manifests together, run static tests and host-specific scenario evals, record limitations. Introduce scripts or integrations only in a separately reviewed design; no implicit permissions. 
