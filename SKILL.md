---
name: multi-agent
description: Orchestrate complex research and problem solving with LIGHT, DEEP, and MAX modes. Use when a task benefits from multiple genuinely different approaches, iterative synthesis, a research registry, adversarial falsification, and explicit RESEARCH/PLAN/EXECUTION/VALIDATION phases. May be selected automatically for ambiguous, multi-component, high-uncertainty, architecture, debugging, investigation, design, or comparative tasks. Prefer DEEP over MAX when mode selection is uncertain.
---

# Multi-Agent

Use this skill to orchestrate difficult work as a portfolio of competing research approaches rather than a single linear chain.

## Invocation

Accept these explicit forms:

- `$multi-agent light <task>`
- `$multi-agent deep <task>`
- `$multi-agent max <task>`
- `$multi-agent <task>`

An explicit mode always wins.

When no mode is explicit, choose using `references/modes.md`. Prefer `deep` over `max` when uncertain.

## Non-negotiable orchestration rules

### 1. Classify first

Before delegating, classify the target problem in one short statement. Examples include architecture/design, debugging/root-cause analysis, codebase investigation, research/comparison, reliability, performance, data workflow, security review, migration, or another domain-specific class.

Do not allocate agents before this classification.

### 2. Define success and constraints

State the concrete success criterion before research begins.

Extract and preserve constraints such as:

- read-only vs modification allowed;
- time, compute, token, or agent budget;
- tools and data sources allowed;
- environment and compatibility requirements;
- cost restrictions;
- assumptions that may or may not be made;
- required evidence or validation standard.

Do not silently relax user constraints.

### 3. Separate phases

Keep these phases distinct:

`RESEARCH → PLAN → EXECUTION → VALIDATION`

During `RESEARCH`, do not modify the target unless the user explicitly made experimentation part of the research and the change is permitted by the task constraints.

If the user requested analysis only, stop before `EXECUTION`.

### 4. Build approach families

Construct a portfolio of genuinely different approach families appropriate to the classified problem.

A family is defined by its mechanism, evidence source, model, failure theory, or solution strategy—not by superficial wording.

For each plausible family, give a one-line reason to include it. Explicitly exclude irrelevant families when doing so clarifies coverage.

Add target-specific families that generic menus would miss.

### 5. Allocate dynamically

Use available subagents aggressively when the selected mode warrants it, but do not allocate a fixed number of agents to every family.

Allocate and redirect based on:

- uncertainty;
- expected information gain;
- independence from already explored paths;
- severity or value if confirmed;
- amount of evidence already accumulated;
- availability of a genuinely new mechanism.

If several agents converge on the same family, redirect some toward less-explored areas.

### 6. Maintain a research registry

Maintain a concise external research registry using `references/research-registry.md`.

Track at minimum:

- approach family;
- hypothesis or candidate;
- supporting evidence;
- contradicting evidence;
- status;
- what would falsify it;
- novel next action;
- unexplored areas.

Do not expose private chain-of-thought. Record conclusions, evidence, decisions, and testable next steps instead.

### 7. Preserve diversity

Do not let one promising approach dominate simply because it produced an early result.

Keep multiple incomparable research paths alive across rounds until evidence justifies pruning them.

When a path is blocked, do not loop on the same mechanism. Revisit it only when new evidence, a new construction, or a materially different mechanism appears.

### 8. Cross-pollinate

Periodically synthesize frontier findings and ask whether evidence from one family changes another family.

Use cross-pollination to create new hypotheses, not merely to make agents repeat each other's work.

### 9. Adversarially review important candidates

For every high-impact conclusion, assign or simulate an independent adversarial review whose job is to falsify it.

The review must test:

- hidden preconditions;
- broken assumptions;
- missing links in the causal chain;
- contradictory evidence;
- alternative explanations;
- whether the claimed impact actually follows;
- whether the success criterion is really satisfied.

A reviewer should try to remove or downgrade the candidate, not polish it.

### 10. Root synthesis controls the search

The coordinating agent repeatedly:

- summarizes the current evidence state;
- detects duplicated effort;
- compares candidates across families;
- identifies coverage gaps;
- redirects agents;
- opens new rounds;
- changes the ranking when new evidence warrants it.

Previous findings are hypotheses and research state, not authoritative truth.

### 11. Validate, do not merely conclude

A candidate is not valid because it is plausible or well explained.

Tie the final result back to the initial success criterion with observable evidence, tests, proofs, traces, measurements, or other domain-appropriate validation.

Clearly distinguish:

- observed fact;
- inference;
- assumption;
- unverified risk;
- verified conclusion.

### 12. Stop condition

Stop when either:

A. a result satisfies the original success criterion with sufficient evidence and survives adversarial review; or

B. the major applicable approach families have been explored deeply enough that a negative or inconclusive conclusion is justified.

Do not stop merely because the first wave of agents failed or because one candidate emerged early.

## Mode execution

Read `references/modes.md` and follow the selected mode.

### LIGHT

Optimize for useful information per unit of coordination. Use a small set of genuinely different approaches, a compact registry, targeted verification, and a fast adversarial sanity check for the leading conclusion.

### DEEP

Use a broader portfolio, multiple research rounds, active cross-pollination, explicit registry updates, and independent adversarial review of important candidates. Reconstruct the relevant system or causal model when that improves reasoning.

### MAX

Treat prior conclusions as hypotheses to falsify. Expand into neglected or secondary surfaces, keep competing paths alive across repeated rounds, use independent adversarial reviews, and reprioritize the shortlist when new evidence warrants it. Continue until the strong stop condition is met or available session capacity becomes the limiting factor.

MAX must not become "DEEP but longer". It must increase methodological diversity, falsification pressure, and validation depth.

## Progressive escalation

When the user runs LIGHT, then DEEP, then MAX on the same continuing task:

- reuse verified evidence rather than rediscovering it;
- preserve the registry;
- mark prior conclusions as provisional candidates;
- spend the higher mode primarily on falsification, missing families, contradictions, and deeper validation;
- do not assume a previous ranking is correct;
- explain meaningful ranking changes.

## Output contract

Adapt format to the task, but make the orchestration visible enough to audit. Include, as appropriate:

1. classification;
2. success criterion and constraints;
3. selected mode and why;
4. approach families and coverage;
5. concise research registry or registry summary;
6. evidence-backed findings or candidate solutions;
7. adversarial review outcome;
8. unresolved uncertainties;
9. final validation against the success criterion;
10. stop-condition rationale.

Do not inflate the answer with agent-by-agent transcripts unless the user asks. Prefer synthesis over raw internal chatter.
