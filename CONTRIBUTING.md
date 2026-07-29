# Contributing to ModelBench

Thanks for helping build decentralized LLM trustworthiness measurement.

## Dev setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
```

## Guidelines

1. **Schemas first** — change `packages/schemas` before ad-hoc fields in harness/consensus.  
2. **Determinism** — harness paths should be seedable; tests must not depend on wall clock for scores.  
3. **No secrets** — never commit API keys, private keys, or model weights.  
4. **Small PRs** — one concern per PR (schema, fraud heuristic, adapter, docs).  
5. **Defense in depth** — new economic parameters should be config, not magic numbers scattered in code.

## Code style

- Python 3.11+  
- `ruff check` clean  
- Type hints on public APIs  

## Design docs

Start with `docs/architecture/DESIGN.md`. Full narrative plans live in `docs/plans/`.
