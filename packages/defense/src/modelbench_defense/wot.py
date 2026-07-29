"""Web-of-trust endorsement graph (Layer 1 stub)."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import UTC, datetime


@dataclass
class EndorsementRecord:
    endorser_id: str
    endorsee_id: str
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))
    active: bool = True


@dataclass
class EndorsementGraph:
    """Directed endorsements; onboarding requires N active endorsers."""

    min_endorsements: int = 3
    edges: list[EndorsementRecord] = field(default_factory=list)
    reputation: dict[str, float] = field(default_factory=dict)

    def endorse(self, endorser_id: str, endorsee_id: str) -> EndorsementRecord:
        if endorser_id == endorsee_id:
            raise ValueError("self-endorsement forbidden")
        rec = EndorsementRecord(endorser_id=endorser_id, endorsee_id=endorsee_id)
        self.edges.append(rec)
        return rec

    def active_endorsers(self, endorsee_id: str) -> list[str]:
        return sorted(
            {
                e.endorser_id
                for e in self.edges
                if e.endorsee_id == endorsee_id and e.active
            }
        )

    def is_onboarded(self, validator_id: str) -> bool:
        return len(self.active_endorsers(validator_id)) >= self.min_endorsements

    def slash_endorser_reputation(self, endorser_id: str, fraction: float = 0.5) -> float:
        """If endorsee proves Sybil, endorser loses reputation (protocol intent)."""
        current = self.reputation.get(endorser_id, 100.0)
        new = current * (1.0 - fraction)
        self.reputation[endorser_id] = new
        return new

    def detect_new_validator_ring(self, max_age_peers: int | None = None) -> list[str]:
        """Flag endorsees only endorsed by other low-degree / new nodes (heuristic)."""
        # Simple: endorsee whose all endorsers have zero outbound history depth
        suspects: list[str] = []
        endorsers_of = {}
        for e in self.edges:
            if not e.active:
                continue
            endorsers_of.setdefault(e.endorsee_id, []).append(e.endorser_id)

        outbound_count = {}
        for e in self.edges:
            outbound_count[e.endorser_id] = outbound_count.get(e.endorser_id, 0) + 1

        for endorsee, endorsers in endorsers_of.items():
            if len(endorsers) < self.min_endorsements:
                continue
            if all(outbound_count.get(x, 0) <= 1 for x in endorsers):
                suspects.append(endorsee)
        return sorted(set(suspects))
