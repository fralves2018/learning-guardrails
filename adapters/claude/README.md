# Claude Code project setup

Use a disposable checkout. Copy each desired [skill folder](../../README.md#how-it-works) into `.claude/skills/`. Keep each folder name and its `references/shared.md`. Review existing local changes before upgrading.

Start a new session. Try `/adaptive-tutor Help me practice a boundary check` or `/cognitive-guardian Give me a direct answer` for the skill installed. For the additional skills, try `/knowledge-tracker Compare my two attempts` or `/delegation-controller Help me split the work`. Verify the reply and the loaded reference separately. A project-wide AGENTS.md is unnecessary for these individual tests.

See [Claude Code skills](https://code.claude.com/docs/en/skills) for discovery details. These instructions describe the layout. Model behavior requires a separate run.

## Claude chat

If installation is unavailable, paste [universal.txt](../../prompts/universal.txt) with your request into a new conversation. For supported Claude accounts, see [using skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude). The prompt collection ZIP contains plain text files. Upload only individual skill packages to a skill installer.
