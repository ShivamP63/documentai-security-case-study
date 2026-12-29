# DocumentAI Security Operations

**Application security, DevSecOps, and incident response for a document AI application.**

I turned a document upload, search, and question-answering app into a repeatable security lab. The project covers defensive regression testing, release controls, security-event replay, and recovery. Tests and incident exercises used synthetic data in a disposable environment.

[Technical case study](docs/case-study.md) · [Run the detection demo](demo/README.md) · [Public Document AI application](https://github.com/ShivamP63/intelligent-document-ai-platform)

| Area | Verified result |
| --- | --- |
| Application and portfolio testing | **172 application tests** and **56 portfolio tests** passed |
| Browser verification | **3/3** end-to-end checks and **1/1** simulation of hosted security headers passed |
| Detection engineering | **8 detection rules** evaluated with offline replay and **4 simulated investigations** documented |
| Recovery | **5 local rehearsal cases** passed. Image rollback reached readiness in **14.61 seconds**, and app-only recovery verified two PDFs and five table counts |
| Project cost | **CAD $0** incremental spend |

![Document AI workspace showing an uploaded synthetic PDF in the isolated lab](assets/document-workspace.png)

*The application running in the isolated lab with a synthetic account and document.*

## Engineering highlights

- **Protect document access.** Verified that document ownership is enforced in the API and retrieval layer. Exercised session revocation, rate limiting, and account recovery against disposable PostgreSQL.
- **Build a defensible release gate.** Reviewed static analysis, dependency and image scanning, secret detection, and a passive browser scan. Updated the local gate to fail when a scanner report is incomplete.
- **Turn telemetry into investigations.** Replayed structured security events into an offline detection harness. Used timing, event context, and negative cases to distinguish an alert from evidence of an incident.
- **Prove recovery.** Tested image rollback independently of database migration. Matched restored PDF checksums and application records while a neighboring service fixture stayed healthy.

## Lab architecture

```mermaid
flowchart LR
    Client["React workspace"] --> API["FastAPI"]
    API --> Store["PostgreSQL + pgvector"]
    API --> Files["PDF storage"]
    API --> Events["Structured security events"]
    Events --> Replay["Offline replay and detection"]
    Replay --> Triage["Simulated incident triage"]
    Repo["Application source"] --> Gate["Scanner coverage gate"]
    Store --> Recovery["Paired recovery rehearsal"]
    Files --> Recovery
```

## Release status

I verified containment of the legacy deployment path and branch protections. Production rollout remains deferred pending validation of the exact release artifacts, complete scanner coverage, and production recovery checks.
