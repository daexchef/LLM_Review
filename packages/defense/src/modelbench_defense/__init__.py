"""Community defense layer stubs: tiers, WoT, statistical fraud flags."""

from modelbench_schemas import ValidatorTier

from modelbench_defense.fraud import FraudDetector, FraudFlag
from modelbench_defense.tiers import (
    TierPolicy,
    can_validate_model_size,
    tier_for_stats,
)
from modelbench_defense.wot import EndorsementGraph, EndorsementRecord

__all__ = [
    "EndorsementGraph",
    "EndorsementRecord",
    "FraudDetector",
    "FraudFlag",
    "TierPolicy",
    "ValidatorTier",
    "can_validate_model_size",
    "tier_for_stats",
]
