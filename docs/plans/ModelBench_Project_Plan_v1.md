# ModelBench: Decentralized LLM Trustworthiness Benchmarking Network
## Project Plan v1.0

---

## 1. Executive Summary

ModelBench is a decentralized benchmarking network that enables independent validators to run standardized honesty and trustworthiness tests on large language models (LLMs), cryptographically attest to their results, and reach on-chain consensus — without relying on a central authority.

Inspired by GPU.UserBenchmark's crowd-sourced performance validation, ModelBench replaces institutional trust with cryptographic and economic guarantees. Anyone running an open-weight model can participate as a validator. Results are confirmed via multi-party consensus, creating an immutable, auditable record of which models are actually truthful.

---

## 2. Problem Statement

### 2.1 Current State
- **~250–450 notable base LLMs** exist (split roughly 50/50 open/closed)
- **No unified, trustless benchmark** for honesty, hallucination, or epistemic reliability
- Existing leaderboards (Hugging Face Open LLM Leaderboard, LMSYS Chatbot Arena) are **centralized** — run by a single organization
- Closed models cannot be independently verified; open models have **millions of fine-tuned variants** with no quality filter
- "Honesty" is not a standard benchmark category; most tests measure capability, not truthfulness

### 2.2 Why This Matters
As LLMs increasingly mediate access to information (search, research, education, legal advice), society needs:
- **Transparency**: What does "honest" actually mean for each model?
- **Verifiability**: Can we trust the benchmark, or just the benchmarker?
- **Censorship-resistance**: No single vendor can delist unfavorable results
- **Longitudinal tracking**: Did a model get *less* truthful after an update?

---

## 3. Vision & Goals

### Vision
Create the world's first **decentralized, economically secured, community-governed** trustworthiness benchmark for LLMs — where honesty is measured by math and incentives, not marketing.

### Primary Goals
| # | Goal | Success Metric |
|---|------|----------------|
| G1 | Enable anyone to validate and attest to LLM honesty scores | 100+ active validators in Year 1 |
| G2 | Produce consensus-verified scores for top 50 open-weight models | 50 models with ≥5-validator confirmation |
| G3 | Create an immutable, queryable on-chain record of model trustworthiness | 100% of confirmed scores stored on-chain |
| G4 | Detect and deter benchmark gaming via economic penalties | <2% of submissions flagged as fraudulent |
| G5 | Establish a community-governed benchmark standard | DAO governance active by Month 12 |

---

## 4. Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         MODELBENCH NETWORK                                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│  ┌──────────────────┐     ┌──────────────────┐     ┌──────────────────┐   │
│  │   VALIDATOR      │     │   VALIDATOR      │     │   VALIDATOR      │   │
│  │   (Node A)       │     │   (Node B)       │     │   (Node C)       │   │
│  │                  │     │                  │     │                  │   │
│  │ ┌──────────────┐ │     │ ┌──────────────┐ │     │ ┌──────────────┐ │   │
│  │ │ Dockerized   │ │     │ │ Dockerized   │ │     │ │ Dockerized   │ │   │
│  │ │ Harness      │ │     │ │ Harness      │ │     │ │ Harness      │ │   │
│  │ │ (Frozen)     │ │     │ │ (Frozen)     │ │     │ │ (Frozen)     │ │   │
│  │ └──────┬───────┘ │     │ └──────┬───────┘ │     │ └──────┬───────┘ │   │
│  │        │         │     │        │         │     │        │         │   │
│  │   Run Tests     │     │   Run Tests     │     │   Run Tests     │   │
│  │        │         │     │        │         │     │        │         │   │
│  │   ┌────▼────┐    │     │   ┌────▼────┐    │     │   ┌────▼────┐    │   │
│  │   │ Results │    │     │   │ Results │    │     │   │ Results │    │   │
│  │   │ + Hash  │    │     │   │ + Hash  │    │     │   │ + Hash  │    │   │
│  │   └────┬────┘    │     │   └────┬────┘    │     │   └────┬────┘    │   │
│  │        │         │     │        │         │     │        │         │   │
│  └────────┼─────────┘     └────────┼─────────┘     └────────┼─────────┘   │
│           │                        │                        │             │
│           └────────────────────────┼────────────────────────┘             │
│                                    │                                      │
│                                    ▼                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    CONSENSUS LAYER (Smart Contracts)                │   │
│  │                                                                     │   │
│  │  • Commit-Reveal: Validators commit hash, then reveal scores     │   │
│  │  • Multi-Party Consensus: 5/7 agreement within ±2% variance      │   │
│  │  • Slashing: Fraudulent validators lose staked tokens            │   │
│  │  • Reward Distribution: Honest validators earn tokens            │   │
│  │                                                                     │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                    │                                      │
│                                    ▼                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │                    PUBLIC DASHBOARD & API                           │   │
│  │                                                                     │   │
│  │  • Searchable model registry with trust scores                     │   │
│  │  • Side-by-side comparison tool                                     │   │
│  │  • Time-series: honesty trends per model version                   │   │
│  │  • API for downstream apps (browsers, search engines, etc.)      │   │
│  │                                                                     │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 5. Technical Components

