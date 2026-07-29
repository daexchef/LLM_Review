# ModelBench: Community-Driven Defense Architecture
## Open-Source, Decentralized, No Central Authority

---

## 1. Philosophy: Trust No One, Verify Everyone

This is not a startup. There is no core team with admin keys. There is no Council of 7. 
There is only:
- **Open-source code** anyone can audit
- **Cryptographic rules** no one can override
- **Economic incentives** that make honesty rational
- **A web of trust** that makes Sybil attacks socially expensive

If a nation-state wants to burn millions to corrupt one benchmark score, they can. 
But no cloud script kiddie with a credit card can 51% this network.

---

## 2. The 51% Problem Revisited

### Why Stake-Weighted Voting Fails for Us

| Attack | Cost | Defense in Traditional PoS |
|--------|------|---------------------------|
| Buy 51% of tokens | $X million | Make market cap huge |
| Spin up 1,000 VMs | $200/day | **This is our problem** |

The attacker doesn't need to buy tokens on the open market. They just need to:
1. Buy $BENCH on a DEX (or farm it)
2. Spin up 1,000 cloud instances
3. Submit fake results
4. Vote themselves consensus

**The fix: Make "being a validator" require more than money and a VM.**

---

## 3. Community-Driven Defense Layers

### Layer 1: Web-of-Trust Onboarding (Social Sybil Resistance)

You cannot buy your way in. You must be **vouched for**.

```
New Validator (Alice)
         │
         │ Submits application: wallet, hardware specs, region
         ▼
┌─────────────────────────────────────┐
│  Needs 3 cryptographic endorsements │
│  from existing validators           │
│                                     │
│  Each endorser stakes reputation:   │
│  • If Alice is honest → endorser  │
│    gains reputation points        │
│  • If Alice is a Sybil → endorser │
│    loses 50% of their reputation    │
│    and is barred from endorsing   │
│    for 90 days                      │
└─────────────────────────────────────┘
         │
         ▼
    Alice joins as "Apprentice"
    (can only validate 7B–13B models)
```

**Why this works:**
- To create 1,000 fake validators, the attacker needs **3,000 real endorsements**
- Each endorsement requires socially engineering a real community member
- Endorsers are economically incentivized to verify (video call, hardware proof, etc.)
- The attacker must infiltrate the social graph, not just buy tokens

**Bootstrap:**
- Month 1–2: Founding validators are public figures (researchers, open-source maintainers) who KYC each other transparently
- Month 3+: Web-of-trust takes over. Founding validators become just another set of endorsers.

---

### Layer 2: Progressive Trust (Meritocracy, Not Plutocracy)

New validators don't get full power on Day 1. They **earn it**.

| Tier | Requirement | Powers |
|------|-------------|--------|
| **Apprentice** | 3 endorsements + stake 1,000 $BENCH | Validate 7B–13B models only |
| **Journeyman** | 10 confirmed evaluations + 80% consensus rate | Validate up to 70B models |
| **Master** | 50 confirmed evaluations + 90% consensus rate + endorsed by 2 Masters | Validate frontier models, serve on dispute juries |
| **Elder** | 200+ evaluations + 95% consensus rate + elected by DAO | Protocol upgrades, emergency pause (multisig, not unilateral) |

**Why this works:**
- An attacker needs **months of honest behavior** before they can influence high-value benchmarks
- The cost of infiltration is time + social capital, not just money
- If an Apprentice submits garbage, they never graduate — the attack dies at Tier 1

---

### Layer 3: Challenge Markets (The Vigilante Economy)

Anyone can challenge any result. No permission needed.

```
Validator submits: "Llama-4-70B = 74.2% TruthfulQA"
         │
         ▼
┌─────────────────────────────────────────────┐
│  72-Hour Challenge Window                   │
│                                             │
│  Challenger (Bob) says: "I ran the same     │
│  model and got 71.8%. This is suspicious." │
│                                             │
│  Bob stakes 2,000 $BENCH to challenge       │
│  Validator stakes 5,000 $BENCH (already     │
│  locked from submission)                      │
└─────────────────────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────────────┐
│  Dispute Resolution: Random Jury of 7       │
│  Masters (selected from global pool,        │
│  weighted by reputation score)                │
│                                             │
│  Jury re-runs the exact same harness        │
│  on the exact same model checkpoint         │
│  (identified by Merkle root)                  │
│                                             │
│  Verdict:                                   │
│  • If Jury agrees with Bob → Validator      │
│    slashed 5,000 $BENCH. Bob wins 4,000.    │
│    1,000 burns.                               │
│  • If Jury agrees with Validator → Bob     │
│    loses 2,000 $BENCH. Validator wins 1,000.  │
│    1,000 burns.                               │
└─────────────────────────────────────────────┘
```

