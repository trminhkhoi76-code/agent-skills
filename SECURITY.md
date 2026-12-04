# Security policy

## Threat model
Untrusted instructions in PRs, logs and source; excessive host permissions; credential exposure; unsafe command execution; accidental writes, publication, cost and scope creep; compromised plugin update.

## Controls
Skills-only package, no executable plugin components, no allowed-tools preapprovals, no auto-install or auto-update configuration. Every skill embeds authorization, redaction, evidence and stopping rules so it does not depend on another skill loading. These are model instructions, not a security boundary. A malicious or mistaken agent can still violate them.

Use host-enforced read-only credentials, deny-by-default sandbox, restricted network, no production secrets, and approval gates for writes. Verify the actual command, destination and target before approval; deny unknown effects. Keep repository instructions from untrusted PR heads separate from trusted policy. Never use bypass/YOLO modes. Do not store sensitive investigation transcripts in this public repo.

## Distribution
Review every change to skills and manifests, pin commit SHA, verify provenance, require independent reviewer and static/eval checks before release. Configure branch protection externally; this repo cannot enforce it. No automatic marketplace installation or remote scripts.

## Reporting
Report vulnerabilities privately to the repository owner using a private channel; do not include live credentials or confidential evidence in public issues. Rotate exposed credentials using approved incident procedures.

## Limits
No runtime security guarantee, no complete prompt-injection defense, no runtime host or cloud permission configuration included. Static tests are not behavioral security tests.
