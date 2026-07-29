"""Merkle tree fingerprint over ordered binary chunks.

Phase 0 uses chunk digests of serialized tensors / files. Production will stream
safetensors / GGUF without loading full weights into RAM.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable, Sequence
from pathlib import Path


def _leaf(data: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + data).digest()


def _node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def merkle_root(chunks: Sequence[bytes]) -> str:
    if not chunks:
        empty = hashlib.sha256(b"").hexdigest()
        return f"sha256:{empty}"
    level = [_leaf(c) for c in chunks]
    while len(level) > 1:
        if len(level) % 2 == 1:
            level.append(level[-1])
        level = [_node(level[i], level[i + 1]) for i in range(0, len(level), 2)]
    return "sha256:" + level[0].hex()


def fingerprint_chunks(chunks: Iterable[bytes]) -> str:
    return merkle_root(list(chunks))


def fingerprint_bytes(data: bytes, chunk_size: int = 1 << 20) -> str:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    chunks = [data[i : i + chunk_size] for i in range(0, max(len(data), 1), chunk_size)]
    if not data:
        chunks = [b""]
    return merkle_root(chunks)


def fingerprint_file(path: Path, chunk_size: int = 1 << 20) -> str:
    path = Path(path)
    chunks: list[bytes] = []
    with path.open("rb") as f:
        while True:
            block = f.read(chunk_size)
            if not block:
                break
            chunks.append(block)
    if not chunks:
        chunks = [b""]
    return merkle_root(chunks)