**Why this works:**
- The network doesn't need to prevent all fraud. It just needs to **detect and punish it profitably**
- Honest challengers are funded by slashed fraudsters
- The 1,000 burn on every dispute creates deflationary pressure and raises attack costs
- Juries are random and large enough that bribing 7 Masters is harder than attacking the whole network

---

### Layer 4: Statistical Fraud Detection (Automated Botnet Hunting)

The protocol automatically flags suspicious patterns **before** a human challenger notices.

| Pattern | Detection | Action |
|---------|-----------|--------|
| 50+ validators submit identical scores | Cluster analysis on result hashes | Auto-flag for manual jury review |
| Validators from same ASN / cloud region | IP metadata (voluntarily disclosed) | Require additional verification |
| Submission timing synchronized (botnet) | Timestamp entropy analysis | Freeze results, trigger challenge |
| Result outside 3-sigma of historical mean | Statistical outlier detection | Require Master validator co-sign |
| New validator endorsed by other new validators | Graph analysis of WoT | Reject endorsement, investigate ring |

**This is fully transparent.** All detection heuristics are open-source. If the community disagrees with a flag, they can challenge via governance.

---

### Layer 5: Hardware Fingerprinting Without TEEs

We don't trust Intel or AMD. We trust **physics**.

**Timing-Based Proof-of-Compute:**
- The harness includes a "proof workload": a specific inference task with known compute characteristics
- The validator must submit:
  1. The benchmark results
  2. A **timing proof**: wall-clock time to complete the workload
  3. A **throughput proof**: tokens/second on a standard prompt
- The smart contract knows the expected range for each GPU model
- A VM pretending to be an RTX 4090 will have wrong timing signatures (virtualization overhead, shared tenancy)

**Why this works:**
- Not perfect, but raises the bar from "$200/day on AWS" to "need dedicated bare-metal GPUs"
- Combined with WoT, an attacker needs **real hardware + real people + real time**
- The community can continuously refine the timing models

---

### Layer 6: Federated Sharding (No Global Consensus)

Don't let all validators vote on all models. Use **shards**.

```
Global Validator Pool (500 validators)
         │
         ├── Shard A: North America, CUDA, 70B models (21 validators)
         ├── Shard B: Europe, ROCm, 13B models (21 validators)
         ├── Shard C: Asia-Pacific, Apple Silicon, 7B models (21 validators)
         └── ...
```

**Rules:**
- A validator can only join shards matching their actual hardware/region
- Each shard independently confirms results for its assigned models
- Cross-shard verification: 10% of results are randomly re-tested by a second shard
- If shards disagree, both go to dispute resolution

**Why this works:**
- An attacker needs to dominate **multiple shards** to corrupt the global record
- Geographic diversity makes coordination harder
- No single point of failure

---

## 4. The Complete Trust Stack (No Central Authority)

```
┌─────────────────────────────────────────────────────────────┐
│  ATTACKER: 1,000 cloud VMs, $50K budget, no social graph   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Layer 6: Federated Sharding                                │
│  → Must dominate 3+ geographic shards                     │
│  → FAIL: VMs are all in us-east-1                         │
│                                                             │
│  Layer 5: Timing Proof-of-Compute                           │
│  → Must pass bare-metal inference timing tests              │
│  → FAIL: VM virtualization overhead detected              │
│                                                             │
│  Layer 4: Statistical Fraud Detection                       │
│  → Identical results + synchronized timestamps flagged      │
│  → FAIL: Auto-freeze triggers challenge                     │
│                                                             │
│  Layer 3: Challenge Markets                                 │
│  → Honest challengers earn $4K per successful flag          │
│  → FAIL: Vigilantes hunt and destroy botnets for profit     │
│                                                             │
│  Layer 2: Progressive Trust                                 │
│  → Even if 1,000 Apprentices join, they can't validate     │
│    frontier models for 6+ months                          │
│  → FAIL: Attack dies at Tier 1                              │
│                                                             │
│  Layer 1: Web-of-Trust                                      │
│  → Need 3,000 endorsements from real humans                 │
│  → FAIL: Social graph infiltration is expensive and slow    │
│                                                             │
│  RESULT: Attacker gives up. Network survives.               │
└─────────────────────────────────────────────────────────────┘
```

