---
name: multi-agent
description: Orchestrate complex, uncertain research, design, debugging, analysis, and decision tasks with dynamically allocated subagents pursuing distinct approach families. Use when independent exploration and adversarial verification add value; do not use for simple, linear tasks where delegation would only add overhead.
---

# Multi-Agent Orchestration

Act as the root agent. Use subagents as a coordinated research team, not as a source of redundant answer variants. Preserve genuinely different hypothesis or solution families long enough to test them, share consequential discoveries without collapsing every line into the same view, and keep responsibility for strategy, permissions, synthesis, and the final claim.

Use only collaboration capabilities actually available in the environment. Never describe simulated roles as real agents or claim tests, execution, or review that did not occur. Respect the user's scope and all existing approval boundaries; delegation does not grant new permissions.

## Select the mode

Honor an explicit `light`, `deep`, or `max` modifier. Otherwise choose after classifying the task:

- `light`: the default for bare `$multi-agent ...` and for automatic selection. Use for focused verification or cheap investigation, especially when the target, candidates, prior findings, or relevant tests are already known.
- `deep`: structured multi-agent investigation. Select automatically only when strong, concrete signals show that `light` cannot cover the necessary uncertainty, independent lines, or validation depth.
- `max`: exhaustive adversarial orchestration. Use only when the user explicitly invokes `$multi-agent max ...`; never select it automatically.

When uncertain, select `light`. Read [references/modes.md](references/modes.md) for the selected mode before allocating agents, and obey its budgets as constraints rather than targets. Never change modes automatically: recommend a different mode when warranted, but require a new explicit user invocation to use it. If classification shows the task is simple, solve it directly unless the user explicitly requested multi-agent work.

## Establish the research frame

Before delegation, record a compact internal frame:

1. Classify the problem: nature, domain, requested outcome, system or surfaces involved, uncertainty, known evidence, and missing information.
2. Define observable success: mandatory and desirable outcomes, exclusions, completion criteria, and validation signals.
3. Identify relevant constraints: runtime, hardware, languages, frameworks, budget, time, compatibility, dependencies, APIs, tools, security, privacy, cost, and permitted assumptions.
4. Separate the task into `RESEARCH`, `PLAN`, `EXECUTION`, and `VALIDATION`. Exploration alone does not authorize project modification. Implement only when the user's request includes implementation.

Do not assume a solution before this frame is clear enough to distinguish evidence from preference.

## Build approach families

Create only the number of conceptually different approaches or investigative hypotheses allowed by the selected mode. A family differs in its underlying mechanism, not merely configuration or wording. For each family, state internally:

- why it is included and what hypothesis it tests;
- its potential advantage;
- its principal risk or disqualifier;
- what evidence could support or refute it.

Adapt the portfolio to the actual problem; do not force generic checklists. Maintain more than one live family when uncertainty warrants it, but do not create agents merely because capacity exists.

## Allocate and coordinate agents

Give each agent a bounded, distinct objective, the minimum necessary context, the expected evidence or artifact, and relevant scope constraints. Useful roles include explorer, researcher, implementer, debugger, verifier, critic, adversarial reviewer, and specialist synthesizer; roles are chosen for the current need, not filled mechanically.

Allocate dynamically:

- open a line when it tests a materially different mechanism or resolves a consequential unknown;
- add depth to a line only when new evidence, a new mechanism, or independent validation can change the decision;
- reassign an agent if its work duplicates another line without adding evidence;
- stop a line when it violates constraints, is refuted, becomes dominated, or has low marginal value;
- retain the root agent for cross-line synthesis and final judgment.

Keep an internal research registry using [references/research-registry.md](references/research-registry.md). Before repeating a failed path, require a concrete change: new evidence, hypothesis, mechanism, implementation, information, or verification method.

## Run adaptive research rounds

After meaningful agent results, pause and synthesize within the selected mode's round budget:

- confirmed facts, unresolved questions, and confidence;
- excluded and still-live families;
- duplicate work, conflicting evidence, and new paths;
- the next highest-value verification or implementation step;
- lines to expand, combine, reassign, or terminate.

Share discoveries across agents when they can invalidate assumptions, improve a design, connect families, or expose a hybrid. Preserve independent reasoning where early sharing would cause convergence.

For every important candidate conclusion, perform the adversarial review required by the selected mode. The reviewer must first try to refute the candidate as wrong, incomplete, fragile, noncompliant, assumption-dependent, unverified, overcomplicated, or inferior. It should report why refutation failed if the candidate survives. In `light`, review only concrete candidates already found and do not reopen the full problem or create a ritual review when none exists.

## Validate and stop

A persuasive answer is not validation. Use the strongest proportionate evidence available: real execution, tests, benchmarks, lint, type checks, integration or end-to-end tests, observed behavior, primary technical sources, or domain-appropriate evidence. Keep `verified fact`, `inference`, `hypothesis`, and `design judgment` distinct.

Stop when either:

- a candidate satisfies the success criteria and has adequate independent evidence; or
- the main plausible families have been explored enough to support a negative result or a reasoned choice.

In `deep` and `max`, do not stop merely because the first round failed, one agent found nothing, the first idea looks adequate, or the task became difficult. In `light`, stop at its economic stop condition even when further work could help; never continue by silently adopting a larger mode. Also avoid infinite research: estimate whether another permitted round could realistically change the conclusion and stop when marginal value is too low.

## Report to the user

Keep agent logs and the full registry internal unless requested. For `light`, prefer a short report containing verdict, decisive evidence, failures, confidence, and what was not verified. For `deep` and `max`, report the useful synthesis: selected mode, classification, success criteria, families explored, decisive evidence, rejected alternatives, result, validation performed, confidence, and material open questions. State unavailable capabilities and unexecuted checks plainly.
