# Operating modes

The mode controls **research intensity and orchestration**, not simply answer length.

## Selection precedence

1. An explicit `light`, `deep`, or `max` always wins.
2. If no mode is given, infer from the task.
3. If uncertain between `deep` and `max`, choose `deep`.
4. Escalate only when the expected information gain justifies the coordination cost.

## LIGHT

Use LIGHT when the task is bounded, locally inspectable, reversible, or primarily needs a strong first pass.

Expected behavior:

- classify the problem;
- define success and constraints;
- open a small number of genuinely different approach families;
- keep a compact registry;
- perform targeted evidence checks;
- adversarially sanity-check the leading result;
- stop quickly once the success criterion is met.

LIGHT should not become a single unchallenged linear answer.

## DEEP

Use DEEP when the task spans components, has ambiguous root causes, contains multiple plausible architectures, or benefits from nontrivial comparison.

Expected behavior:

- reconstruct the relevant system, causal, or dependency model when useful;
- maintain several independent approach families;
- allocate subagents dynamically;
- run more than one synthesis/research round when evidence changes the search;
- maintain an explicit research registry;
- cross-pollinate findings;
- adversarially review important candidates;
- compare leading candidates against alternatives before convergence.

DEEP should produce **broader and more defensible reasoning**, not merely more prose.

## MAX

Use MAX for unusually difficult, high-uncertainty, high-impact, or explicitly exhaustive investigations where the cost of missing a non-obvious path is high.

Expected behavior:

- begin from existing findings when available, but treat them as hypotheses to falsify;
- deliberately search underexplored and secondary surfaces;
- preserve incomparable research paths across repeated rounds;
- redirect duplicated agent effort;
- run independent adversarial reviews;
- look for intermediate mechanisms or chains that connect otherwise separate findings;
- challenge the current shortlist and allow rankings to change;
- validate the final chain end-to-end;
- stop only on a strong success/coverage condition or an explicit session-capacity limit.

MAX must not be "DEEP with more tokens". The differentiator is **diversity + falsification + repeated synthesis + stronger validation**.

## Automatic selection examples

### Prefer LIGHT

- explain a bounded subsystem;
- compare two obvious implementations;
- diagnose a localized failure with strong logs;
- perform a first-pass code review.

### Prefer DEEP

- identify architectural blockers across a repository;
- trace a hard cross-component bug;
- choose among several system designs;
- investigate why tests pass while production behavior fails;
- perform a multi-source technical comparison.

### Prefer MAX

- investigate a failure with several competing causal models and weak evidence;
- audit a large system where hidden interactions are likely;
- perform an explicitly exhaustive design or reliability challenge;
- falsify a prior DEEP conclusion before a high-impact decision.
