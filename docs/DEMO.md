# NetDefender Live Demo (about 3 minutes)

This demo runs on any Windows or Linux laptop with Python. It does not need the VMware lab or TShark: it uses the small sanitized event files in `data/samples/`, which follow the same rules as the lab captures shown in the presentation (TCP SYN scan, UDP scan, below-threshold control).

## One-time setup

```powershell
cd netdefender
python -m venv .venv
.\.venv\Scripts\Activate.ps1          # Linux: source .venv/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Demo steps

**1. Tests pass**

```powershell
python -m pytest -q
```

Expected: `20 passed` (the 17 tests from the submission plus 3 that check the demo samples).

**2. TCP SYN scan is detected (NET-RECON-001)**

```powershell
python -m netdefender.cli data/samples/syn-scan.json --html tcp-report.html
start tcp-report.html                 # Linux: xdg-open tcp-report.html
```

Point out: one source, one target, 11 distinct ports within 10 seconds. The threshold is 10 ports in 10 seconds.

**3. UDP scan is detected (NET-RECON-002)**

```powershell
python -m netdefender.cli data/samples/udp-scan.json
```

Point out: 10 distinct UDP ports. The UDP threshold is 8 ports in 10 seconds.

**4. Control: normal-looking traffic gives no finding**

```powershell
python -m netdefender.cli data/samples/control-below-threshold.json
```

Expected output: `[]`. Only 5 ports, so the rule does not fire just because TCP traffic exists.

**5. Evidence integrity (SHA-256 + HMAC-SHA256)**

```powershell
python scripts/demo_evidence.py data/samples/syn-scan.json
```

Expected: the original verifies as VALID, a one-byte change is INVALID (tampering detected), and the wrong key is INVALID. The file on disk is never modified.

## If something goes wrong

- `python` not found: use `py` on Windows.
- Activation blocked in PowerShell: run `Set-ExecutionPolicy -Scope Process Bypass` first, or skip activation and call `.\.venv\Scripts\python.exe` directly.
- The HTML reports (`tcp-report.html`) are local output; delete them after the demo.
