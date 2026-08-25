# multi-agent

A reusable **Codex skill for structured multi-agent research and problem solving**.

`multi-agent` is designed for problems where a single linear pass is likely to converge too early. It forces the research process to classify the problem, explore genuinely different approach families, preserve competing hypotheses, cross-check evidence, and adversarially review leading conclusions before declaring success.

It provides three operating modes:

- **LIGHT** — fast, bounded exploration with low coordination overhead.
- **DEEP** — broader multi-agent investigation with a research registry, multiple rounds, and adversarial review.
- **MAX** — aggressive falsification-oriented research that keeps alternative paths alive, redirects agents dynamically, and only stops after strong validation or justified exhaustion.

The skill can be invoked explicitly:

```text
$multi-agent light <task>
$multi-agent deep <task>
$multi-agent max <task>
```

or without a mode:

```text
$multi-agent <task>
```

When no mode is specified, the skill chooses the level from task complexity. When uncertain between DEEP and MAX, it prefers **DEEP**.

> [!IMPORTANT]
> This is an independent community skill. It is **not an official OpenAI skill** and is not endorsed or maintained by OpenAI.

## Why this exists

Multi-agent systems can fail in a surprisingly boring way: several agents explore slightly different wordings of the same idea, converge on the first plausible answer, and then spend the remaining budget confirming it.

This skill is built around the opposite behavior:

```text
CLASSIFY
   ↓
DEFINE SUCCESS + CONSTRAINTS
   ↓
BUILD DIVERSE APPROACH FAMILIES
   ↓
DYNAMIC AGENT ALLOCATION
   ↓
RESEARCH REGISTRY
   ↓
CROSS-POLLINATION
   ↓
ADVERSARIAL FALSIFICATION
   ↓
NEW ROUNDS / REDIRECTION
   ↓
VALIDATED RESULT OR JUSTIFIED NEGATIVE CONCLUSION
```

The key idea is simple: **previous conclusions are research state, not truth**.

## Core principles

1. **Classify before delegating.** Decide what kind of problem this is before allocating work.
2. **Define success concretely.** Replace vague goals with observable acceptance criteria.
3. **Explore families, not paraphrases.** Group work by mechanism or strategy, not by superficial wording.
4. **Avoid premature convergence.** Keep incomparable approaches alive long enough to test them.
5. **Track the search.** Maintain a concise registry of hypotheses, evidence, failures, and unexplored areas.
6. **Redirect dynamically.** Do not keep spending agents on a blocked path unless a genuinely new mechanism appears.
7. **Cross-pollinate.** Let discoveries from one frontier open new paths elsewhere.
8. **Falsify leading candidates.** An independent adversarial review should try to break important conclusions.
9. **Separate phases.** Keep `RESEARCH`, `PLAN`, `EXECUTION`, and `VALIDATION` distinct.
10. **Use strong stop conditions.** Stop on validated success or justified coverage—not because the first wave ended.

## Modes

| Mode | Best for | Coordination | Research behavior |
|---|---|---:|---|
| `light` | Bounded tasks, quick diagnosis, first pass | Low | Few distinct approaches, rapid evidence check, concise result |
| `deep` | Ambiguous multi-component problems | Medium | Multiple approach families, registry, multiple rounds, adversarial review |
| `max` | Hard/high-uncertainty investigations | High | Explicit falsification, underexplored surfaces, repeated synthesis and redirection, strong stop condition |

Full mode semantics are in [`references/modes.md`](references/modes.md).

## Phase model

### RESEARCH

Read, inspect, measure, compare, and form hypotheses. Do not modify the target merely to make analysis easier.

### PLAN

Turn validated findings into a concrete implementation or remediation plan. Distinguish minimum viable changes from optional hardening.

### EXECUTION

Only when the user asked for implementation: make the approved changes while preserving the constraints established during research.

### VALIDATION

Test the result against the original success criteria. A result is not valid merely because the implementation completed.

## Research registry

The registry prevents invisible repetition and confirmation bias. A compact entry looks like:

```text
Family: state consistency
Hypothesis: retries can duplicate an irreversible effect
Evidence for: two independent code paths lack a shared claim
Evidence against: caller may provide an idempotency key
Status: OPEN
Novel next step: trace where the key is generated and persisted
```

See [`references/research-registry.md`](references/research-registry.md).

## Anonymized behavioral benchmark

The first behavioral evaluation used the same complex private codebase in a progressive sequence:

```text
LIGHT → DEEP → MAX
```

The target itself and its findings are intentionally omitted. We represent candidate findings as `A`, `B`, `C`, and `D`.

Observed progression:

```text
LIGHT
  → found A / B / C
  → direct evidence and validation probes

DEEP
  → retained A / B / C
  → reconstructed a broader system model
  → compared alternative candidates
  → performed adversarial review

MAX
  → treated A / B / C as hypotheses to falsify
  → opened previously secondary research families
  → discovered D
  → compared D against the existing shortlist
  → replaced C with D in the top tier
  → moved C down rather than silently discarding it
```

The important result was **not that MAX produced more text**. It changed the research state after falsification and comparison.

### What the benchmark does prove

It provides behavioral evidence that the modes can escalate **methodologically** rather than only in verbosity:

- broader model reconstruction at DEEP;
- explicit adversarial review;
- falsification of prior conclusions at MAX;
- reprioritization when new evidence appears;
- a stronger stop condition.

### What it does not prove

The run was sequential and inherited prior context. Therefore it is a test of **progressive research escalation**, not a controlled proof that MAX independently outperforms DEEP or LIGHT.

A stricter benchmark should run the same task in three isolated sessions with identical starting context and compare novelty, overlap, evidence quality, false positives, cost, and time.

Full notes: [`docs/benchmark.md`](docs/benchmark.md).

## Installation

Clone the repository and run:

```bash
./scripts/install.sh
```

By default this installs the skill to:

```text
${CODEX_HOME:-$HOME/.codex}/skills/multi-agent
```

You can also copy only the runtime skill files manually:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills/multi-agent"
cp SKILL.md "${CODEX_HOME:-$HOME/.codex}/skills/multi-agent/"
cp -R agents references "${CODEX_HOME:-$HOME/.codex}/skills/multi-agent/"
```

Then start a new Codex session and invoke `$multi-agent` explicitly, or allow automatic selection when the task matches the skill description.

## Validation

Run the repository validator:

```bash
python3 scripts/validate.py
```

It checks:

- required files;
- frontmatter name and description;
- `LIGHT`, `DEEP`, and `MAX` definitions;
- research registry and adversarial review instructions;
- `RESEARCH / PLAN / EXECUTION / VALIDATION` separation;
- residual template placeholders.

This is a repository-level sanity check, not a substitute for Codex discovery or behavioral testing.

## Examples

See [`examples/README.md`](examples/README.md) for invocation patterns.

## Design notes

- [`docs/methodology.md`](docs/methodology.md) — orchestration model.
- [`docs/benchmark.md`](docs/benchmark.md) — anonymized progressive benchmark.
- [`docs/design-rationale.md`](docs/design-rationale.md) — why the skill is structured this way.
- [`docs/limitations.md`](docs/limitations.md) — what the skill cannot guarantee.

## Compatibility

The repository follows the current Codex skill shape: a required `SKILL.md` with YAML frontmatter plus optional `agents/` metadata and bundled resources such as `references/` and `scripts/`.

Official references:

- https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/SKILL.md
- https://github.com/openai/skills
- https://openai.com/academy/skills/

## License

MIT. See [`LICENSE`](LICENSE).
