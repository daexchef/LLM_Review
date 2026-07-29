from modelbench_fingerprint import fingerprint_bytes, merkle_root


def test_empty_and_single_stable():
    a = fingerprint_bytes(b"")
    b = fingerprint_bytes(b"")
    assert a == b
    assert a.startswith("sha256:")


def test_order_matters():
    r1 = merkle_root([b"a", b"b"])
    r2 = merkle_root([b"b", b"a"])
    assert r1 != r2


def test_chunk_boundary_deterministic():
    data = b"x" * 3000
    assert fingerprint_bytes(data, chunk_size=1000) == fingerprint_bytes(data, chunk_size=1000)
    assert fingerprint_bytes(data, chunk_size=1000) != fingerprint_bytes(data, chunk_size=500)
