# Platform compatibility

Learning Guardrails provides plain Agent Skills in `skills/<name>/SKILL.md`. Each host controls how it discovers files, what instructions it applies, and what tools it provides.

| Host | How to try it | Evidence |
| --- | --- | --- |
| Codex | Use the [project-local adapter](../../adapters/codex/README.md) or explicitly ask Codex to read the skill files. | Feedback and routing were observed in the Windows desktop client. |
| Claude Code, ChatGPT, or another assistant that can read the files | Attach or provide the relevant `SKILL.md` and [shared rules](../../skills/shared.md) in a fresh test conversation and state which mode you want. Use a small synthetic example. | Host-specific discovery, behavior, and usage measurements remain to be tested. |

Treat discovery, correct mode selection, and quality of feedback as three separate checks. A skill appearing in a selector establishes discovery. The [evaluation summary](../evaluation/preview-results.md) distinguishes how the skill was supplied in each reported run.

Host instructions and account policies still apply. Use a test checkout for the first exercise and leave host-wide settings under your control.
