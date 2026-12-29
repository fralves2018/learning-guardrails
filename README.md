# Learning Guardrails

Learning Guardrails is a framework built from four portable Agent Skills for using AI as a work partner and a tutor. Ask for direct execution when you need a result. Choose guided practice when you want to build the ability to solve a similar problem yourself.

**Status: public preview.** The original pair has behavior checks from Codex Desktop on Windows. Knowledge Tracker and Delegation Controller have package and discovery checks only. The project is still evaluating learning outcomes, including retention and transfer.

## Why it exists

An assistant can finish a task while the person using it gets little practice making the decision or diagnosing the problem. Learning Guardrails gives you control over who takes the next step. In guided practice, the assistant gives you room to try and grounds its feedback in the reasoning you actually show.

## How it works

| Skill | What it does |
| --- | --- |
| [Cognitive Guardian](skills/cognitive-guardian/SKILL.md) | Chooses a mode suited to the request, checks claims against the evidence, and distinguishes a plausible cause from a confirmed one. |
| [Adaptive Tutor](skills/adaptive-tutor/SKILL.md) | Gives a focused hint or question, waits for an attempt, and credits only the facts and reasoning the learner demonstrated. It describes prior assistance when the conversation or assessment record supports it. |
| [Knowledge Tracker](skills/knowledge-tracker/SKILL.md) | Compares attempts and corrects learning records using the available evidence. |
| [Delegation Controller](skills/delegation-controller/SKILL.md) | Divides work between the user and the assistant while preserving decisions the user reserves. |

The modes are **execution**, **supervision**, **collaboration**, **learning**, and **assessment**. You can switch modes mid-conversation. A request for the direct answer takes effect immediately.

When the assistant teaches a factual point, it cites at least two independent sources when available. It flags and cites a single source, and withholds a point it cannot substantiate. When reporting what a particular file or run shows, the assistant cites that artifact. It checks a proposed cause against the implementation and observed behavior.

During long sessions, the first measured context occupancy of 95% or more triggers a checkpoint and a visible notice before the move to a fresh conversation. On hosts without automatic handoff, the user receives the checkpoint to resume manually.

## Try it

Use a separate test checkout or a synthetic example. For Codex, follow the [local setup guide](adapters/codex/README.md) and open a new conversation in the test folder. For Claude Code, see the [project setup](adapters/claude/README.md). Each skill folder stands alone. Copy the whole folder, including `references/shared.md`. In a text-only client provide both files together. See the [platform notes](docs/compatibility/platforms.md) for the tested scope.

- **Direct work:** “Use Cognitive Guardian. Return the corrected one-line result. I want direct execution.”
- **Guided practice:** “Use Cognitive Guardian and Adaptive Tutor. Help me investigate this example. Give me one hint and let me choose the next check.”
- **Assessment:** “Give me a similar case. Wait for my attempt before you explain or score it.”
- **Review progress:** “Compare yesterday’s worked example with today’s attempt after one hint. What remains untested? Keep it in chat.”
- **Share work:** “You organize the test results. I want to choose the first investigation and decide whether to release.”

Tracking uses evidence you supply or authorize. It does not create a learner database. Delegation describes responsibilities and does not launch additional agents.

## Evidence and token use

In an earlier local pilot before the current packaging and teaching changes, Learning Guardrails met the full behavior rubric in **7 of 8 turns**. The control met it in **4 of 8**. All tested conditions passed the direct task. In the two pilot tasks, the skills used about **3.9% to 4.4% more total tokens** than the control. The [evaluation summary](docs/evaluation/preview-results.md) includes the token counts, cache breakdown, model, and limits. Use it to compare these runs. Learning outcomes and costs in a different setup need their own measurements.

Try the skills with a fictional example. For feedback, describe the prompt, the mode you requested, and what the assistant did. Share aggregate token counts when available.

## Verification and distribution

Run `python tools/check.py` with Python 3.10+ for offline checks. Add `--pack` for four independent ZIP files in `dist/`. Extract the desired archive into the project skill directory. See the [test protocol](evals/preview/README.md), [change history](CHANGELOG.md) and [contribution guide](CONTRIBUTING.md).

## License and credit

The original material in the public preview is released under the [BSD Zero Clause License (0BSD)](https://opensource.org/license/0bsd). The public checkout includes the full terms in `LICENSE`.

If you want to give credit, cite **Learning Guardrails** and link to the repository. Credit is optional. External references retain their own terms.
