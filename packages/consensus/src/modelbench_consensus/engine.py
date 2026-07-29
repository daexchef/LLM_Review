"""Multi-party score consensus."""

from __future__ import annotations

import statistics
from dataclasses import dataclass

from modelbench_schemas import ResultBundle

from modelbench_consensus.commit_reveal import CommitRevealSession


@dataclass(frozen=True)
class ConsensusConfig:
    min_validators_preliminary: int = 3
    min_validators_confirmed: int = 7
    # Absolute percentage points around the mean
    max_abs_deviation: float = 2.0
    require_identical_fingerprint: bool = True
    require_identical_harness: bool = True


@dataclass(frozen=True)
class ConsensusOutcome:
    status: str  # "insufficient" | "preliminary" | "confirmed" | "diverged"
    validator_count: int
    mean_score: float | None
    stdev: float | None
    inliers: list[str]
    outliers: list[str]
    model_fingerprint: str | None
    harness_image_digest: str | None

    @property
    def ok(self) -> bool:
        return self.status in ("preliminary", "confirmed")


class ConsensusEngine:
    def __init__(self, config: ConsensusConfig | None = None) -> None:
        self.config = config or ConsensusConfig()

    def from_session(self, session: CommitRevealSession) -> ConsensusOutcome:
        bundles = [r.bundle for r in session.reveals.values()]
        return self.evaluate(bundles)

    def evaluate(self, bundles: list[ResultBundle]) -> ConsensusOutcome:
        if not bundles:
            return ConsensusOutcome(
                status="insufficient",
                validator_count=0,
                mean_score=None,
                stdev=None,
                inliers=[],
                outliers=[],
                model_fingerprint=None,
                harness_image_digest=None,
            )

        cfg = self.config
        fp = bundles[0].model.fingerprint
        harness = bundles[0].harness_image_digest

        if cfg.require_identical_fingerprint and any(
            b.model.fingerprint != fp for b in bundles
        ):
            return ConsensusOutcome(
                status="diverged",
                validator_count=len(bundles),
                mean_score=None,
                stdev=None,
                inliers=[],
                outliers=[b.validator_id for b in bundles],
                model_fingerprint=None,
                harness_image_digest=None,
            )

        if cfg.require_identical_harness and any(
            b.harness_image_digest != harness for b in bundles
        ):
            return ConsensusOutcome(
                status="diverged",
                validator_count=len(bundles),
                mean_score=None,
                stdev=None,
                inliers=[],
                outliers=[b.validator_id for b in bundles],
                model_fingerprint=fp,
                harness_image_digest=None,
            )

        scores = {b.validator_id: b.composite_score for b in bundles}
        values = list(scores.values())

        # Robust center: median resists a single extreme fraud score pulling the mean
        center = statistics.median(values)
        inliers: list[str] = []
        outliers: list[str] = []
        for vid, sc in scores.items():
            if abs(sc - center) <= cfg.max_abs_deviation:
                inliers.append(vid)
            else:
                outliers.append(vid)

        n = len(inliers)
        if n < cfg.min_validators_preliminary:
            status = "insufficient"
        elif n < cfg.min_validators_confirmed:
            status = "preliminary"
        else:
            status = "confirmed"

        inlier_scores = [scores[v] for v in inliers] or values
        return ConsensusOutcome(
            status=status,
            validator_count=n,
            mean_score=round(statistics.fmean(inlier_scores), 4),
            stdev=round(
                statistics.pstdev(inlier_scores) if len(inlier_scores) > 1 else 0.0, 4
            ),
            inliers=sorted(inliers),
            outliers=sorted(outliers),
            model_fingerprint=fp,
            harness_image_digest=harness,
        )
