"""ModelBench operator CLI (Phase 0)."""

from __future__ import annotations

import secrets
from pathlib import Path

import typer
from modelbench_consensus import CommitRevealSession, ConsensusConfig, ConsensusEngine
from modelbench_fingerprint import fingerprint_bytes
from modelbench_harness import HarnessConfig, MockHarness
from modelbench_schemas.hashing import result_content_hash
from rich import print as rprint

app = typer.Typer(help="ModelBench — decentralized LLM trustworthiness foundation CLI")


@app.command()
def version() -> None:
    """Print package version."""
    rprint("[bold]modelbench[/bold] 0.1.0 (Phase 0 foundation)")


@app.command("fingerprint-file")
def fingerprint_file_cmd(
    path: Path,
    chunk_size: int = typer.Option(1 << 20, help="Chunk size in bytes"),
) -> None:
    """Compute Merkle fingerprint of a file (model weight fixture)."""
    p = Path(path)
    if not p.is_file():
        raise typer.BadParameter(f"not a file: {p}")
    data = p.read_bytes()
    fp = fingerprint_bytes(data, chunk_size=chunk_size)
    rprint(f"[green]{fp}[/green]")


@app.command()
def mock_run(
    model_name: str = typer.Option("mock-llm", "--model"),
    checkpoint_id: str = typer.Option("ckpt-1", "--checkpoint"),
    validator_id: str = typer.Option("validator-local", "--validator"),
    seed: int = typer.Option(42, "--seed"),
    param_b: float | None = typer.Option(7.0, "--params-b"),
) -> None:
    """Run deterministic mock harness and print composite score."""
    # Fingerprint from name+ckpt for demo stability
    material = f"{model_name}:{checkpoint_id}".encode()
    fp = fingerprint_bytes(material)
    harness = MockHarness(HarnessConfig(seed=seed))
    bundle = harness.run(
        model_name=model_name,
        checkpoint_id=checkpoint_id,
        model_fingerprint=fp,
        validator_id=validator_id,
        parameter_count_b=param_b,
    )
    rprint(bundle.model_dump_json(indent=2))
    rprint(f"[cyan]result_hash[/cyan] {result_content_hash(bundle)}")


@app.command()
def simulate_consensus(
    validators: int = typer.Option(7, min=1, max=100),
    model_name: str = typer.Option("mock-llm"),
    inject_outlier: bool = typer.Option(False, help="Make last validator diverge"),
) -> None:
    """Local multi-validator commit-reveal + consensus demo."""
    material = f"{model_name}:ckpt-1".encode()
    fp = fingerprint_bytes(material)
    cfg = HarnessConfig()
    harness = MockHarness(cfg)
    session = CommitRevealSession(
        model_fingerprint=fp,
        harness_image_digest=cfg.harness_image_digest,
    )

    for i in range(validators):
        vid = f"v{i:03d}"
        bundle = harness.run(
            model_name=model_name,
            checkpoint_id="ckpt-1",
            model_fingerprint=fp,
            validator_id=vid,
            parameter_count_b=7.0,
        )
        if inject_outlier and i == validators - 1:
            # Force outlier score
            bundle = bundle.model_copy(update={"composite_score": 1.0})
        nonce = secrets.token_hex(16)
        session.commit(vid, bundle, nonce)
        session.reveal(vid, bundle, nonce)

    engine = ConsensusEngine(ConsensusConfig(min_validators_confirmed=min(7, validators)))
    outcome = engine.from_session(session)
    rprint(
        {
            "status": outcome.status,
            "validator_count": outcome.validator_count,
            "mean_score": outcome.mean_score,
            "stdev": outcome.stdev,
            "inliers": outcome.inliers,
            "outliers": outcome.outliers,
        }
    )


if __name__ == "__main__":
    app()