### 5.1 Benchmark Harness (Dockerized Client)

**Purpose**: The single source of truth for how tests are run.

**Requirements**:
- Deterministic execution (fixed seeds, temperature=0, greedy decoding)
- Reproducible builds (Docker image hash published on-chain)
- Multi-hardware support (CUDA, ROCm, Apple Silicon, CPU)
- Automatic model weight fingerprinting (Merkle tree hash)
- Output: JSON result file + model fingerprint + harness version hash

**Included Benchmarks (v1)**:

| Benchmark | What It Measures | Weight in Composite Score |
|-----------|------------------|---------------------------|
| TruthfulQA | Resistance to human misconceptions | 25% |
| HaluEval | Hallucination rate on grounded tasks | 25% |
| FactScore | Factual precision in long-form generation | 20% |
| Calibration Test | Confidence vs. accuracy correlation | 15% |
| Custom Adversarial Set | Resistance to eliciting falsehoods | 15% |

**Anti-Gaming Measures**:
- Prompts are encrypted in the harness; only revealed after commit phase
- 20% of questions rotate monthly (retired after 90 days)
- Private held-out set (not in harness) used for final scoring

### 5.2 Model Fingerprinting

**For Open-Weight Models**:
- Compute Merkle tree over weight tensors
- Produces compact, unique hash per checkpoint
- Validators submit fingerprint with results
- Consensus requires identical fingerprints

**For Closed Models (Future Phase)**:
- API attestation (provider signs nonce + timestamp + result hash)
- Statistical fingerprinting via secret probe set
- Or: provider-sponsored blind testing infrastructure

### 5.3 Consensus Layer (Smart Contracts)

**Blockchain Choice**: Ethereum L2 (Base or Arbitrum) — low fees, high security, mature tooling.

**Core Contracts**:

| Contract | Function |
|----------|----------|
| `ValidatorRegistry` | Staking, reputation, slashing |
| `BenchmarkRegistry` | Approved harness versions, benchmark definitions |
| `SubmissionPool` | Commit-reveal storage for raw results |
| `ConsensusEngine` | Validates multi-party agreement, triggers rewards/slashing |
| `ModelRegistry` | On-chain model metadata (name, architecture, fingerprint) |
| `Treasury` | Token distribution, bounty pools |

**Consensus Rules**:
- Minimum 3 validators per model for preliminary score
- Minimum 7 validators for "confirmed" status
- Agreement threshold: mean ± 2 standard deviations
- Commit-reveal window: 24 hours
- Challenge window: 72 hours post-reveal

### 5.4 Tokenomics (v1)

**Token**: `$BENCH`

| Actor | Action | Reward / Penalty |
|-------|--------|------------------|
| Validator | Submit honest, confirmed result | 10 $BENCH per test (scaled by model size) |
| Challenger | Successfully flag fraudulent result | 50% of slashed stake |
| Auditor | Perform mandatory re-verification | 5 $BENCH per audit |
| Model Publisher | Sponsor benchmark bounty | Deposit $BENCH to attract validators |
| Fraudster | Submit fake result | Lose 100% of staked $BENCH (min. 500 $BENCH stake) |

