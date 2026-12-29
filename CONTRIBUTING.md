# Contributing

For every release that changes a skill, bump the version to the same new value in `plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json` and `gemini-extension.json`.

Start with a synthetic example and an observable failure. Add matching IDs to the [prompts](evals/preview/prompts.txt) and [criteria](evals/preview/criteria.txt). Follow the [comparison protocol](evals/preview/README.md) before and after the change.

Edit skill-specific behavior in the corresponding SKILL.md. Maintain common behavior only in [skills/shared.md](skills/shared.md). Run `python tools/check.py --generate` after changing a skill, common rules or project routing. Include generated references and [portable prompts](prompts/README.md). The compact version selects excerpts in `tools/render_prompts.py`. Review each trigger before editing an excerpt. Run `python -m unittest discover -s tools` to check standalone use and regeneration. Run `python tools/check.py --pack` from the checkout root to check distribution.

Share only synthetic examples and aggregate findings. Exclude credentials, private logs, learner records and third-party material. Document client, model, selection method and remaining uncertainty.
