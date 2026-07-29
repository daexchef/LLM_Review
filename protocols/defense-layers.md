# Protocol: Defense Layers

Mapped from Community Defense Architecture v2.

| Layer | Mechanism | Phase 0 code |
|-------|-----------|--------------|
| 1 | Web-of-trust endorsements | `EndorsementGraph` |
| 2 | Progressive tiers | `tier_for_stats`, `can_validate_model_size` |
| 3 | Challenge markets | Types + protocol only |
| 4 | Statistical fraud | `FraudDetector` |
| 5 | Timing proof-of-compute | `TimingProof` fields on `ResultBundle` |
| 6 | Federated shards | `shard_id` on commitments |

Parameters (endorsement count, stake, jury size) are governance-tunable and must not be permanently hard-coded in immutable logic without DAO upgrade path.
