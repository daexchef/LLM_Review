# Smart Contracts (Phase 1+)

Solidity stubs for the ModelBench consensus layer. **Not audited. Not for mainnet.**

| Contract | Intent |
|----------|--------|
| `IValidatorRegistry` | Stake, reputation, tiers, endorsements |
| `IBenchmarkRegistry` | Approved harness digests |
| `ISubmissionPool` | Commit-reveal |
| `IConsensusEngine` | Agreement + slash/reward hooks |
| `IModelRegistry` | Model metadata + fingerprints |

Target: Ethereum L2 (Base / Arbitrum). Interfaces only in this scaffold.
