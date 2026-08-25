# Design rationale

## Why three modes?

A single orchestration policy creates a bad tradeoff: either simple tasks receive too much ceremony or difficult tasks converge too early.

The three modes make research intensity explicit while preserving one common method.

## Why prefer DEEP when uncertain?

MAX is intentionally expensive. Its purpose is to keep more alternatives alive, run more falsification, and reopen secondary surfaces. That cost should be paid deliberately.

DEEP is therefore the default for genuinely complex tasks when there is no strong reason to escalate further.

## Why a registry?

Without external research state, repeated rounds can look productive while rediscovering the same idea. The registry makes the portfolio visible and makes `BLOCKED`, `FALSIFIED`, and unexplored states persistent across synthesis rounds.

## Why adversarial review?

LLMs are good at extending a plausible hypothesis. That same ability can create confirmation bias. An explicit reviewer changes the objective from "make this stronger" to "show why this is wrong."

## Why classify before delegation?

The right research surfaces depend on the problem type. Delegating before classification often produces generic parallelism rather than target-specific diversity.

## Why separate RESEARCH / PLAN / EXECUTION / VALIDATION?

Mixing phases makes it easy to implement the first plausible fix before the root cause is established, or to treat successful editing as successful validation.

The separation creates explicit transition points and preserves read-only constraints during investigation.

## Why no fixed N agents per strategy?

Static allocation wastes capacity when one family resolves quickly and another remains uncertain. Dynamic allocation follows information gain rather than symmetry.