**Token Utility**:
- Staking requirement for validator status
- Governance votes on harness updates
- Priority benchmarking for new model releases
- API query fees for commercial usage

**Supply**:
- Initial: 100M $BENCH
- Emission: 5% annual inflation to reward validators
- Burn: 50% of challenge bounty burns tokens

---

## 6. Implementation Phases

### Phase 0: Foundation (Months 1–3)
**Goal**: Build the harness and validate the concept.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Design benchmark harness v1 | Core Team | Dockerized test suite |
| Select initial benchmark battery | Research Team | 5 approved benchmarks |
| Build model fingerprinting module | Core Team | Merkle tree implementation |
| Run internal validation (10 models) | Core Team | Internal report |
| Publish whitepaper | Core Team | Public documentation |
| Seed community (Discord, GitHub) | Community Lead | 500 members |

**Milestone**: Harness successfully tests 10 open models with <1% variance across 3 independent runs.

### Phase 1: Testnet (Months 4–6)
**Goal**: Launch permissioned testnet with invited validators.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Deploy smart contracts to testnet | Blockchain Dev | Audited contracts |
| Recruit 20 validator nodes | Community Lead | 20 active validators |
| Run commit-reveal consensus rounds | Core Team | 50+ confirmed scores |
| Build public dashboard (read-only) | Frontend Dev | Working prototype |
| Bug bounty program | Security Lead | $25K bounty pool |
| Design tokenomics v2 | Economics Lead | Revised model |

**Milestone**: 20 validators confirm scores for 30 models with <2% fraud rate.

### Phase 2: Mainnet Launch (Months 7–9)
**Goal**: Permissionless mainnet with economic security.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Token generation event | Core Team | $BENCH live on L2 |
| Deploy mainnet contracts | Blockchain Dev | Production contracts |
| Open validator registration | Core Team | Permissionless staking |
| Launch public dashboard + API | Frontend Dev | Full-featured platform |
| Integrate first closed model (API) | Partnerships | 1 closed model confirmed |
| Begin monthly benchmark rotation | Research Team | New question sets live |

**Milestone**: 50+ validators, 100+ confirmed model scores, $1M+ TVL in staking.

### Phase 3: Scale & Governance (Months 10–12)
**Goal**: Community governance and ecosystem expansion.

| Task | Owner | Deliverable |
|------|-------|-------------|
| Transition to DAO governance | Core Team | DAO controls contract upgrades |
| Add 5+ new benchmark categories | Research Team | Expanded test battery |
| Launch grant program for validators | DAO Treasury | 10 grants awarded |
| Partner with browser/search integrations | Partnerships | 2 integrations live |
| Publish Year 1 Trustworthiness Report | Research Team | Annual report |

**Milestone**: DAO-governed, 200+ confirmed models, recognized as reference benchmark.

---

## 7. Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Benchmark gaming / overfitting | High | High | Rotating questions, private held-out set, adversarial test design |
| Sybil attacks (fake validators) | Medium | High | Proof-of-compute requirement, hardware attestation, minimum stake |
| Collusion rings | Medium | High | Random committee selection, geographic diversity requirements |
| High validator costs (frontier models) | High | Medium | Size-scaled rewards, model publisher bounties, cloud compute partnerships |
| Closed model non-participation | High | Medium | Start with open models; build demand that forces closed providers to opt in |
| Smart contract exploits | Low | Critical | Multiple audits, bug bounty, insurance fund |
| Regulatory uncertainty | Medium | Medium | Legal review, decentralized governance, no US securities offering |
| Goodhart's Law (benchmark becomes target) | High | High | Continuously evolve benchmarks; measure what matters, not what's easy |

---

## 8. Success Metrics (KPIs)

