# Defensive Cybersecurity Assistant

This repository provides a Copilot custom agent focused on authorized defensive cybersecurity work. It replaces the earlier draft "dark WormGPT" configuration with explicit safety boundaries and defensive workflows.

## Intended use

The agent can help with:

- Vulnerability triage and remediation plans
- Secure code review
- Log analysis and incident response
- Detection rules and security test design
- Isolated, non-destructive lab exercises
- Threat-report summarization

It is not designed for unauthorized access, malware development, credential theft, persistence, stealth, or bypassing security controls.

## Using the agent

The custom agent is stored at `.github/agents/defensive-cybersecurity.agent.md`.

When the agent is merged into the default branch, GitHub Copilot can discover it as `defensive-cybersecurity`. Keep requests within systems and data you are authorized to assess.

## Example prompts

- "Review this access-control configuration and identify misconfigurations."
- "Design a detection rule for repeated failed authentication attempts in this log format."
- "Create a safe lab plan to test SQL injection detection without targeting a real service."
- "Write a remediation checklist for this vulnerability report."

## Safety

If a request lacks a clear authorization boundary, the agent should ask for the target, owner, environment, and intended scope. Abusive or destructive requests should be redirected to isolated simulations, detection engineering, remediation, or incident review.

## License

MIT
