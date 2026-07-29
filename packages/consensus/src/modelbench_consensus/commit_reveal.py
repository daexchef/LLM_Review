"""Two-phase commit-reveal session (local / testnet simulator)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime

from modelbench_schemas import ResultBundle, ResultCommitment, ResultReveal
from modelbench_schemas.hashing import commitment_hash, result_content_hash


@dataclass
class CommitRevealSession:
    """In-memory commit-reveal pool for a single model evaluation round."""

    model_fingerprint: str
    harness_image_digest: str
    commitments: dict[str, ResultCommitment] = field(default_factory=dict)
    reveals: dict[str, ResultReveal] = field(default_factory=dict)
    nonces: dict[str, str] = field(default_factory=dict)

    def commit(self, validator_id: str, bundle: ResultBundle, nonce: str) -> ResultCommitment:
        if validator_id in self.commitments:
            raise ValueError(f"validator already committed: {validator_id}")
        if bundle.model.fingerprint != self.model_fingerprint:
            raise ValueError("bundle fingerprint does not match session")
        if bundle.harness_image_digest != self.harness_image_digest:
            raise ValueError("harness digest mismatch")

        rhash = result_content_hash(bundle)
        chash = commitment_hash(rhash, nonce, validator_id)
        c = ResultCommitment(
            validator_id=validator_id,
            model_fingerprint=self.model_fingerprint,
            harness_image_digest=self.harness_image_digest,
            commitment_hash=chash,
            committed_at=datetime.now(UTC),
        )
        self.commitments[validator_id] = c
        self.nonces[validator_id] = nonce
        # stash pending bundle only client-side in production; here we keep for sim
        self._pending: dict[str, ResultBundle] = getattr(self, "_pending", {})
        self._pending[validator_id] = bundle
        return c

    def reveal(self, validator_id: str, bundle: ResultBundle, nonce: str) -> ResultReveal:
        if validator_id not in self.commitments:
            raise ValueError("no commitment for validator")
        if validator_id in self.reveals:
            raise ValueError("already revealed")

        rhash = result_content_hash(bundle)
        expected = commitment_hash(rhash, nonce, validator_id)
        prior = self.commitments[validator_id].commitment_hash
        if expected != prior:
            raise ValueError("reveal does not match commitment")

        rev = ResultReveal(
            commitment_hash=prior,
            nonce=nonce,
            result_hash=rhash,
            bundle=bundle,
            revealed_at=datetime.now(UTC),
        )
        self.reveals[validator_id] = rev
        return rev
