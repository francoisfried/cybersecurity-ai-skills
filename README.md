# Cybersecurity AI Skills

Reusable AI skills for cybersecurity practitioners, designed for ChatGPT, Claude, Gemini, Grok, and other AI assistants. A skill is a set of written instructions you give your assistant. No scripts, credentials or integrations are needed to run a skill.

## Try one in a minute

1. Open **Remediation verification** below. Copy the heading and everything beneath it, skipping the metadata.
2. Paste it into a fresh chat and add the following fictional sample on a separate line.

> Host A was patched Tuesday. The only clean authenticated scan ran Monday. Can I close the ticket?

3. Check the answer. The scan predates the change. Keep the finding open pending a successful post-change check of the affected component.

## Choose a workflow

| Question | Instructions | Practice case | Single skill | Discipline |
| --- | --- | --- | --- | --- |
| Which assets need attention first? | [Vulnerability triage](skills/vulnerability-management/vulnerability-triage/SKILL.md) | [Example](skills/vulnerability-management/vulnerability-triage/example.md) | [ZIP](packages/vulnerability-triage.zip) | vulnerability management |
| Can we close this finding? | [Remediation verification](skills/vulnerability-management/remediation-verification/SKILL.md) | [Example](skills/vulnerability-management/remediation-verification/example.md) | [ZIP](packages/remediation-verification.zip) | vulnerability management |
| What’s missing from a patch deferral request? | [Exception review](skills/governance-risk-compliance/exception-review/SKILL.md) | [Example](skills/governance-risk-compliance/exception-review/example.md) | [ZIP](packages/exception-review.zip) | governance risk compliance |
| Where are the blind spots in our asset inventory? | [Assessment coverage](skills/vulnerability-management/coverage-review/SKILL.md) | [Example](skills/vulnerability-management/coverage-review/example.md) | [ZIP](packages/coverage-review.zip) | vulnerability management |
| What changed, and what decision do we need? | [Security metrics brief](skills/security-measurement/metrics-brief/SKILL.md) | [Example](skills/security-measurement/metrics-brief/example.md) | [ZIP](packages/metrics-brief.zip) | security measurement |

## Set up your assistant

[ChatGPT](guides/chatgpt.md) · [Claude](guides/claude.md) · [Gemini](guides/gemini.md) · [Grok](guides/grok.md)

On GitHub, open a ZIP and select **Download raw file**. Each package contains exactly one skill. For manual use, the Markdown instructions alone are enough. Installation options vary by account. These are setup guides, not a record of live compatibility tests.

## Before using real data

Use an approved AI environment. Remove credentials, customer details and internal identifiers before uploading anything. Replace hostnames with consistent labels so evidence can still be matched. Review conclusions against source records before acting. Instructions alone cannot enforce access controls.

## Maintain the collection

Each skill has one editable SKILL.md under its discipline folder. The ZIP downloads are generated copies. See [Contributing](CONTRIBUTING.md) for validation and packaging, [Security](SECURITY.md) for reporting concerns, and the [changelog](CHANGELOG.md) for collection updates.
