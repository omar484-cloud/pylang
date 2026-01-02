```mermaid
flowchart LR
  %% ===========================
  %% PCI-Aware CI/CD Deployment
  %% ===========================
  %% Shapes: [process], {decision}, (round), ((circle))
  %% Tip: In Confluence, insert a Mermaid block and paste this.

  %% ── Dev ─────────────────────────────────────────────────────────
  subgraph DEV[Developer / Source Control]
    A[Commit & Pull Request] --> B[Peer Review (mandatory)]
  end

  %% ── CI ──────────────────────────────────────────────────────────
  subgraph CI[CI Pipeline (immutable + auditable)]
    B --> C[Build]
    C --> D[Unit & Integration Tests]
    D --> E[SAST (static analysis)]
    E --> F[SCA / Dependency Scan]
    F --> G[Container/Image Build]
    G --> H[Sign Artifact]
    H --> I[Push to Artifact Repository]
  end

  %% ── Security & Secrets ─────────────────────────────────────────
  subgraph SEC[Security & Secrets]
    J[Secrets from Vault (no hardcoded secrets)]
    E -. uses .-> J
    K[Generate SBOM]
    G --> K
  end

  %% ── Change Mgmt (PCI) ──────────────────────────────────────────
  subgraph CHG[Change Management (PCI)]
    M[Jira Change Ticket (required)]
    B --> M
    N{CAB Approval?}
    M --> N
  end

  %% ── CD / Deploy ────────────────────────────────────────────────
  subgraph CD[CD Pipeline (least privilege)]
    I --> O[Deploy to STAGE (Ansible)]
    O --> P[Health/Smoke Checks]
    P --> Q{Stage OK?}
    Q -->|No| R[Rollback Stage]
    Q -->|Yes| S[Gate / Manual Approval (named approver)]
    S --> T[Canary Deploy to PROD]
    T --> U[Prod Health Checks]
    U --> V{Prod OK?}
    V -->|No| W[Rollback PROD]
    V -->|Yes| X[Promote to Full PROD]
  end

  %% ── Observability / Audit ──────────────────────────────────────
  subgraph OBS[Observability & Audit (SIEM)]
    L[Ship CI/CD + App Logs to SIEM (immutable)]
  end
  C --> L
  H --> L
  I --> L
  O --> L
  P --> L
  T --> L
  U --> L
  X --> L
  R --> L
  W --> L

  %% ── IAM / Access Controls ──────────────────────────────────────
  subgraph IAM[IAM / Access Controls]
    Y[RBAC: pipeline/service accounts only]
    Z[Just-in-Time Access (time-boxed)]
  end
  CD -. enforced by .-> Y
  IAM -. for break-glass only .-> Z

  %% ── PCI Control Annotations (styling) ──────────────────────────
  classDef ctrl fill:#FFE8CC,stroke:#B36B00,stroke-width:1px,color:#111;
  classDef sec  fill:#E6F4FF,stroke:#1E6BA1,stroke-width:1px,color:#111;
  classDef obs  fill:#F0F0F0,stroke:#555,stroke-width:1px,color:#111;

  class M,N,H,K,Y,Z,L ctrl;
  class SEC sec;
  class OBS obs;

  %% ── Gates / Dependencies ───────────────────────────────────────
  N -->|Yes| I
  N -->|No| A
```
