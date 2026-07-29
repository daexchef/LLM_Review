# ModelBench (LLM_Review)

**Decentralized, community-defended benchmarking for LLM trustworthiness** — honesty, hallucination resistance, and calibration — not marketing leaderboards.

This repository is the **Phase 0 foundation** for the ModelBench idea developed with Kimi: frozen harness + model fingerprints + commit-reveal consensus + multi-layer Sybil/fraud defense, with on-chain contracts and tokenomics staged for later phases.

| Resource | Link |
|----------|------|
| Design | [`docs/architecture/DESIGN.md`](docs/architecture/DESIGN.md) |
| Roadmap | [`docs/architecture/ROADMAP.md`](docs/architecture/ROADMAP.md) |
| Project plan | [`docs/plans/ModelBench_Project_Plan_v1.md`](docs/plans/ModelBench_Project_Plan_v1.md) |
| Defense architecture | [`docs/plans/ModelBench_Community_Defense_Architecture_v2.md`](docs/plans/ModelBench_Community_Defense_Architecture_v2.md) |

## Why this exists

Centralized leaderboards require trusting a single operator. ModelBench aims for:

- **Verifiable runs** — harness image digest + weight fingerprint on every result  
- **Multi-party consensus** — commit-reveal, variance bands, challenge windows  
- **Defense in depth** — web-of-trust, progressive tiers, challenge markets, statistical fraud, timing proofs, shards  

See the defense doc for the full attack/cost stack. Phase 0 implements **interfaces, schemas, local simulation, and tests** — not mainnet economics.

## Repository layout

```
apps/cli/                 Operator CLI (mock run, fingerprint, consensus sim)
packages/
  schemas/                JSON Schema + Pydantic models + hashing
  fingerprint/            Merkle fingerprint over weight chunks
  harness/                Benchmark harness API + deterministic mock
  consensus/              Commit-reveal session + consensus engine
  defense/                WoT, tiers, fraud heuristics
contracts/                Solidity interfaces (stubs)
protocols/                Human protocol specs
docs/                     Design + archived plans
```

## Quick start

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest -q
```

### CLI

```bash
modelbench version
modelbench mock-run --model demo-7b --validator alice
modelbench simulate-consensus --validators 7
modelbench simulate-consensus --validators 7 --inject-outlier
modelbench fingerprint-file .\some_fixture.bin
```

## Architecture (one screen)

```
Validator nodes
   │  MockHarness / future Docker harness
   ▼
ResultBundle ──sha256──► commit ──► reveal ──► ConsensusEngine
   │                                              │
   │                                              ├─ preliminary (≥3)
   │                                              └─ confirmed (≥7)
   ▼
FraudDetector + tier/WoT checks ──► challenge window (later) ──► chain registry (later)
```

## What works today

- Canonical `ResultBundle` / commitment schemas  
- Deterministic mock battery (TruthfulQA, HaluEval, FactScore, Calibration, Adversarial weights)  
- Merkle fingerprint helper  
- Local commit-reveal + consensus  
- Fraud clustering / timestamp sync / tier & WoT stubs  
- CI workflow  

## What is next

1. Real TruthfulQA (or subset) adapter behind `BenchmarkHarness`  
2. Docker image with pinned deps; publish `harness_image_digest`  
3. Fingerprint streaming for safetensors  
4. Implement Solidity against `contracts/src/interfaces` on an L2 testnet  
5. Dashboard read API  

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Apache-2.0 licensed.

## Status

**Phase 0 scaffold** — research & engineering foundation. Not a production network, not a token sale, not financial advice.

---

*Inspired by crowd-sourced hardware validation; secured by cryptography, economics, and community web-of-trust.*
