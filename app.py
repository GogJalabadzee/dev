# DevSecOps Pipeline Demo

A minimal **intentionally vulnerable** Flask app wired to a GitHub Actions
DevSecOps pipeline. Used as the practical part of a bachelor thesis to
demonstrate automated security controls in CI/CD: **SAST, SCA, Container
Scanning, SBOM, DAST + a security gate**.

The pipeline is tuned to run **all green** (happy path) while still producing
real findings (Security tab + artifacts) for screenshots and metrics.

## What it contains

| File | Purpose |
|---|---|
| `app.py` | Flask app with 3 intentional issues (hardcoded secret, SQL injection, debug mode) |
| `requirements.txt` | Dependencies pinned to versions with known CVEs (for SCA findings) |
| `Dockerfile` | Builds in ~20s |
| `.github/workflows/devsecops.yml` | The 7-job DevSecOps pipeline |

## Pipeline jobs → thesis chapters

| Job | Tool | Thesis section |
|---|---|---|
| Secret Scanning | gitleaks | 5.3 |
| SAST | Semgrep + CodeQL | 6.1 |
| SCA | Trivy (fs) | 6.3 |
| Container Scan | Trivy (image) | 6.4 |
| SBOM | Syft (CycloneDX) | 6.5 |
| DAST | OWASP ZAP | 6.2 |
| Security Gate / Deploy | GitHub Actions | 5.3 / 8.2 |

## Setup (5 steps)

1. Create a **new, PUBLIC** repo on your **personal** GitHub account
   (public = free CodeQL + Security tab).
2. Put these files in it.
3. Push:

   ```bash
   git init
   git add .
   git commit -m "DevSecOps pipeline demo"
   git branch -M main
   git remote add origin https://github.com/<your-username>/<repo>.git
   git push -u origin main
   ```

4. In the repo: **Settings → Code security →** enable Code scanning (if prompted).
5. Open the **Actions** tab — the pipeline runs automatically and all jobs go
   green. Findings appear under the **Security** tab and as run **Artifacts**
   (SBOM, ZAP report).

## Show the gate working (red → green)

The happy path keeps the gate report-only. To demonstrate that the gate
actually blocks bad code, in `.github/workflows/devsecops.yml`, job `sca`,
change:

```yaml
          exit-code: '0'   ->   exit-code: '1'
```

Push it: the SCA job turns **red** and the `deploy` job is **skipped** —
proving the security gate stops a vulnerable build. Revert to `'0'` for green.

## Evidence to collect for the thesis

- Green Actions run (all jobs passing) — happy path.
- Security tab with Semgrep/Trivy findings — for the Detection Rate table (9.1).
- `sbom.cyclonedx.json` artifact — SBOM (6.5).
- `zap-report.html` artifact — DAST results (6.2).
- The red run after flipping `exit-code: '1'` — gate demonstration (5.3).
