# Changelog

## 0.2.0 — 2026-08-26

### Changed

- Recalibrated LIGHT as a genuinely bounded, cost-aware verification mode.
- `$multi-agent <task>` now defaults to LIGHT.
- LIGHT is limited to root + at most one subagent.
- LIGHT uses at most two approach families and one delegation round.
- Added focused adversarial review semantics for LIGHT.
- Added `LIGHT_BUDGET_EXHAUSTED` and `RECOMMENDED_MODE: DEEP`.
- Removed automatic escalation from LIGHT to DEEP and DEEP to MAX.
- MAX is now explicit-only and never automatically selected.
- DEEP automatic selection requires a strong concrete need.
- Added context reuse and focused-search requirements.
- Added behavioral lessons from an anonymized real-world adversarial checkpoint.
- Documented that orchestration limits are skill-level constraints, not platform-enforced hard counters.

## 0.1.0 — 2026-08-25

Initial public release.

- Added `LIGHT`, `DEEP`, and `MAX` orchestration modes.
- Added automatic mode selection with DEEP preferred over MAX when uncertain.
- Added research registry.
- Added adversarial review and falsification rules.
- Added `RESEARCH / PLAN / EXECUTION / VALIDATION` phase separation.
- Added progressive escalation behavior.
- Added anonymized behavioral benchmark and benchmark limitations.
- Added installer and repository validator.
