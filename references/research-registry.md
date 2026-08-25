# Research registry

The registry is a compact, auditable map of the search. It exists to prevent duplicated effort, invisible assumption drift, and premature convergence.

Do **not** record private chain-of-thought. Record externally useful research state: hypotheses, evidence, decisions, and next tests.

## Recommended entry

```text
ID: F3-H2
Family: <mechanism / approach family>
Hypothesis: <testable candidate>
Status: OPEN | SUPPORTED | FALSIFIED | BLOCKED | DEFERRED | VERIFIED
Evidence for:
  - <fact, trace, code location, measurement, source>
Evidence against:
  - <contradiction or failed precondition>
Would falsify:
  - <specific observation>
Novel next action:
  - <new test or research step>
Confidence: LOW | MEDIUM | HIGH
```

## Family-level registry

Also maintain a lightweight portfolio view:

| Family | Why it matters | Coverage | Best candidate | Status | Next move |
|---|---|---|---|---|---|
| F1 | distinct mechanism | partial | H1 | open | inspect boundary |
| F2 | independent failure model | strong | H3 | supported | adversarial review |
| F3 | secondary surface | low | none | unexplored | allocate agent |

## Rules

- Group by mechanism, not wording.
- Merge duplicate hypotheses.
- Preserve falsified candidates long enough to prevent accidental rediscovery.
- A `BLOCKED` path may only be reopened with a materially new mechanism or new evidence.
- When a new finding changes another family, record the cross-link.
- Keep confidence separate from severity or desirability.
- A high-impact candidate requires adversarial review before `VERIFIED`.
- At the end of each round, identify the most underexplored relevant family.
