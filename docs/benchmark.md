# Anonymized behavioral benchmark

## Goal

Test whether `LIGHT`, `DEEP`, and `MAX` change the **method of research**, rather than merely producing progressively longer answers.

The target was a complex private Python codebase. The product name, repository, paths, and concrete findings are intentionally excluded from this public repository.

Candidate findings are represented as `A`, `B`, `C`, and `D`.

## Constraint

The evaluation was read-only. The agent was asked to identify the most important structural or operational blockers, support them with concrete evidence, explain realistic failure scenarios, propose minimum remediations, and describe verification.

## Progressive run

The modes were executed sequentially in a continuing research context:

```text
LIGHT
  ↓
DEEP
  ↓
MAX
```

This matters: the benchmark measures **progressive escalation**, not isolated mode performance.

## LIGHT observation

LIGHT converged on three leading candidates:

```text
A / B / C
```

Behavior observed:

- direct repository analysis;
- concrete evidence collection;
- a small number of behavioral probes;
- severity and scenario reasoning;
- minimum fixes and verification criteria;
- relatively fast convergence.

Interpretation: useful first-pass investigation with bounded orchestration.

## DEEP observation

DEEP retained the same high-level shortlist but changed the research process.

Behavior observed:

- reconstruction of a broader end-to-end system path;
- examination of parallel/alternative paths;
- additional candidates outside the top three;
- comparison of those candidates against the current shortlist;
- adversarial review attempting to replace a leading candidate;
- explicit explanation of why alternatives remained below the top tier.

Interpretation: DEEP added **model reconstruction, comparative search, and stronger challenge pressure**, not only detail.

## MAX observation

MAX explicitly resumed from the previous blockers as hypotheses to falsify rather than settled conclusions.

It expanded research into previously secondary families, including categories such as composition/bootstrap, fault models, isolation, supply-chain concerns, gate semantics, and test completeness.

The resulting abstract progression was:

```text
Before MAX: A / B / C
New candidate: D
Adversarial comparison: C vs D
After MAX: A / B / D
C retained as next-ranked candidate
```

Interpretation: MAX changed the ranking after new evidence. This is the strongest behavioral signal that mode escalation was methodological rather than cosmetic.

## What we consider a behavioral pass

The progressive test showed:

- meaningful differentiation among modes;
- preservation of prior research state;
- prior conclusions treated as falsifiable;
- exploration of under-covered families;
- adversarial comparison;
- reprioritization rather than confirmation-only behavior;
- explicit stop-condition reasoning.

## What remains unproven

The final reports demonstrate the **effects** of orchestration, but they do not independently instrument the exact subagent topology or prove how many agents handled each family.

The progressive test also cannot establish:

```text
MAX > DEEP > LIGHT
```

as an isolated causal claim, because DEEP inherited LIGHT context and MAX inherited both.

## Recommended controlled benchmark

Run three clean sessions against the same frozen target and prompt:

```text
Session A: $multi-agent light <same task>
Session B: $multi-agent deep  <same task>
Session C: $multi-agent max   <same task>
```

Do not expose one session's results to another.

Measure:

| Metric | Purpose |
|---|---|
| unique approach families | diversity |
| overlap of leading findings | convergence |
| validated novel findings | useful discovery |
| falsified candidates | challenge quality |
| unsupported claims | false-positive pressure |
| evidence depth | defensibility |
| rounds / subagent calls | coordination cost |
| elapsed time / token use | efficiency |
| ranking changes after review | willingness to update |

A strong MAX result should justify its extra cost through additional validated information, better falsification, or stronger confidence—not answer length.
