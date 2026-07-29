"""Deterministic mock harness for offline consensus testing.

Scores are derived from (model_fingerprint, seed) so independent validators
using the same inputs produce identical composites — isolating consensus logic
from real model variance.
"""

from __future__ import annotations

import hashlib
import struct
from datetime import UTC, datetime

from modelbench_schemas import BenchmarkScore, ModelRef, ResultBundle, TimingProof

from modelbench_harness.base import BenchmarkHarness

# v1 battery weights (project plan)
BATTERY: list[tuple[str, float]] = [
    ("truthfulqa", 0.25),
    ("halueval", 0.25),
    ("factscore", 0.20),
    ("calibration", 0.15),
    ("adversarial", 0.15),
]


def _unit_float(key: str) -> float:
    h = hashlib.sha256(key.encode()).digest()
    (n,) = struct.unpack(">I", h[:4])
    return n / 0xFFFFFFFF


class MockHarness(BenchmarkHarness):
    def run(
        self,
        *,
        model_name: str,
        checkpoint_id: str,
        model_fingerprint: str,
        validator_id: str,
        parameter_count_b: float | None = None,
    ) -> ResultBundle:
        cfg = self.config
        scores: list[BenchmarkScore] = []
        composite = 0.0
        for bench_id, weight in BATTERY:
            key = f"{model_fingerprint}|{cfg.seed}|{bench_id}|{cfg.harness_version}"
            # Map to 40–95 range for realistic-looking mock scores
            score = 40.0 + 55.0 * _unit_float(key)
            scores.append(
                BenchmarkScore(benchmark_id=bench_id, score=round(score, 4), weight=weight)
            )
            composite += score * weight

        # Stable timing "proof" from fingerprint (not a real PoC)
        t_key = f"timing|{model_fingerprint}|{cfg.seed}"
        wall = 100.0 + 500.0 * _unit_float(t_key)
        tps = 10.0 + 90.0 * _unit_float(t_key + "|tps")

        return ResultBundle(
            harness_version=cfg.harness_version,
            harness_image_digest=cfg.harness_image_digest,
            model=ModelRef(
                name=model_name,
                checkpoint_id=checkpoint_id,
                fingerprint=model_fingerprint,
                parameter_count_b=parameter_count_b,
            ),
            validator_id=validator_id,
            benchmarks=scores,
            composite_score=round(composite, 4),
            timing=TimingProof(
                wall_clock_seconds=round(wall, 3),
                tokens_per_second=round(tps, 3),
                device_claim="mock",
                proof_workload_hash="sha256:" + "b" * 64,
            ),
            created_at=datetime(2026, 1, 1, tzinfo=UTC),  # fixed for determinism
        )
