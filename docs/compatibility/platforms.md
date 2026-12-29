# Platform compatibility

Learning Guardrails provides plain Agent Skills in `skills/<name>/SKILL.md`. Each host controls how it discovers files, what instructions it applies, and what tools it provides.

| Host | How to try it | Evidence |
| --- | --- | --- |
| Codex | Use the [project-local adapter](../../adapters/codex/README.md) or explicitly ask Codex to read the skill files. | Codex App Server on Windows listed each isolated preview archive as enabled after extraction. Desktop loaded the original two skills on explicit requests. In the synthetic retry case it skipped Cognitive Guardian with folders alone and read it after project routing was added. |
| Claude Code | Follow the [project setup](../../adapters/claude/README.md). | Claude Code 2.1.186 listed the original two skills in the native session initialization event. Model invocation and behavior remain unverified. |
| ChatGPT or another assistant that can read the files | Attach or provide the selected `SKILL.md` and its `references/shared.md` in a fresh test conversation and state which mode you want. Use a small synthetic example. | Host-specific discovery, behavior, and usage measurements remain to be tested. |

Treat discovery, correct mode selection, and quality of feedback as three separate checks. A skill appearing in a selector establishes discovery. The [evaluation summary](../evaluation/preview-results.md) distinguishes how the skill was supplied in each reported run.

Host instructions and account policies still apply. Use a test checkout for the first exercise and leave host-wide settings under your control.

## Portable text

See the [prompt menu](../../prompts/README.md) for ChatGPT, Claude, Gemini, Copilot and local clients. DeepSeek, Grok and other instruction-following chats can be evaluated with the same plain-text protocol. No native integration or live response check is implied for these platforms. Without installation the assistant follows the supplied text within the conversation. It has no guaranteed access to tools, documents, past sessions or a context meter.
