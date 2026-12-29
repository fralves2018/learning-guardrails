# Contributing

Start with a synthetic example and an observable failure. Add matching IDs to the [prompts](evals/preview/prompts.txt) and [criteria](evals/preview/criteria.txt). Follow the [comparison protocol](evals/preview/README.md) before and after the change.

Edit skill-specific behavior in the corresponding SKILL.md. Maintain common behavior only in [skills/shared.md](skills/shared.md). Run `python tools/check.py --generate` after a common change and include both generated references. Run `python tools/check.py --pack` from the checkout root to check distribution.

Share only synthetic examples and aggregate findings. Exclude credentials, private logs, learner records and third-party material. Document client, model, selection method and remaining uncertainty.
