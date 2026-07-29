"""Canonical JSON serialization and hashing for commitments."""

from __future__ import annotations

import hashlib
from typing import Any

import orjson


def canonical_json_bytes(obj: Any) -> bytes:
    """Deterministic JSON: sorted keys, no whitespace, UTC-friendly strings."""
    if hasattr(obj, "model_dump"):
        obj = obj.model_dump(mode="json")
    return orjson.dumps(obj, option=orjson.OPT_SORT_KEYS)


def sha256_hex(data: bytes) -> str:
    return "sha256:" + hashlib.sha256(data).hexdigest()


def result_content_hash(bundle: Any) -> str:
    """Hash of ResultBundle without ephemeral fields if present."""
    return sha256_hex(canonical_json_bytes(bundle))


def commitment_hash(result_hash: str, nonce: str, validator_id: str) -> str:
    material = f"{result_hash}|{nonce}|{validator_id}".encode()
    return sha256_hex(material)
