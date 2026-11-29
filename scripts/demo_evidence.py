"""Classroom demo: evidence integrity with SHA-256 and HMAC-SHA256.

Builds a manifest for an evidence file, verifies it, then changes one byte
in memory and shows that verification fails. The evidence file on disk is
never modified.

Usage:
    python scripts/demo_evidence.py data/samples/syn-scan.json
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from netdefender.analyzer import analyze  # noqa: E402
from netdefender.evidence import build_manifest, verify_manifest  # noqa: E402
from netdefender.parser import parse_json  # noqa: E402


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: python scripts/demo_evidence.py <evidence.json>")
        return 2
    path = Path(sys.argv[1])
    evidence = path.read_bytes()
    # Demo-only key. A real deployment would load a protected secret.
    secret = os.environ.get("NETDEFENDER_DEMO_SECRET", "classroom-demo-key").encode()

    findings = analyze(parse_json(evidence.decode("utf-8")))
    manifest = build_manifest(findings, evidence, secret)
    print(f"Evidence file : {path}")
    print(f"Findings      : {manifest['finding_count']}")
    print(f"SHA-256       : {manifest['evidence_sha256']}")
    print(f"HMAC-SHA256   : {manifest['evidence_hmac_sha256']}")
    print()
    print("1) Verify the original evidence ->", "VALID" if verify_manifest(evidence, manifest, secret) else "INVALID")

    tampered = bytearray(evidence)
    index = evidence.index(b"192.0.2.10")
    tampered[index + len("192.0.2.1")] = ord("9")  # 192.0.2.10 -> 192.0.2.19
    print("2) Change one byte (source IP 192.0.2.10 -> 192.0.2.19) and verify ->",
          "VALID" if verify_manifest(bytes(tampered), manifest, secret) else "INVALID (tampering detected)")

    print("3) Verify the original with the wrong key ->",
          "VALID" if verify_manifest(evidence, manifest, b"wrong-key") else "INVALID (wrong key rejected)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
