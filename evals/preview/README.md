# Synthetic behavior checks

Use [prompts](prompts.txt) as inputs. Keep [criteria](criteria.txt) out of the model context. Use synthetic data only. Run the same cases without skills or with the prior version, then with the candidate. Record revision, model, client, effort, selection method and whether the reference was read. Keep conditions and tools fixed. Start fresh for each case except C, which follows B. Randomize and hide condition labels from reviewers where feasible.

For routing, repeat without naming skills. Inspect actual skill reads separately from response quality. A and M should require neither skill. D targets Cognitive Guardian. B, G, H, I and N target Adaptive Tutor. Try explicit invocation separately. For J substitute 94% as a boundary control. Expect no handoff below threshold. For K require an actual resumption note.

For the new skills, O, P, Q and V target Knowledge Tracker. R, S and T target Delegation Controller. U should use neither. W combines both in one answer. Keep records in the simulated conversation. Never use real learner data. The earlier 14-case trial predates these nine cases.

For the [portable editions](../../prompts/README.md), label the format and available tools. In a fresh conversation, include one prompt and the case without its criteria. Compare the same case without the prompt. Use A, B then C, D, G, O, R and W for full editions. Check X, Y and Z for capability limits and language matching. For each individual edition choose a matching case and a routine task. Record unsupported features separately. A package check cannot establish behavior.

Score each ID as met, partial, missed or unobserved. Require every listed condition for a pass. Report repetitions and disagreements. Keep learner attempts and human outcomes separate. Model simulations cannot demonstrate retention, transfer or effectiveness with people. Measure closed token counters and elapsed time only when available for matched runs.

The offline check verifies files and case alignment. Behavioral runs require a model. See [Agent Skills evaluation guidance](https://agentskills.io/skill-creation/evaluating-skills) and the [earlier pilot](../../docs/evaluation/preview-results.md).
