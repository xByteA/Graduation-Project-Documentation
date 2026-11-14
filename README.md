# NephroEdge — Master Documentation & Quick Developer Setup Hub

> **Repository:** [`xByteA/Graduation-Project-Documentation`](https://github.com/xByteA/Graduation-Project-Documentation)  
> **Platform Hub & Landing Portal:** [`AhmedNasser-bug/Grad_project_landing`](https://github.com/AhmedNasser-bug/Grad_project_landing)  
> **Role:** Single Source of Truth for Architecture Diagrams, Mermaid & Draw.io Class Schemas, v1 API Contracts, Clinical UI/UX Safety Standards, Out-of-Scope Backlog, and Quick Developer Onboarding across the entire NephroGuard / NephroEdge multi-repository ecosystem.

---

## 1. Clean Repository Structure

```text
Graduation-Project-Documentation/
├── README.md                                                     # Master Hub & 60-Second Dev Setup
├── CONTRIBUTING.md                                               # DORA Small-Step & 1-File-1-Class Rules
├── architecture/
│   ├── MASTER_ARCHITECTURE_CLASS_AND_API_SPEC.md                 # Combined Markdown: Diagrams + Mermaid Class Schema + v1 API
│   ├── NephroEdge_Master_Architecture_Class_and_API_Spec.pdf     # 5-Page Landscape PDF of Master Architecture, Class & API Spec
│   ├── nephroedge-master-layered-architecture.png                # 6-Layer Enterprise Architecture & Ready-Made Repo Map
│   ├── nephroedge-cdss-data-modules.png                          # Dual-Speed DB, Role Interfaces & 3 Scalable CDSS Modules
│   ├── nephroedge-architecture-layered.drawio                    # Editable Draw.io Layered Architecture
│   ├── backend-schema-class-diagram.drawio                       # Editable Draw.io Backend Schema Class Diagram
│   ├── system-architecture.md                                    # Updated .NET 9 Modular + :5050 Hybrid Architecture Diagram
│   ├── dependency-graph.md                                       # Live Module & Cross-Unit Dependency Graph
│   ├── BACKEND_DESIGN_LOG.md                                     # ADRs 001–008 & Sacred Amendments I–XIX
│   ├── REFERENCE_REPOS_ANALYSIS.md                               # Upstream CQL/FHIR/RxNorm/KDIGO/MIMIC-IV Extraction (M1–M3)
│   └── HACKATHON_PLAN_DIAGRAMS.md                                # Living Mermaid Architecture & Sequence Diagrams
├── api/
│   └── API_CONTRACTS_V1.md                                       # v1 Mobile Sync, Heavy AI & Doctor/Desktop Endpoints
├── database/
│   └── database-design.md                                        # 3NF Relational & LiteDB NoSQL Schema Documentation
├── milestones-and-backlog/
│   ├── HACKATHON_19_DAY_PLAN.md                                  # Headstart Period Execution Roadmap
│   ├── OUT_OF_SCOPE_BACKLOG.md                                   # Deferred Post-Prototype Engineering Checklist
│   └── MVP-Features.md                                           # Baseline MVP Feature Matrix
├── strategy-and-discovery/
│   └── discovery_forms_apps_script.gs                            # Customer & Clinician Validation Google Forms Script
└── data-visualization/
    ├── clinical_summary_statistics.csv                           # Mendeley 12,404-Session Cohort Summary
    └── output_plots/                                             # Hemodynamic, Weight, UF & Machine Pressure Plots
```

---

## 2. The Multi-Repository Ecosystem

| # | Repository | Visibility | Stack & Scope | Quick Link |
| :-: | :--- | :---: | :--- | :--- |
| **1** | **Backend Engine** | Private | `.NET 9` 3-Unit Modular Monolith (`Persistence_Unit`, `Middleware_Unit`, `Services_Unit`, `Tests_Unit`), SQLite WAL + LiteDB NoSQL, Medical Plug-In Abstraction Layer, `:5050` SyncBridge *(PR #1)* & 12,404-session Mendeley test harness | [`xByteA/Graduation-Project-Backend`](https://github.com/xByteA/Graduation-Project-Backend) |
| **2** | **Documentation Hub** | Private | Master Architecture Diagrams, `system-architecture.md`, `MASTER_ARCHITECTURE_CLASS_AND_API_SPEC.md` + `.pdf`, `API_CONTRACTS_V1.md`, `OUT_OF_SCOPE_BACKLOG.md`, `BACKEND_DESIGN_LOG.md` (`ADR-001`–`008`) | [`xByteA/Graduation-Project-Documentation`](https://github.com/xByteA/Graduation-Project-Documentation) |
| **3** | **Clinic Desktop App** | Public | Cross-platform `.NET 9` + Avalonia UI 11 Workstation (Shift Risk Grid, Analytics & `spKt/V`, Safety/ADE/FHIR Rx, Bedside Conflict Monitor, `41` headless UX/safety tests, one-command setup + Docker harness) | [`AhmedNasser-bug/Graduation-Project-Desktop`](https://github.com/AhmedNasser-bug/Graduation-Project-Desktop) |
| **4** | **Bedside Mobile App** | Public | Offline-first Nurse & Bedside Tablet App (`React 18` + `Vite 6` + `sql.js` WebAssembly SQLite + `Capacitor 8` Android, `15–20 mm` gloved targets, vitals/outbox tracking, Docker + native setup) | [`AhmedNasser-bug/Graduation-Project-Mobile`](https://github.com/AhmedNasser-bug/Graduation-Project-Mobile) |
| **5** | **Landing & SaaS Portal** | Public | `Astro 5` SaaS landing website, clinical role workflow overview, contact intake & central cross-repository portal *(auto-deployed on Vercel via repo integration; `nephroguard.vercel.app` is unrelated external ownership)* | [`AhmedNasser-bug/Grad_project_landing`](https://github.com/AhmedNasser-bug/Grad_project_landing) |
| **6** | **Heavy AI Service *(Planned)*** | — | Deferred remote API/RPC inference service (MedGemma, AutoML, Mendeley 24-Feature XGBoost IDH Predictor, DDInter 2.0 ADE Graph) | `xByteA/Graduation-Project-AI` *(Reserved)* |

---

## 3. Repeatable 60-Second Setup Matrix Across All Repositories

> Tip: Clone all active repositories under one common parent folder (e.g. `backend/`, `desktop/`, `mobile/`, `landing/`) so relative `.NET` project references resolve automatically.

### A. Backend Engine (`xByteA/Graduation-Project-Backend`) — `.NET 9 SDK`
```powershell
git clone https://github.com/xByteA/Graduation-Project-Backend.git backend
cd backend
# Optional (needed for Desktop Analytics/SyncBridge contracts until PR #1 merges):
# git checkout feat/analytics-sync-refactor
dotnet build .\NephroEdge.B2B.slnx /p:UseSharedCompilation=false -nodeReuse:false -maxCpuCount:1
dotnet run --project .\Tests_Unit\Tests_Unit.csproj --no-build
```

### B. Clinic Desktop App (`AhmedNasser-bug/Graduation-Project-Desktop`) — `.NET 9 SDK` or `Docker`
*(Automatically clones `../backend` on branch `feat/analytics-sync-refactor` if missing.)*
- **Windows:** `.\setup.ps1` (build + 41 checks + launch UI) · `.\setup.ps1 -VerifyOnly` (CI/headless checks) · `.\setup.ps1 -Docker` (`mcr.microsoft.com/dotnet/sdk:9.0` suite)
- **macOS / Linux:** `chmod +x setup.sh && ./setup.sh` · `./setup.sh --verify-only` · `./setup.sh --docker`

### C. Bedside Mobile App (`AhmedNasser-bug/Graduation-Project-Mobile`) — `Node.js 20+` or `Docker`
- **Windows:** `.\setup.ps1` (production preview on `http://localhost:5173`) · `.\setup.ps1 -Dev` · `.\setup.ps1 -VerifyOnly` · `.\setup.ps1 -Docker`
- **macOS / Linux:** `chmod +x setup.sh && ./setup.sh` · `./setup.sh --dev` · `./setup.sh --verify-only` · `./setup.sh --docker`
- **Docker Compose:** `docker compose up -d --build` (serves `http://localhost:5173` via nginx with `application/wasm` support)

### D. Landing & SaaS Portal (`AhmedNasser-bug/Grad_project_landing`) — `Node.js 20+`
```bash
git clone https://github.com/AhmedNasser-bug/Grad_project_landing.git landing-portal
cd landing-portal
npm install --prefix landing
npm run build --prefix landing   # or: npm run dev --prefix landing
```

---

## 4. Sacred Engineering Amendments (Mandatory Across All Repos)

* **Amendment X (`NEPHRO-NO-FABRICATED-MED-RULES-01`):** Zero AI-invented medical rules; 100% accredited standards (MIT MIMIC-IV, KDIGO 2026, KDOQI, NLM RxNorm/DDInter, LOINC 99737-9, IEC 60601-1-8, IEC 62304 Class C, FDA Jan 2026 CDS Criterion 4).
* **Amendment XI (`NEPHRO-NO-SINGLETON-LUST-01`):** Zero Singletons on domain services, repositories, or scaling/AI modules (`Scoped`/`Transient` only; stateless driver factories only).
* **Amendment XII (`NEPHRO-DORA-GITHUB-SYNC-01`):** DORA small-step workflow synchronized across all 5 repositories.
* **Amendment XIII (`NEPHRO-TEST-EVERY-CLASS-01`):** Zero untested backend classes (`10/10` suites passing against the 12,404-row Mendeley dataset).
* **Sacred Amendment XIV (`NEPHRO-SACRED-ONE-CLASS-ONE-FILE-01`):** Strictly **1 Class / 1 Interface / 1 Record Per `.cs` File** and **Zero God-Object Switchboards**.
* **Amendment XV (`NEPHRO-PURE-CS-TAXONOMY-01`):** Pure Computer Science & Software Engineering taxonomy in all architecture diagrams, plans, and contracts (DAGs, ASTs, FSMs, predicate evaluators).
* **Amendment XIX (`NEPHRO-DATA-SPECIFIC-DTO-01`):** Explicit data-tier DTO naming (`Light`/`Heavy`/`Hybrid`) — no vague `*Context` wrappers; unified `Analytics/` module for Labs + Sessions + History.
