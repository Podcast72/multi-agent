# Examples

## LIGHT — first-pass architectural review

```text
$multi-agent light

Analyze this repository without modifying files. Identify the three most important architectural risks preventing reliable deployment. For each, provide evidence, a realistic failure scenario, a minimal remediation, and a verification method.
```

## DEEP — hard root-cause analysis

```text
$multi-agent deep

A production workflow intermittently duplicates external actions even though unit tests pass. Reconstruct the end-to-end state transitions, explore genuinely different causal families, keep a research registry, and adversarially review the leading explanation. Do not modify files.
```

## MAX — falsify an existing conclusion

```text
$multi-agent max

Treat the current three leading explanations as hypotheses to falsify, not established conclusions. Expand into underexplored failure models, compare new candidates against the existing shortlist, and stop only when the leading chain survives independent adversarial review or the relevant families are exhausted. Read-only.
```

## Automatic selection

```text
$multi-agent

Determine why this multi-component system passes its integration tests but still fails during restart recovery. Start by classifying the problem and choose the appropriate research intensity automatically.
```

## Progressive escalation

```text
# First pass
$multi-agent light <task>

# If the first pass exposes ambiguity
$multi-agent deep <same task>

# Before a high-impact decision
$multi-agent max <same task, explicitly falsify prior conclusions>
```

In a continuing session, later modes should reuse evidence but challenge prior rankings.
