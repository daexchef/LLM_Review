# Protocol: Commit-Reveal

## Motivation

Prevent last-mover validators from copying honest scores during a round.

## Phases

### 1. Commit (window: configurable, default 24h)

Validator computes:

```
result_hash = sha256(canonical_json(ResultBundle))
commitment_hash = sha256(result_hash || "|" || nonce || "|" || validator_id)
```

On-chain (or coordinator) stores: `validator_id`, `model_fingerprint`, `harness_digest`, `commitment_hash`, `timestamp`.

The `ResultBundle` and `nonce` stay private until reveal.

### 2. Reveal (after commit window)

Validator publishes `ResultBundle`, `nonce`, and re-stated `result_hash`.

Verifier checks:

```
commitment_hash == sha256(result_hash || "|" || nonce || "|" || validator_id)
result_hash == sha256(canonical_json(ResultBundle))
```

### 3. Consensus

`ConsensusEngine` aggregates reveals with matching fingerprint + harness digest.

### 4. Challenge (default 72h)

Anyone may open a dispute per Community Defense Architecture Layer 3.

## Canonical JSON

- UTF-8  
- Object keys sorted  
- No insignificant whitespace  
- Datetimes as ISO-8601 with timezone  

Implementation: `modelbench_schemas.hashing.canonical_json_bytes`.
