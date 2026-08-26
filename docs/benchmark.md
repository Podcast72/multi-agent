# Anonymized behavioral benchmark

## Goal

Evaluate whether `LIGHT`, `DEEP`, and `MAX` change the **method of research** rather than simply producing progressively longer answers.

The target was a complex private Python codebase.

Product name, repository name, local paths, proprietary symbols, and concrete implementation details are intentionally excluded.

## Progressive evaluation

The initial behavioral evaluation used:

    LIGHT
      ↓
    DEEP
      ↓
    MAX

The sessions shared continuing research context.

Therefore this measures **progressive research escalation**, not isolated causal superiority among modes.

## LIGHT observation

LIGHT produced an initial evidence-backed shortlist.

Observed behavior:

- direct inspection;
- targeted behavioral probes;
- concrete supporting evidence;
- rapid convergence;
- validation criteria.

Interpretation:

LIGHT was effective as a bounded first-pass investigation.

## DEEP observation

DEEP reused the existing research state rather than starting again.

Observed behavior:

- broader system reconstruction;
- additional independent approach families;
- comparison of alternative candidates;
- explicit adversarial review;
- stronger explanation of why some candidates remained below the leading tier.

Interpretation:

DEEP changed the research method through broader modeling and comparison.

## MAX observation

MAX treated previous conclusions as hypotheses to falsify rather than authoritative findings.

Observed behavior:

- exploration of previously secondary surfaces;
- preservation of competing candidates;
- adversarial comparison;
- discovery of a new candidate;
- reprioritization of the leading shortlist;
- explicit stop-condition reasoning.

Interpretation:

MAX demonstrated willingness to update the research state instead of simply confirming previous work.

## What the progressive benchmark supports

The evaluation provides evidence for:

- meaningful behavioral differentiation between modes;
- preservation of research state;
- falsification of prior conclusions;
- exploration of under-covered families;
- adversarial comparison;
- reprioritization after new evidence;
- explicit validation and stop conditions.

## What it does not prove

Because the modes ran sequentially:

    MAX > DEEP > LIGHT

cannot be claimed as an isolated causal result.

A controlled comparison requires separate clean sessions with identical starting conditions.

## Recommended controlled benchmark

Run:

    Session A: $multi-agent light <same task>
    Session B: $multi-agent deep <same task>
    Session C: $multi-agent max <same task>

Do not expose results from one session to another.

Useful metrics include:

| Metric | Purpose |
|---|---|
| unique approach families | research diversity |
| overlap of findings | convergence |
| validated novel findings | useful discovery |
| falsified candidates | challenge quality |
| unsupported claims | false-positive pressure |
| evidence depth | defensibility |
| subagent calls | orchestration cost |
| research rounds | orchestration cost |
| elapsed time | latency |
| ranking changes | willingness to update |

A more expensive mode should justify its cost with additional validated information, better falsification, or stronger confidence.

## Focused adversarial checkpoint

A second evaluation tested a different use case.

A private Python system had undergone three separate remediation phases.

Each remediation had:

- targeted tests;
- regression tests;
- implementation-level review;
- a green reported result.

A subsequent LIGHT run was used as an independent read-only checkpoint.

The task was deliberately narrow:

**Do not accept the remediation claims. Attempt to falsify them.**

The LIGHT checkpoint found seven concrete classes of regression or bypass that were not covered by the previous suites:

1. authorization scope mismatch;
2. validation/sanitization ordering;
3. alternative authority path;
4. revocation race / TOCTOU;
5. incomplete sensitive-field coverage;
6. sanitizer fail-open;
7. mutable audit/trace state.

No proprietary code, exploit implementation, private path, product identity, or repository identity is included here.

## Lesson: green tests != independent falsification

A green implementation suite demonstrates that the behaviors encoded in those tests pass.

It does not prove that the test model contains every relevant adversarial assumption.

The checkpoint showed the value of using a reviewer whose objective is not to complete the implementation, but to **disprove the claim that the implementation is complete**.

This is one intended role for LIGHT:

    implementation
        ↓
    normal validation
        ↓
    independent LIGHT checkpoint
        ↓
    continue or remediate

## Cost observation

The first LIGHT configuration was methodologically effective but too expansive.

Elapsed wall-clock time alone does not represent total orchestration cost.

Concurrent subagents, repeated delegation, broad repository exploration, and multiple research rounds can amplify compute use.

That observation led to the version 0.2.0 recalibration.

The new principle is:

**LIGHT should limit exploration, not falsification.**

LIGHT therefore preserves adversarial challenge while limiting:

- agent count;
- delegation rounds;
- approach-family count;
- unnecessary repository expansion;
- duplicated work.

If those limits are insufficient, LIGHT stops rather than silently escalating:

    LIGHT_BUDGET_EXHAUSTED
    RECOMMENDED_MODE: DEEP

The user then decides whether to spend the additional research budget.
