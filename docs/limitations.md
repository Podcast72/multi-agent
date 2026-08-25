# Limitations

`multi-agent` is an orchestration skill, not a guarantee of correctness.

## It cannot guarantee agent diversity

The skill instructs the system to create distinct approach families and redirect duplication, but actual behavior depends on the models, available subagent capacity, tools, context, and session implementation.

## It cannot guarantee a particular number of agents

Available concurrency and subagent limits are environment-dependent. MAX means "use available capacity aggressively and intelligently," not "spawn a fixed number."

## It does not make weak evidence strong

Adversarial review improves pressure against false positives, but missing data, inaccessible systems, or untestable assumptions can still leave a result inconclusive.

## Sequential escalation is not an isolated benchmark

Running LIGHT → DEEP → MAX in one context tests progressive research. It does not prove that the modes would independently produce the same differences from identical fresh starts.

## Automatic invocation is heuristic

Implicit selection depends on the skill description and the host's discovery behavior. Explicit invocation is preferable when mode choice matters.

## Cost grows nonlinearly

MAX can consume substantially more time, context, and agent capacity. Use it when the expected value of additional falsification or discovery is high.

## Domain safety still applies

The skill does not override host policy, authorization requirements, tool permissions, user constraints, or domain-specific safety rules.
