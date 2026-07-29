"""Progressive trust tiers (Community Defense Layer 2)."""

from __future__ import annotations

from dataclasses import dataclass

from modelbench_schemas import ValidatorTier


@dataclass(frozen=True)
class TierPolicy:
    """Eligibility by model size (billions of parameters)."""

    apprentice_max_b: float = 13.0
    journeyman_max_b: float = 70.0
    # master/elder: unbounded for open-weight Phase 0

    def max_model_size_b(self, tier: ValidatorTier) -> float:
        if tier == ValidatorTier.APPRENTICE:
            return self.apprentice_max_b
        if tier == ValidatorTier.JOURNEYMAN:
            return self.journeyman_max_b
        return float("inf")


def can_validate_model_size(
    tier: ValidatorTier,
    parameter_count_b: float,
    policy: TierPolicy | None = None,
) -> bool:
    policy = policy or TierPolicy()
    return parameter_count_b <= policy.max_model_size_b(tier)


def tier_for_stats(
    *,
    confirmed_evaluations: int,
    consensus_rate: float,
    endorsements: int,
    master_endorsements: int = 0,
    elected_elder: bool = False,
) -> ValidatorTier:
    """Map activity stats → tier (simplified; chain will own source of truth)."""
    if elected_elder and confirmed_evaluations >= 200 and consensus_rate >= 0.95:
        return ValidatorTier.ELDER
    if (
        confirmed_evaluations >= 50
        and consensus_rate >= 0.90
        and master_endorsements >= 2
    ):
        return ValidatorTier.MASTER
    if confirmed_evaluations >= 10 and consensus_rate >= 0.80:
        return ValidatorTier.JOURNEYMAN
    if endorsements >= 3:
        return ValidatorTier.APPRENTICE
    # Not fully onboarded — still treat as apprentice for local sim
    return ValidatorTier.APPRENTICE
