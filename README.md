# Learning Guardrails

**English** · [Português (Brasil)](translations/pt-BR/README.md)

**Choose what to delegate to AI and what to practice yourself.**

Learning Guardrails brings four portable [Agent Skills](https://agentskills.io/what-are-skills) to everyday work. Get a direct answer, ask for a hint, or test your judgment on a fresh problem.

[Quick start](#quick-start) · [Choose a skill](#how-it-works) · [Evaluation](#evidence-and-token-use) · [0BSD license](#license)

## One problem, three ways to work

Suppose a checkout failed once and succeeded on retry.

| Your request | Example response |
| --- | --- |
| “Give me the conclusion.” | The retry succeeded. The cause of the first failure is still unknown. |
| “Give me one hint.” | You have two attempts with different outcomes. What would you compare first? |
| “Help me divide the work.” | I'll organize the evidence from both attempts. You choose which hypothesis to investigate. |

These examples illustrate how the assistant can adapt to your goal. You can switch to a direct answer at any point.

## Quick start

Install the four skills from [GitHub](https://github.com/fralves2018/learning-guardrails) using **one method per client**. You need read access to the repository. Private repositories require an authenticated Git client. Skip manual copies if you install the plugin.

### Codex CLI

Run in a terminal with a version of Codex that supports plugin marketplaces.

```sh
codex plugin marketplace add fralves2018/learning-guardrails
codex plugin add learning-guardrails@learning-guardrails-marketplace
```

### Claude Code

Run these commands inside Claude Code.

```text
/plugin marketplace add fralves2018/learning-guardrails
/plugin install learning-guardrails@learning-guardrails-marketplace
```

### GitHub Copilot CLI

```sh
copilot plugin install fralves2018/learning-guardrails
```

### Gemini CLI

```sh
gemini extensions install https://github.com/fralves2018/learning-guardrails
```

### Other clients supporting Agent Skills

Use the [Skills CLI](https://github.com/vercel-labs/skills) to list the skills first. The second command installs at user scope for the agents you select. Omit `--global` for project scope.

```sh
npx skills add fralves2018/learning-guardrails --list
npx skills add fralves2018/learning-guardrails --global --skill '*'
```

### Chat without a plugin installer

Paste [universal.txt](prompts/universal.txt) in a new chat and append your task. See the [prompt menu](prompts/README.md) for compact, system and single-role versions.

## Try it

Start a fresh session. Check that the client lists the four skills below. Select Adaptive Tutor for guided practice. Use the same facts for two different requests.

- **Direct:** “Return the number of distinct attendees only. There are 10 entries and exactly one duplicate.”
- **Guided:** “Help me check whether summing two lists could count someone twice. Let me choose the first check.”

See [platform notes](docs/compatibility/platforms.md) for tested configurations. The [Codex](adapters/codex/README.md) and [Claude Code](adapters/claude/README.md) guides also cover manual installation as a fallback.

## How it works

| Your goal | Skill | What it does |
| --- | --- | --- |
| Check a claim | [Cognitive Guardian](skills/cognitive-guardian/SKILL.md) | Separates observations from possible causes and identifies missing evidence. |
| Practice or test your understanding | [Adaptive Tutor](skills/adaptive-tutor/SKILL.md) | Offers a focused hint during practice and waits for your attempt during assessment. |
| Review progress | [Knowledge Tracker](skills/knowledge-tracker/SKILL.md) | Compares attempts, accounts for help received and identifies gaps. |
| Decide who does what | [Delegation Controller](skills/delegation-controller/SKILL.md) | Divides work while keeping the decisions you reserve for yourself. |

The five modes are **execution**, **supervision**, **collaboration**, **learning** and **assessment**. You decide whether to accept guided practice.

### Shared safeguards

- **Evidence.** For factual teaching, the assistant should cite two independent sources when available, flag a single source and withhold unsupported claims. For a project observation, it should point to the relevant file or run.
- **Learning records.** Use only evidence you supply or authorize. Notes stay in the conversation unless you authorize separate storage. The skills provide no database and launch no agents.
- **Continuity.** At a measured 95% context usage or higher, the assistant should prepare a checkpoint. If an automatic transition is unavailable or unauthorized, it should provide a manual handoff. Without a reliable meter, it should disclose that limitation.

These instructions guide the assistant. Selection and behavior depend on the host and model.

## Evidence and token use

**Preview status.** Codex discovered all four skills in isolated folders. Cognitive Guardian and Adaptive Tutor also have behavior checks in Codex Desktop on Windows. Knowledge Tracker and Delegation Controller have packaging and discovery checks only.

An earlier pilot evaluated the original two skills before the current packaging and teaching changes. The evaluator could see which condition produced each response.

| Condition | Turns meeting all behavior criteria |
| --- | ---: |
| Learning Guardrails | 7 of 8 |
| No skill supplied | 4 of 8 |
| Third-party tutoring skill | 4 of 8 |

Every condition completed the direct scheduling task. In the two pilot tasks, Learning Guardrails used about **3.9% to 4.4% more total tokens** than the control. These small trials measured assistant behavior. They do not establish better retention, independent performance or comparable costs elsewhere. See the [evaluation summary](docs/evaluation/preview-results.md) for the protocol, model and counts.

Try the skills with a fictional example. For feedback, describe the prompt, the mode you requested, and what the assistant did. Share aggregate token counts when available.

## Verification and distribution

Run `python tools/check.py` with Python 3.10+ for offline checks. Add `--pack` to build four independent skill ZIPs and `dist/learning-guardrails-prompts.zip`. Extract a skill into the project skill directory or open the text collection and copy one prompt. See the [test protocol](evals/preview/README.md), [change history](CHANGELOG.md) and [contribution guide](CONTRIBUTING.md).

## Plugin compatibility

The [installation commands](#quick-start) all use the same four folders. The repository uses [Agent Plugins](https://agent-plugins.org/) at the root, with client metadata for [Codex](https://developers.openai.com/plugins/build/plugins), [Claude Code](https://code.claude.com/docs/en/plugin-marketplaces), [Copilot CLI](https://docs.github.com/en/copilot/reference/cli-plugin-reference) and [Gemini CLI](https://geminicli.com/docs/extensions/reference/). The repository AGENTS.md applies to work in this checkout. Plugin installation alone does not distribute that file as global instructions. Manifest checks do not verify installation or automatic selection on a client.

## License

Original material is available under the [BSD Zero Clause License (0BSD)](https://opensource.org/license/0bsd). See the [license terms](LICENSE). Attribution is optional. External materials retain their own terms.
