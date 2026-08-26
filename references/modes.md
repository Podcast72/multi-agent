# Operating Modes

Read only the section for the active mode. Budgets are ceilings, not quotas. Prefer fewer well-separated objectives over filling available capacity.

| Mode | Agents | Rounds | Approach families | Automatic selection |
| --- | --- | --- | --- | --- |
| `LIGHT` | root + max 1 subagent | max 1 delegation round, including focused review | max 2 | yes; default |
| `DEEP` | bounded multiple | multiple when decision-relevant | multiple | only on strong, concrete need |
| `MAX` | aggressive use of available capacity | multiple | broad | never; explicit invocation only |

## LIGHT

Use for focused verification and cheap investigation. Optimize first for low cost, low latency, context reuse, and the shortest path to confirming or falsifying the point.

Hard orchestrative budgets:

- The root agent is always present. Use at most 1 subagent concurrently and at most 1 subagent total.
- Use at most 1 delegation round. A single subagent assignment may include focused exploration and falsification of the concrete candidates it finds; do not start a follow-up delegation cycle.
- Maintain at most 2 genuinely different approach families: normally the main approach and one falsification or review approach. Do not delegate minor variants as separate families.
- Run at most 1 exploratory round and 1 final focused review. The root should perform the review when a second subagent turn would violate the single delegation-round ceiling.

Scope and evidence policy:

- Reuse session analysis, known findings, identified files, existing tests, and available evidence as hypotheses to verify, not as established truth.
- When the target or candidates are known, start with focused static inspection, a relevant existing test, or a micro-probe. Do not automatically scan the whole repository.
- Expand scope only for a concrete dependency exposed by the focused path.
- Avoid massive suites, full repository enumeration, extended benchmarks, and costly subprocesses without a specific decision-changing reason.
- Keep adversarial review limited to concrete candidates already found. The sole subagent may perform it within its original assignment. If there is no concrete candidate, skip ritual review.
- Use only the compact `LIGHT` registry fields defined in [research-registry.md](research-registry.md); do not build verbose histories.

Stop immediately when any of these holds:

1. Evidence is sufficient to confirm or falsify the point.
2. Both allowed approach families are exhausted.
3. The work clearly needs more research than the `LIGHT` budget permits.

For case 3, do not continue or change mode. Return exactly these markers with a brief reason:

```text
LIGHT_BUDGET_EXHAUSTED
RECOMMENDED_MODE: DEEP
```

Keep the output shorter than `DEEP` or `MAX`: verdict, decisive evidence, failures, confidence, and unverified areas.

## DEEP

Use for complex or uncertain ordinary work that has strong, concrete need for structured multi-agent investigation.

- Complete the research frame and define verifiable success criteria.
- Maintain several independent approach families and a research registry.
- Allocate agents dynamically as evidence changes the search.
- Perform at least one consequential cross-pollination step.
- Subject the leading candidate to at least one independent adversarial review.
- Run additional rounds only when they address open questions or can change the choice.
- Validate practically when possible and synthesize the result with evidence and residual uncertainty.

## MAX

Use only when the value and uncertainty justify aggressive exploration.

- Apply rigorous classification, success criteria, and systematic constraint analysis.
- Build a broader portfolio that includes credible non-obvious hypotheses.
- Use the available agent capacity aggressively but never without distinct objectives.
- Keep the research registry current and explicitly guard against premature convergence.
- Cycle through research, root synthesis, targeted cross-pollination, reallocation, and new research.
- Use adversarial reviewers and independent verifiers for consequential candidates.
- Combine families only when evidence supports the hybrid rather than as a compromise by default.
- Require deeper validation and a strong stop condition.

`MAX` means greater conceptual diversity, verification depth, and adaptive rounds. It does not mean a fixed or maximal agent count.

## Mode changes

Never change modes automatically. `LIGHT` may recommend `DEEP`, and `DEEP` may recommend `MAX`, but the change requires a new explicit user invocation. `MAX` is always manual through `$multi-agent max ...`.
