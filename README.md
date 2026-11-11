# NephroEdge — Master Documentation & Quick Developer Setup Hub

> **Repository:** [`xByteA/Graduation-Project-Documentation`](https://github.com/xByteA/Graduation-Project-Documentation)  
> **Role:** Single Source of Truth for Architecture Diagrams, Mermaid & Draw.io Class Schemas, v1 API Contracts, Clinical UI/UX Safety Standards, Out-of-Scope Backlog, and Quick Developer Onboarding across the 5-repo ecosystem.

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
│   ├── BACKEND_DESIGN_LOG.md                                     # ADRs 001–006 & Sacred Amendments I–XIX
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

## 2. The 5-Repository Ecosystem (`xByteA`)

| # | Repository | Stack & Scope | Quick Link |
| :-: | :--- | :--- | :--- |
| **1** | **Backend** | `.NET 9` 3-Unit Modular Monolith (`Persistence_Unit`, `Middleware_Unit`, `Services_Unit`, `Tests_Unit`), SQLite WAL + LiteDB NoSQL, Medical Plug-In Abstraction Layer & Localhost Troubleshooter | [`xByteA/Graduation-Project-Backend`](https://github.com/xByteA/Graduation-Project-Backend) |
| **2** | **Documentation** | Master Architecture Diagrams, `MASTER_ARCHITECTURE_CLASS_AND_API_SPEC.md` + `.pdf`, `API_CONTRACTS_V1.md`, `OUT_OF_SCOPE_BACKLOG.md`, `BACKEND_DESIGN_LOG.md` | [`xByteA/Graduation-Project-Documentation`](https://github.com/xByteA/Graduation-Project-Documentation) |
| **3** | **Heavy AI Service** | Remote API/RPC Inference Service (MedGemma, AutoML, Mendeley 24-Feature XGBoost IDH Predictor, DDInter 2.0 ADE Graph) | `Graduation-Project-AI` |
| **4** | **Mobile** | Offline-First Nurse & Bedside Tablet App (`15–20 mm` gloved targets, `vw_ActiveShiftSessionBoard` sync, 1-tap vitals, SHA-256 Outbox) | `Graduation-Project-Mobile` |
| **5** | **Desktop** | Clinic Workstation App (Doctor CPOE & Active Shift Console; uses local endpoints during Headstart and moves to direct C# calls post-Headstart) | `Graduation-Project-Desktop` |

---

## 3. Sacred Engineering Amendments (Mandatory Across All Repos)

* **Amendment X (`NEPHRO-NO-FABRICATED-MED-RULES-01`):** Zero AI-invented medical rules; 100% accredited standards (MIT MIMIC-IV, KDIGO 2026, KDOQI, NLM RxNorm/DDInter, LOINC 99737-9, IEC 60601-1-8, IEC 62304 Class C, FDA Jan 2026 CDS Criterion 4).
* **Amendment XI (`NEPHRO-NO-SINGLETON-LUST-01`):** Zero Singletons on domain services, repositories, or scaling/AI modules (`Scoped`/`Transient` only; stateless driver factories only).
* **Amendment XII (`NEPHRO-DORA-GITHUB-SYNC-01`):** DORA small-step workflow synchronized across all 5 repositories.
* **Amendment XIII (`NEPHRO-TEST-EVERY-CLASS-01`):** Zero untested backend classes (`10/10` suites passing against the 12,404-row Mendeley dataset).
* **Sacred Amendment XIV (`NEPHRO-SACRED-ONE-CLASS-ONE-FILE-01`):** Strictly **1 Class / 1 Interface / 1 Record Per `.cs` File** and **Zero God-Object Switchboards**.
* **Amendment XV (`NEPHRO-PURE-CS-TAXONOMY-01`):** Pure Computer Science & Software Engineering taxonomy in all architecture diagrams, plans, and contracts (DAGs, ASTs, FSMs, predicate evaluators).
* **Amendment XIX (`NEPHRO-DATA-SPECIFIC-DTO-01`):** Explicit data-tier DTO naming (`Light`/`Heavy`/`Hybrid`) — no vague `*Context` wrappers; unified `Analytics/` module for Labs + Sessions + History.