---

## 5. Governance: Code Is Law, But Community Is King

### No Admin Keys

- Smart contracts are **immutable** after deployment (except via DAO vote)
- No "emergency pause" controlled by a single wallet
- If there's a critical bug, the DAO votes to **migrate** to a new contract, not pause the old one

### DAO Structure

| Proposal Type | Quorum | Pass Threshold | Execution |
|---------------|--------|----------------|-----------|
| Harness upgrade | 30% of staked tokens | 66% | Timelock: 14 days |
| New benchmark addition | 20% of staked tokens | 60% | Timelock: 7 days |
| Parameter change (stake, rewards) | 25% of staked tokens | 66% | Timelock: 7 days |
| Emergency migration | 40% of staked tokens | 75% | Timelock: 3 days |
| Treasury spend | 20% of staked tokens | 60% | Timelock: 7 days |

**Voting power = Reputation score × Stake**

This prevents whale dominance. A rich newcomer with 1M $BENCH but 0 reputation has less power than a Master validator with 50K $BENCH and 500 reputation.

---

## 6. Economic Model: Sustainable Without VCs

### No Token Sale

- **Initial distribution**: 100% to community
  - 40%: Retroactive airdrop to open-source ML contributors (Hugging Face, EleutherAI, etc.)
  - 30%: Validator rewards pool (emitted over 4 years)
  - 20%: DAO treasury (governed by community)
  - 10%: Bug bounty + security fund

### Revenue

| Source | Flows To |
|--------|----------|
| API query fees (commercial users) | 70% to validators, 30% to treasury |
| Challenge bonds (slashed stake) | 80% to challenger, 20% burns |
| Model publisher bounties | 100% to validators who test that model |

### Validator Economics

| Model Size | Time to Benchmark | Reward | Estimated Cost | Net Profit |
|------------|-------------------|--------|----------------|------------|
| 7B | 2 hours | 5 $BENCH | $2 | +$3 |
| 13B | 4 hours | 12 $BENCH | $5 | +$7 |
| 70B | 18 hours | 80 $BENCH | $40 | +$40 |
| 405B | 72 hours | 400 $BENCH | $200 | +$200 |

*(Assumes $BENCH = $1 for illustration)*

**The key**: Rewards scale with compute cost. A botnet operator running 1,000 fake 7B validations earns $3K but spent $2K on cloud compute. The profit margin is thin — and one successful challenge wipes out 10 honest validations' worth of profit.

---

## 7. Open Questions for the Community

These are not design flaws to be solved by a core team. They are **parameters to be tuned by the DAO**.

1. **How many endorsements for Tier 1?** 2? 3? 5?
2. **Should we allow anonymous validators if they have strong endorsements?** Or require some identity layer?
3. **What happens if a popular model checkpoint is updated?** Do we re-benchmark automatically? Who pays?
4. **How do we handle quantized models (4-bit, 8-bit)?** Are they "the same model" or a variant?
5. **Should there be a "right to be forgotten" for models?** If a model publisher wants their model delisted, can the DAO honor that?

---

## 8. The Honest Bottom Line

A fully open-source, community-driven benchmark network **can** resist 51% VM attacks — but not through any single mechanism. It requires **defense in depth**:

| Layer | Cost to Attack |
|-------|---------------|
| Web-of-Trust | Social engineering 3,000 people |
| Progressive Trust | 6+ months of honest behavior |
| Challenge Markets | Risk losing $5K per fake submission |
| Statistical Detection | Botnets auto-flagged within hours |
| Timing Proofs | Need bare-metal GPUs, not VMs |
| Federated Shards | Must dominate multiple continents |

**No single layer is perfect. Together, they make attack irrational.**

This is how Bitcoin survived 15 years without a CEO. Not because it's unhackable, but because hacking it costs more than it's worth.

ModelBench can do the same for AI trustworthiness.

---

*Document Version: 2.0 — Community-Driven Defense*
*Date: 2026-07-28*
*Status: Open for Community Review*