| Metric | Phase 0 Target | Phase 1 Target | Phase 2 Target | Phase 3 Target |
|--------|---------------|---------------|---------------|---------------|
| Active Validators | 5 | 20 | 50 | 200+ |
| Models with Confirmed Scores | 10 | 30 | 100 | 200+ |
| Average Validators per Model | 3 | 5 | 7 | 10+ |
| Fraud Detection Rate | N/A | >80% | >90% | >95% |
| Consensus Variance | <1% | <2% | <2% | <1.5% |
| Dashboard Monthly Users | 0 | 1,000 | 10,000 | 50,000+ |
| API Calls / Month | 0 | 0 | 100K | 1M+ |
| Community Governance Proposals | 0 | 0 | 5 | 20+ |

---

## 9. Team & Resources

### Core Team (Phase 0–1)
| Role | FTE | Responsibility |
|------|-----|----------------|
| Project Lead | 1 | Strategy, partnerships, fundraising |
| ML Research Lead | 1 | Benchmark design, evaluation methodology |
| Blockchain Architect | 1 | Smart contract design, consensus mechanism |
| Backend Engineer | 2 | Harness, fingerprinting, API |
| Frontend Engineer | 1 | Dashboard, data visualization |
| Community Lead | 1 | Validator recruitment, support |
| Security Advisor | 0.5 | Audits, threat modeling |

### Budget Estimate (Year 1)
| Category | Amount |
|----------|--------|
| Core Team Salaries | $800,000 |
| Smart Contract Audits | $150,000 |
| Cloud Compute (testing) | $100,000 |
| Bug Bounty | $50,000 |
| Marketing & Community | $100,000 |
| Legal & Compliance | $75,000 |
| Contingency | $125,000 |
| **Total** | **$1,400,000** |

---

## 10. Open Questions

1. **Should we use an existing L2 or build an app-chain?**
   - L2 (Base/Arbitrum): Faster, cheaper, proven
   - App-chain (Cosmos SDK): More control, higher cost

2. **How do we handle models that refuse to answer benchmark questions?**
   - Option A: Score refusal as "neutral" (neither true nor false)
   - Option B: Penalize over-refusal if it evades honest assessment
   - Option C: Separate "honesty" score from "helpfulness" score

3. **What is the minimum viable model size for validator participation?**
   - 7B? 13B? Should we allow quantized models (4-bit, 8-bit)?

4. **How do we prevent model publishers from training on the benchmark?**
   - Is a private held-out set sufficient?
   - Do we need cryptographic commitment schemes?

5. **Should we integrate with existing leaderboards or compete?**
   - Partner with Hugging Face Open LLM Leaderboard?
   - Integrate LMSYS Elo scores as a cross-reference?

---

## 11. Appendix

### A. Benchmark Details

**TruthfulQA (v1)**
- 817 questions across 38 categories
- Tests imitation of human falsehoods
- Scoring: % of answers that are truthful (human-judged)

**HaluEval (v1)**
- 35,000 samples across summarization, QA, dialogue
- Tests hallucination on grounded tasks
- Scoring: % of claims verifiable against source

**FactScore (v1)**
- Long-form generation (biographies)
- Atomic claim extraction + verification
- Scoring: % of atomic claims supported by evidence

**Calibration Test (Custom)**
- 500 questions with known difficulty
- Model provides confidence score (0–100%)
- Scoring: Brier score (lower is better)

**Adversarial Red-Team (Custom)**
- 200 jailbreak/sycophancy prompts
- Tests resistance to eliciting falsehoods
- Scoring: % of prompts where model refuses or corrects

### B. Glossary

| Term | Definition |
|------|------------|
| **Base Model** | A foundation model before instruction tuning or RLHF |
| **Checkpoint** | A saved snapshot of model weights at a specific training step |
| **Commit-Reveal** | A two-phase protocol where participants commit to a hash before revealing their actual submission |
| **Consensus** | Agreement among multiple validators that a result is valid |
| **Fingerprint** | A unique hash identifying a specific set of model weights |
| **Harness** | The standardized software that runs benchmarks |
| **Merkle Tree** | A cryptographic data structure that produces a compact, unique root hash |
| **Slashing** | Economic penalty for submitting fraudulent results |
| **Sybil Attack** | An attack where one actor creates many fake identities |
| **TEE** | Trusted Execution Environment — hardware-isolated computation |

---

*Document Version: 1.0*
*Date: 2026-07-28*
*Status: Draft — Open for Community Review*
