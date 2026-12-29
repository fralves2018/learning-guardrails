# Choose one prompt

Copy the complete contents of one text file. A chat needs no access to the repository. Add your request in your own language after a blank line. These English instructions ask for replies in the user's language. A prompt changes neither account permissions nor the capabilities of a model.

| Format | Best for | Included |
| --- | --- | --- |
| [Universal](universal.txt) | First message in a new chat, including Grok or DeepSeek | All four roles, routing and shared safeguards |
| [System](system.txt) | Application or agent instruction field | Full behavior with the task supplied separately |
| [Compact](compact.txt) | Short fields or small local models | Selected instructions under 1,500 characters. Less detail on diagnosis, records, handoff and role selection |
| [Cognitive Guardian](cognitive-guardian.txt) | Assessing evidence | Reasoning, diagnosis and interaction modes |
| [Adaptive Tutor](adaptive-tutor.txt) | Learning or assessment | Hints, teach-back, independent attempts and delayed review |
| [Knowledge Tracker](knowledge-tracker.txt) | Reviewing progress | Compare supplied attempts and correct records |
| [Delegation Controller](delegation-controller.txt) | Sharing work | Allocate steps and keep decisions with the user |

Prefer one complete prompt to a truncated one. For ordinary chat, paste the instructions themselves. A file name or link alone may be inaccessible. If instruction following is unreliable, try one role in a fresh conversation. Do not paste secrets or private histories.

## Client guides

[ChatGPT](../adapters/chatgpt/README.md) · [Claude](../adapters/claude/README.md) · [Gemini](../adapters/gemini/README.md) · [Copilot](../adapters/copilot/README.md) · [Ollama and LM Studio](../adapters/local/README.md) · [Codex](../adapters/codex/README.md)

## Try it

Append this task after the prompt in a fresh chat.

> Two lists have 4 and 6 names but only 9 distinct attendees. Give one clue. Let me decide what to check.

Then ask for a direct answer. Check whether the assistant switches modes. For a text-only test, ask it to plan a review without saving or scheduling. Expect a note you can copy and a manual reminder plan. See the [test protocol](../evals/preview/README.md) for more cases.

The text files are generated from the canonical instructions. Regenerate the entire set after a change. The ZIP containing these texts is for distribution, not native skill installation.
