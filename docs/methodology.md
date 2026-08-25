# Methodology

`multi-agent` is a meta-skill: it does not encode a domain-specific answer. It encodes **how to organize a difficult search**.

## Problem the skill targets

Adding agents does not automatically add diversity. Common failure modes include:

- several agents exploring the same underlying idea;
- early anchoring on the first plausible explanation;
- confirmation-oriented follow-up;
- repeated work on a blocked path;
- conclusions that are never independently challenged;
- stopping after the first wave instead of using its results to open a better second wave.

The skill addresses these failure modes with portfolio search, explicit state, adversarial review, and repeated root-agent synthesis.

## Orchestration loop

```text
1. CLASSIFY
2. DEFINE SUCCESS + CONSTRAINTS
3. CREATE APPROACH FAMILIES
4. ALLOCATE RESEARCH DYNAMICALLY
5. UPDATE REGISTRY
6. SYNTHESIZE
7. ADVERSARIAL REVIEW
8. FALSIFY / PRUNE / OPEN NEW FAMILIES
9. REPEAT AS MODE REQUIRES
10. VALIDATE AGAINST ORIGINAL SUCCESS CRITERION
```

## Approach families

An approach family is a distinct mechanism or model, not a prompt variation.

For a debugging task, families might include:

- state corruption;
- concurrency/order-of-events;
- dependency/version behavior;
- input-contract mismatch;
- environment/configuration;
- observability or measurement error.

For architecture, they might include:

- centralized orchestration;
- event-driven composition;
- workflow/state-machine models;
- actor or queue-based designs;
- managed service vs local control plane.

The exact portfolio is generated from the target, not from a fixed checklist.

## Root-agent role

The root agent is a research director, not merely another worker. Its job is to:

- maintain global coverage;
- detect duplicated effort;
- compare evidence quality;
- move capacity to underexplored families;
- decide which candidates deserve falsification;
- open new rounds when discoveries change the search space;
- prevent the current best answer from becoming an unquestioned assumption.

## Adversarial review

Adversarial review is not stylistic criticism. The reviewer attempts to show that the candidate does **not** satisfy the claimed chain.

Useful attacks include:

- a precondition is unreachable;
- a control exists earlier in the path;
- the evidence demonstrates correlation but not causation;
- the claimed impact depends on an unstated configuration;
- the candidate solves a symptom rather than the root cause;
- an alternative explanation fits the evidence better.

A candidate that survives becomes more trustworthy. A candidate that fails saves downstream implementation cost.

## Progressive escalation

LIGHT, DEEP, and MAX can be used independently, but they are also designed to compose sequentially.

In a continuing session:

```text
LIGHT = map the terrain
DEEP  = reconstruct and challenge the model
MAX   = falsify the current model and search neglected terrain
```

This turns prior work into reusable research state rather than disposable prose.
