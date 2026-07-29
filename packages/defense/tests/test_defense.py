from datetime import UTC, datetime

from modelbench_defense import (
    EndorsementGraph,
    FraudDetector,
    can_validate_model_size,
    tier_for_stats,
)
from modelbench_harness import HarnessConfig, MockHarness
from modelbench_schemas import ValidatorTier as VT


def test_tier_size_gates():
    assert can_validate_model_size(VT.APPRENTICE, 13.0)
    assert not can_validate_model_size(VT.APPRENTICE, 70.0)
    assert can_validate_model_size(VT.MASTER, 405.0)


def test_tier_progression():
    assert tier_for_stats(confirmed_evaluations=0, consensus_rate=1.0, endorsements=3) == VT.APPRENTICE
    assert (
        tier_for_stats(confirmed_evaluations=10, consensus_rate=0.85, endorsements=3)
        == VT.JOURNEYMAN
    )


def test_wot_onboarding():
    g = EndorsementGraph(min_endorsements=3)
    g.endorse("a", "newbie")
    g.endorse("b", "newbie")
    assert not g.is_onboarded("newbie")
    g.endorse("c", "newbie")
    assert g.is_onboarded("newbie")


def test_identical_cluster_flag():
    fp = "sha256:" + "1" * 64
    h = MockHarness(HarnessConfig())
    bundles = []
    for i in range(6):
        b = h.run(
            model_name="m",
            checkpoint_id="1",
            model_fingerprint=fp,
            validator_id=f"v{i}",
        )
        # force identical timestamps + scores already identical from mock
        b = b.model_copy(update={"created_at": datetime(2026, 1, 1, tzinfo=UTC)})
        bundles.append(b)
    flags = FraudDetector(identical_score_threshold=5, min_sync_group=5).analyze(bundles)
    codes = {f.code for f in flags}
    assert "identical_score_cluster" in codes
    assert "synchronized_timestamps" in codes


# re-export check
def test_validator_tier_import():
    assert True
