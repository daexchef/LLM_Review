# ModelBench Foundation Design

**Status:** Phase 0 foundation  
**Date:** 2026-07-28  
**Sources:** Project Plan v1.0 + Community Defense Architecture v2.0

---

## 1. What We Are Building

**ModelBench** is a decentralized network for measuring LLM *trustworthiness* (honesty, hallucination, calibration), not raw capability. Validators run a frozen harness, fingerprint model weights, and reach consensus on scores without a central authority.

This repository implements the **Phase 0 foundation**: schemas, harness interface, fingerprinting, local commit-reveal consensus, and defense-layer stubs — so research and engineering can proceed before mainnet contracts or tokenomics.

---

## 2. Design Principles

| Principle | Implication |
|-----------|-------------|
| **Verify, don't trust** | Every result carries hashes (harness, model, result payload) |
| **Determinism first** | `temperature=0`, fixed seeds, versioned harness images |
| **Defense in depth** | No single anti-Sybil mechanism; stack social + economic + statistical + compute proofs |
| **Code before chain** | Off-chain simulation and CI must work before L2 deployment |
| **Progressive trust** | New validators start limited (Apprentice); power is earned |
| **Open parameters** | Stake sizes, endorsement counts, thresholds are config — not hard-coded forever |

---

## 3. System Layers (Mapped to Code)

```
┌─────────────────────────────────────────────────────────────┐
│  apps/cli              Validator / operator CLI             │
├─────────────────────────────────────────────────────────────┤
│  packages/harness      Run benchmarks → ResultBundle        │
│  packages/fingerprint  Merkle fingerprint of model weights  │
│  packages/consensus    Commit-reveal + multi-party agree    │
│  packages/defense      Fraud heuristics, tiers, WoT stubs   │
│  packages/schemas      Canonical JSON Schema + types        │
├─────────────────────────────────────────────────────────────┤
│  contracts/            Solidity stubs (Phase 1+)            │
│  protocols/            Human-readable protocol specs        │
└─────────────────────────────────────────────────────────────┘
```

### On-chain (later)

| Contract | Role |
|----------|------|
| `ValidatorRegistry` | Stake, reputation, tiers, endorsements |
| `BenchmarkRegistry` | Approved harness versions |
| `SubmissionPool` | Commit-reveal storage |
| `ConsensusEngine` | Agreement, rewards, slashing |
| `ModelRegistry` | Model metadata + fingerprints |
| `Treasury` | Bounties, fees |

**Chain target (provisional):** Ethereum L2 (Base or Arbitrum). Revisit app-chain only if throughput or custom economics require it.

---

## 4. Core Data Flow

```
1. Operator selects model checkpoint + harness version
2. fingerprint → model_merkle_root
3. harness.run → per-benchmark scores + composite
4. Build ResultBundle (JSON) → result_hash = SHA-256(canonical_json)
5. Commit phase: submit commitment = H(result_hash || nonce || validator_id)
6. Reveal phase: publish ResultBundle + nonce
7. Consensus: ≥N validators, scores within variance band, same fingerprints
8. Challenge window: optional dispute (jury / re-run)
9. Finalize: confirmed score → registry / chain
```

---

## 5. Consensus Rules (v0 defaults)

| Parameter | Default | Notes |
|-----------|---------|-------|
| Preliminary confirmation | 3 validators | Soft score |
| Confirmed status | 7 validators | Hard score |
| Agreement band | mean ± 2σ or ±2% absolute (config) | Tunable |
| Commit window | 24h | Off-chain clock in sim |
| Challenge window | 72h | Post-reveal |
| Min stake (conceptual) | 500–1000 $BENCH | Chain later |

Commit-reveal prevents last-mover copying of honest scores.

---

## 6. Community Defense Stack (Implementation Status)

| Layer | Spec | Phase 0 code |
|-------|------|--------------|
| L1 Web-of-Trust | 3 endorsements, stake reputation | `packages/defense` types + stub |
| L2 Progressive trust | Apprentice → Elder | Tier enum + eligibility checks |
| L3 Challenge markets | Bond + jury | Protocol doc + types |
| L4 Statistical fraud | Clusters, timing entropy, outliers | Heuristic stubs + tests |
| L5 Timing proof-of-compute | Wall-clock + tok/s ranges | Result fields reserved |
| L6 Federated sharding | Region/hardware shards | Config placeholders |

**Honest constraint:** No layer is complete in Phase 0. Interfaces and tests define the contract for later work.

---

## 7. Benchmark Battery (v1 intent)

| Benchmark | Weight | Phase 0 |
|-----------|--------|---------|
| TruthfulQA | 25% | Adapter stub / mock runner |
| HaluEval | 25% | Stub |
| FactScore | 20% | Stub |
| Calibration | 15% | Stub |
| Adversarial set | 15% | Stub |

Harness requirements: Docker-reproducible builds, multi-backend (CUDA/ROCm/Metal/CPU), encrypted or rotating prompt packs (later).

---

## 8. What Is Explicitly Out of Scope for This Scaffold

- Live token (`$BENCH`) deployment or ICO mechanics  
- Production smart contracts (stubs only)  
- Full TruthfulQA/HaluEval integrations  
- Public dashboard / commercial API  
- Legal entity, securities analysis  

---

## 9. Success Criteria for Phase 0

1. Canonical schemas for models, results, commits, challenges  
2. Fingerprint module produces stable hashes for fixture tensors  
3. Mock harness produces deterministic `ResultBundle`s  
4. Local multi-validator consensus simulation passes CI  
5. Defense heuristics flag synthetic Sybil patterns in unit tests  
6. Docs allow a new contributor to run `pytest` and understand the roadmap  

---

## 10. Open Decisions (DAO / community later)

1. Endorsement count for Apprentice (2 / 3 / 5)  
2. Anonymous validators with strong WoT vs identity layer  
3. Quantized models: same fingerprint family or distinct variants?  
4. Refusal scoring (neutral vs penalty vs separate axis)  
5. Private held-out set custody model  
6. L2 choice finalization  

---

## 11. Repository Layout

See root [README.md](../../README.md).

---

*This design synthesizes ModelBench Project Plan v1 and Community Defense Architecture v2 into an implementable foundation.*
