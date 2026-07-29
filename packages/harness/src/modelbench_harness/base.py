"""Abstract harness contract."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass

from modelbench_schemas import ResultBundle


@dataclass(frozen=True)
class HarnessConfig:
    harness_version: str = "0.1.0-mock"
    harness_image_digest: str = (
        "sha256:" + "a" * 64
    )  # placeholder until Docker image is published
    seed: int = 42
    temperature: float = 0.0


class BenchmarkHarness(ABC):
    """Runs the frozen benchmark battery against a model backend."""

    def __init__(self, config: HarnessConfig | None = None) -> None:
        self.config = config or HarnessConfig()

    @abstractmethod
    def run(
        self,
        *,
        model_name: str,
        checkpoint_id: str,
        model_fingerprint: str,
        validator_id: str,
        parameter_count_b: float | None = None,
    ) -> ResultBundle:
        """Execute benchmarks and return a validated ResultBundle."""
