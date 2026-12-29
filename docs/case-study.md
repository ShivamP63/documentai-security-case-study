# DocumentAI security case study

[Portfolio overview](../README.md) · [Hands-on replay demo](../demo/README.md)

## The problem

Document-processing systems cross several trust boundaries in one request. An upload goes from browser to API to file storage. Retrieval brings document text back into an AI feature. A release may also affect other workloads operating beside the application. I focused on proving who could read what, making suspicious behavior explainable, and rehearsing recovery before approving a release.

**Stack** — FastAPI, PostgreSQL/pgvector, React, Docker, Alembic, Playwright, Semgrep, Trivy, Gitleaks, and OWASP ZAP.

## What I built and verified

| Domain | Control or decision | How I checked it |
| --- | --- | --- |
| Authentication | Database-backed rate limits and session revocation | Concurrent requests, session invalidation, and account recovery regression tests on disposable PostgreSQL |
| Document and AI isolation | Owner-scoped retrieval before model-context assembly | Cross-account access tests and a scripted model that captured the passages supplied by the application |
| Browser and container | Restrictive browser headers and a non-root API with read-only root filesystem | Playwright, a local header demo, passive ZAP, and container runtime inspection |
| Release controls | A scanner gate that requires complete reports and tracks time-limited exceptions | Missing-report negative tests, scanner output review, and a synthetic secret detection control |
| Incident response | Eight offline detections and four simulated investigations | Synthetic replay, duplicate handling, out-of-order events, and benign counterexamples |
| Disaster recovery | Compatible image rollback and app-only database and PDF recovery | Approved image identity, schema guard, paired recovery manifest, and a separate neighboring-service sentinel |

## Decisions that mattered

### Fail the release gate when the evidence is incomplete

A scanner can finish while still reporting incomplete analysis. The gate now requires the expected reports and treats analysis gaps as coverage failures. The historical exception review stayed useful for triage. Two partial parses in the final source rerun kept the release gate blocked. Passive ZAP found one informational alert in the isolated lab.

### Separate a detection from an incident conclusion

Repeated failed sign-ins can indicate guessing or legitimate mistakes. The analysis considered time, successful sign-ins, and the quality of source attribution before classifying a simulated event. The public demo reproduces a single-account threshold, duplicate suppression, and out-of-order replay with fake events. The larger lab also evaluated source-based detections and documented the coverage limitations of shared or untrusted addresses.

### Separate API rollback from data recovery

The image rollback restored the exact prior image in **14.61 seconds** on the local fixture while leaving the candidate schema in place. An unknown schema stopped the rollback decision. A separate app-only restore matched two PDFs and five table counts, and the negative control detected a missing PDF and a changed file. The synthetic neighboring service remained stable during both exercises.

## Validation boundaries

- The final audit recorded **172 application tests**, **56 portfolio tests**, **3 browser checks**, and **1 local header demo** passing.
- The offline replay accepted **89 historical lab events** with zero rejects. Eight KQL rules and one DCR transform parsed offline. Microsoft Sentinel execution remains deferred.
- The rollback timings came from disposable AMD64 fixtures with a synthetic migration. Checking the exact production artifact pair, schema transition, and full observation window is a later release gate.
- The approved control-plane containment and branch protection were verified separately from the lab work. Production rollout remains deferred pending artifact scanning, recovery readiness, and a separately approved release window.

[Run the synthetic detection demo](../demo/README.md)
