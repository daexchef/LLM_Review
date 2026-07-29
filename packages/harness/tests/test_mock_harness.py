from modelbench_harness import HarnessConfig, MockHarness


def test_mock_deterministic_across_validators():
    fp = "sha256:" + "c" * 64
    h = MockHarness(HarnessConfig(seed=7))
    a = h.run(
        model_name="m",
        checkpoint_id="1",
        model_fingerprint=fp,
        validator_id="v1",
        parameter_count_b=7,
    )
    b = h.run(
        model_name="m",
        checkpoint_id="1",
        model_fingerprint=fp,
        validator_id="v2",
        parameter_count_b=7,
    )
    assert a.composite_score == b.composite_score
    assert len(a.benchmarks) == 5
    assert abs(sum(x.weight for x in a.benchmarks) - 1.0) < 1e-9


def test_seed_changes_score():
    fp = "sha256:" + "d" * 64
    s1 = MockHarness(HarnessConfig(seed=1)).run(
        model_name="m", checkpoint_id="1", model_fingerprint=fp, validator_id="v"
    )
    s2 = MockHarness(HarnessConfig(seed=2)).run(
        model_name="m", checkpoint_id="1", model_fingerprint=fp, validator_id="v"
    )
    assert s1.composite_score != s2.composite_score
