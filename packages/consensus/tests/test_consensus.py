import secrets

from modelbench_consensus import CommitRevealSession, ConsensusConfig, ConsensusEngine
from modelbench_harness import HarnessConfig, MockHarness


def _round(n: int, outlier: bool = False):
    fp = "sha256:" + "e" * 64
    cfg = HarnessConfig()
    h = MockHarness(cfg)
    session = CommitRevealSession(fp, cfg.harness_image_digest)
    for i in range(n):
        vid = f"v{i}"
        b = h.run(
            model_name="m",
            checkpoint_id="1",
            model_fingerprint=fp,
            validator_id=vid,
            parameter_count_b=7,
        )
        if outlier and i == n - 1:
            b = b.model_copy(update={"composite_score": 0.0})
        nonce = secrets.token_hex(8)
        session.commit(vid, b, nonce)
        session.reveal(vid, b, nonce)
    return session


def test_confirmed_with_seven_honest():
    session = _round(7)
    out = ConsensusEngine(ConsensusConfig()).from_session(session)
    assert out.status == "confirmed"
    assert out.mean_score is not None
    assert not out.outliers


def test_preliminary_with_three():
    session = _round(3)
    out = ConsensusEngine(ConsensusConfig()).from_session(session)
    assert out.status == "preliminary"


def test_outlier_detected():
    session = _round(7, outlier=True)
    out = ConsensusEngine(ConsensusConfig(max_abs_deviation=2.0)).from_session(session)
    assert "v6" in out.outliers
    # 6 honest inliers → preliminary (≥3), not confirmed (≥7)
    assert out.status == "preliminary"
    assert out.validator_count == 6

def test_bad_reveal_rejected():
    fp = "sha256:" + "f" * 64
    cfg = HarnessConfig()
    h = MockHarness(cfg)
    session = CommitRevealSession(fp, cfg.harness_image_digest)
    b = h.run(model_name="m", checkpoint_id="1", model_fingerprint=fp, validator_id="v0")
    session.commit("v0", b, "nonce-a")
    try:
        session.reveal("v0", b, "nonce-b")
        assert False, "should have raised"
    except ValueError as e:
        assert "commitment" in str(e).lower() or "match" in str(e).lower()
