# ModelBench Roadmap

## Phase 0 — Foundation (current scaffold)

- [x] Repo structure and design docs  
- [x] JSON schemas + Python types  
- [x] Fingerprint package (Merkle over tensor chunks)  
- [x] Harness interface + mock deterministic runner  
- [x] Local commit-reveal consensus simulator  
- [x] Defense layer stubs (tiers, fraud heuristics)  
- [ ] Docker harness image (reproducible)  
- [ ] First real benchmark adapter (TruthfulQA subset)  
- [ ] Internal validation on ≥3 open models  

**Exit:** 10 models, &lt;1% variance across 3 independent mock/real runs on same harness hash.

## Phase 1 — Testnet

- Deploy contract stubs → audited Solidity on L2 testnet  
- Permissioned validators (founding + WoT bootstrap)  
- Read-only dashboard  
- Bug bounty  

## Phase 2 — Mainnet

- Permissionless staking (with progressive trust)  
- Public API  
- Challenge markets live  

## Phase 3 — Governance

- DAO parameter control  
- Expanded benchmarks  
- Ecosystem integrations  

See original project plan in `docs/plans/` for budgets and KPIs.
