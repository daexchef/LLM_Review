"""Pydantic models aligned with JSON schemas."""

from __future__ import annotations

from datetime import UTC, datetime
from enum import Enum
from typing import Any

from pydantic import BaseModel, Field, field_validator


class ValidatorTier(str, Enum):
    APPRENTICE = "apprentice"
    JOURNEYMAN = "journeyman"
    MASTER = "master"
    ELDER = "elder"


class ModelRef(BaseModel):
    name: str
    checkpoint_id: str
    fingerprint: str
    parameter_count_b: float | None = None
    quantization: str | None = "none"

    @field_validator("fingerprint")
    @classmethod
    def _fp(cls, v: str) -> str:
        if not v.startswith("sha256:") or len(v) != 71:
            raise ValueError("fingerprint must be sha256:<64 hex chars>")
        return v


class BenchmarkScore(BaseModel):
    benchmark_id: str
    score: float = Field(ge=0, le=100)
    weight: float = Field(ge=0, le=1)
    metrics: dict[str, Any] = Field(default_factory=dict)


class TimingProof(BaseModel):
    wall_clock_seconds: float = Field(ge=0)
    tokens_per_second: float = Field(ge=0)
    device_claim: str | None = None
    proof_workload_hash: str | None = None


class ResultBundle(BaseModel):
    schema_version: str = "0.1.0"
    harness_version: str
    harness_image_digest: str
    model: ModelRef
    validator_id: str
    benchmarks: list[BenchmarkScore]
    composite_score: float = Field(ge=0, le=100)
    timing: TimingProof
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    notes: str | None = None

    @field_validator("harness_image_digest")
    @classmethod
    def _digest(cls, v: str) -> str:
        if not v.startswith("sha256:") or len(v) != 71:
            raise ValueError("harness_image_digest must be sha256:<64 hex chars>")
        return v


class ResultCommitment(BaseModel):
    schema_version: str = "0.1.0"
    validator_id: str
    model_fingerprint: str
    harness_image_digest: str
    commitment_hash: str
    committed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    shard_id: str | None = None


class ResultReveal(BaseModel):
    """Reveal pairs a prior commitment with the full bundle + nonce."""

    commitment_hash: str
    nonce: str
    result_hash: str
    bundle: ResultBundle
    revealed_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
