# Contributing

Contributions are welcome when they improve orchestration quality without turning the skill into a domain-specific checklist.

## Good contributions

- clearer mode-selection heuristics;
- better research-registry formats;
- benchmark methodology;
- reduced duplication between agents;
- stronger falsification procedures;
- evidence-quality and stop-condition improvements;
- compatibility fixes for current Codex skill conventions.

## Avoid

- hardcoding one domain's attack/solution menu into the core skill;
- requiring a fixed number of agents for every task;
- making MAX synonymous with "longer answer";
- exposing private chain-of-thought as a registry requirement;
- claiming benchmark superiority without isolated runs.

## Pull requests

Please include:

1. the problem being addressed;
2. the proposed behavior change;
3. a minimal before/after example;
4. validation run output;
5. benchmark evidence when the change affects mode behavior.

Run before submitting:

```bash
python3 scripts/validate.py
```
