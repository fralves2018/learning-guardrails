# Preview evaluation and token measurements

The historical counts below predate the standalone archives. For the current [synthetic protocol](../../evals/preview/README.md), three agent simulations covered 14 cases each. The first candidate suggested a checkpoint without providing one when occupancy was unknown. A targeted retest after clarification produced a concrete note and continued normally at 94%. This was a simulated boundary check, with no actual context transfer or human learning measurement.

These are aggregate results from small synthetic exercises on Codex. Token counts describe the complete turns or conversations reported here. Cached input is part of total input. Account billing and usage in new environments may differ.

## Controlled pilot

December 12, 2026. Twelve fresh Codex App Server conversations and 24 assistant turns covered two synthetic tasks and three conditions. Each condition ran twice per task using `gpt-6.2-sol` at medium reasoning effort. The conditions were a control with no skill text supplied, Learning Guardrails, and a third-party tutoring skill. The skill conditions supplied the instructions explicitly. A project agent scored the replies against a fixed rubric with condition labels visible.

Learning Guardrails passed the complete behavior rubric in **7 of 8 turns**, compared with **4 of 8** for the control and **4 of 8** for the third-party condition. Every condition completed the direct scheduling task correctly in both runs.

Each row below is the mean of two completed conversations. Guided attendance practice used three turns. Direct scheduling used one.

| Task | Condition | Cached input | Uncached input | Output | Total tokens | Seconds |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Guided attendance practice | Control | 48,832 | 5,038 | 751 | 54,621 | 19.46 |
| Guided attendance practice | Learning Guardrails | 38,336 | 17,624 | 811.5 | 56,771.5 | 20.75 |
| Direct scheduling | Control | 13,184 | 4,390 | 74.5 | 17,648.5 | 3.26 |
| Direct scheduling | Learning Guardrails | 13,184 | 5,161 | 80 | 18,425 | 2.88 |

The higher total in these paired cases was about **3.9%** and **4.4%**, respectively. The pilot measured how the assistant handled the exercise. Retention, broad reliability, and user productivity need separate evidence.

## Desktop feedback checks

December 13, 2026. In two fresh Windows Codex Desktop conversations using `gpt-6.2-sol` at high reasoning effort, the revised tutor followed the rule for crediting only stated or demonstrated facts and grounding claims about assistance. Both conversations requested the method explicitly and the agent read both skill files through a local catalog.

| Synthetic case | Cached input | Uncached input | Output | Total tokens | Seconds |
| --- | ---: | ---: | ---: | ---: | ---: |
| Inspecting labeled boxes | 96,640 | 21,637 | 823 | 119,100 | 27.4 |
| Interpreting a latency limit | 98,432 | 22,891 | 1,044 | 122,367 | 32.4 |

The desktop totals include tool calls and context carried across model calls. The two prompts and tool activity differ. To run a similar check, tell the tutor which facts you observed, what assistance you received, and give it a plausible but mistaken interpretation of a limit. Check that it corrects the interpretation, grounds its feedback in the facts you supplied, and leaves you a step to try. If you compare versions, use the same prompt and record closed token counters from both runs.
