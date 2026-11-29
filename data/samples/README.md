# Sample Data

Small, sanitized network-event fixtures (documentation addresses from 192.0.2.0/24, RFC 5737). They are used by the automated tests and the live demo in `docs/DEMO.md`.

| File | Scenario | Expected result |
|---|---|---|
| `syn-scan.json` | TCP SYN probes to 11 ports in 10 s | `NET-RECON-001` |
| `udp-scan.json` | UDP probes to 10 ports in 10 s | `NET-RECON-002` |
| `control-below-threshold.json` | TCP SYN probes to 5 ports | no finding |

Do not commit:

- real credentials
- private keys
- sensitive host information
- unrestricted public network captures
- traffic from systems outside the controlled NetDefender lab
