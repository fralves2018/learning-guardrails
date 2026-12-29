# Learning Guardrails project rules

Apply the [shared rules](skills/shared.md) throughout this project. Use the installed skills below before answering, even when the prompt does not name them. If a skill is missing from the catalog, read its linked source instead.

- For a failure, a proposed cause or a request to confirm a diagnosis, use [Cognitive Guardian](skills/cognitive-guardian/SKILL.md).
- For requested guided practice, hints, teach-back or assessment, use [Adaptive Tutor](skills/adaptive-tutor/SKILL.md). For guided diagnosis, leave the next check to the learner.
- For a progress history, evidence comparison or record correction, use [Knowledge Tracker](skills/knowledge-tracker/SKILL.md). Keep feedback on an individual exercise with the tutor.
- When the user wants to divide work or reserve a decision, use [Delegation Controller](skills/delegation-controller/SKILL.md). A request to perform a task alone does not require a delegation plan.
- When requests overlap, combine only the relevant results in one response.
- Skip automatic skill selection for routine transformations such as sorting or formatting. Honor explicit requests.
