"""Statistical fraud detection heuristics (Layer 4 stubs)."""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import datetime

from modelbench_schemas import ResultBundle


@dataclass(frozen=True)
class FraudFlag:
    code: str
    severity: str  # "info" | "warn" | "critical"
    message: str
    related_validators: tuple[str, ...] = ()


class FraudDetector:
    """Pure functions over revealed bundles — no chain dependency."""

    def __init__(
        self,
        *,
        identical_score_threshold: int = 5,
        sigma_outlier: float = 3.0,
        sync_window_seconds: float = 2.0,
        min_sync_group: int = 5,
    ) -> None:
        self.identical_score_threshold = identical_score_threshold
        self.sigma_outlier = sigma_outlier
        self.sync_window_seconds = sync_window_seconds
        self.min_sync_group = min_sync_group

    def analyze(self, bundles: Sequence[ResultBundle]) -> list[FraudFlag]:
        flags: list[FraudFlag] = []
        flags.extend(self._identical_composites(bundles))
        flags.extend(self._sigma_outliers(bundles))
        flags.extend(self._synchronized_timestamps(bundles))
        return flags

    def _identical_composites(self, bundles: Sequence[ResultBundle]) -> list[FraudFlag]:
        # Exact composite match clustering (botnets often clone outputs)
        rounded = Counter(round(b.composite_score, 6) for b in bundles)
        flags: list[FraudFlag] = []
        for score, count in rounded.items():
            if count >= self.identical_score_threshold:
                vids = tuple(
                    b.validator_id
                    for b in bundles
                    if round(b.composite_score, 6) == score
                )
                flags.append(
                    FraudFlag(
                        code="identical_score_cluster",
                        severity="critical",
                        message=f"{count} validators share composite {score}",
                        related_validators=vids,
                    )
                )
        return flags

    def _sigma_outliers(self, bundles: Sequence[ResultBundle]) -> list[FraudFlag]:
        if len(bundles) < 5:
            return []
        scores = [b.composite_score for b in bundles]
        mean = sum(scores) / len(scores)
        var = sum((s - mean) ** 2 for s in scores) / len(scores)
        std = var**0.5
        if std < 1e-9:
            return []
        flags: list[FraudFlag] = []
        for b in bundles:
            z = abs(b.composite_score - mean) / std
            if z >= self.sigma_outlier:
                flags.append(
                    FraudFlag(
                        code="sigma_outlier",
                        severity="warn",
                        message=f"{b.validator_id} composite z={z:.2f}",
                        related_validators=(b.validator_id,),
                    )
                )
        return flags

    def _synchronized_timestamps(self, bundles: Sequence[ResultBundle]) -> list[FraudFlag]:
        # Group by created_at within sync_window
        by_ts: dict[float, list[str]] = defaultdict(list)
        for b in bundles:
            ts = b.created_at
            if isinstance(ts, datetime):
                epoch = ts.timestamp()
            else:
                continue
            # bucket
            bucket = round(epoch / self.sync_window_seconds) * self.sync_window_seconds
            by_ts[bucket].append(b.validator_id)

        flags: list[FraudFlag] = []
        for bucket, vids in by_ts.items():
            if len(vids) >= self.min_sync_group:
                flags.append(
                    FraudFlag(
                        code="synchronized_timestamps",
                        severity="warn",
                        message=f"{len(vids)} submissions within {self.sync_window_seconds}s window",
                        related_validators=tuple(sorted(vids)),
                    )
                )
        return flags
