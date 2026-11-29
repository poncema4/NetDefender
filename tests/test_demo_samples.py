"""The classroom demo samples produce the documented outcomes."""

from pathlib import Path

from netdefender.analyzer import analyze
from netdefender.parser import parse_json

SAMPLES = Path(__file__).resolve().parents[1] / "data" / "samples"


def _rule_ids(name: str) -> list[str]:
    events = parse_json((SAMPLES / name).read_text(encoding="utf-8"))
    return [finding.rule_id for finding in analyze(events)]


def test_tcp_syn_sample_fires_recon_001():
    assert _rule_ids("syn-scan.json") == ["NET-RECON-001"]


def test_udp_sample_fires_recon_002():
    assert _rule_ids("udp-scan.json") == ["NET-RECON-002"]


def test_below_threshold_control_has_no_finding():
    assert _rule_ids("control-below-threshold.json") == []
