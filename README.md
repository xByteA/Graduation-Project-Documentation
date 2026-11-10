# NephroEdge — Master Documentation & Quick Developer Setup Hub

> **Repository:** [`xByteA/Graduation-Project-Documentation`](https://github.com/xByteA/Graduation-Project-Documentation)  
> **Role:** Single Source of Truth for Architecture Diagrams, 3NF Database Schema, v1 API Contracts, Out-of-Scope Engineering Backlog, and Quick Developer Onboarding across the 5-repo ecosystem.

---

## 1. The 5-Repository Ecosystem (`xByteA`)

| # | Repository | Stack & Scope | Quick Link |
| :-: | :--- | :--- | :--- |
| **1** | **Backend** | `.NET 9` 3-Unit Modular Monolith (`Persistence_Unit`, `Middleware_Unit`, `Services_Unit`, `Tests_Unit`), SQLite WAL + LiteDB NoSQL, Local Device Controller checks & Localhost Troubleshooter | [`xByteA/Graduation-Project-Backend`](https://github.com/xByteA/Graduation-Project-Backend) |
| **2** | **Documentation** | Master Architecture Diagrams (`.drawio`, `.excalidraw`, `.html`), `API_CONTRACTS_V1.md`, `OUT_OF_SCOPE_BACKLOG.md`, `BACKEND_DESIGN_LOG.md` (ADRs + Amendments I–XIII) | [`xByteA/Graduation-Project-Documentation`](https://github.com/xByteA/Graduation-Project-Documentation) |
| **3** | **Heavy AI Service** | Remote API/RPC Inference Service (MedGemma, AutoML, Mendeley 24-Feature XGBoost IDH Predictor, DDInter 2.0 ADE Graph) — *Local fast checks stay in the Backend Controller Split* | `Graduation-Project-AI` |
| **4** | **Mobile** | Offline-First Nurse & Bedside Tablet App (`vw_ActiveShiftSessionBoard` sync, 1-tap vitals, SHA-256 Outbox) | `Graduation-Project-Mobile` |
| **5** | **Desktop** | Clinic Workstation Base App (Active Shift Board, Doctor Orders & Local Troubleshooter; uses essential endpoints during Headstart and moves to direct C# calls post-Headstart) | `Graduation-Project-Desktop` |

---

## 2. Core Engineering Documents (Start Here)

* **v1 API Contracts (Mobile Sync, Heavy AI & Desktop Base):** [`docs/architecture/API_CONTRACTS_V1.md`](docs/architecture/API_CONTRACTS_V1.md)
* **Backend 3NF Schema & Class Diagram (`.drawio`):** [`docs/architecture/backend-schema-class-diagram.drawio`](docs/architecture/backend-schema-class-diagram.drawio)
* **Master Layered Architecture & Headstart Milestones:**
  * Interactive HTML Visualizer: [`docs/architecture/nephroedge_enterprise_layered_architecture.html`](docs/architecture/nephroedge_enterprise_layered_architecture.html)
  * Living Mermaid Diagrams: [`docs/architecture/HACKATHON_PLAN_DIAGRAMS.md`](docs/architecture/HACKATHON_PLAN_DIAGRAMS.md)
* **Architecture Decision Records & Amendments (I–XIII):** [`docs/architecture/BACKEND_DESIGN_LOG.md`](docs/architecture/BACKEND_DESIGN_LOG.md)
* **Out-of-Scope Engineering Backlog (Deferred Post-Prototype Tasks):** [`docs/project_management/OUT_OF_SCOPE_BACKLOG.md`](docs/project_management/OUT_OF_SCOPE_BACKLOG.md)
* **Headstart 19-Day Execution Plan:** [`docs/project_management/HACKATHON_19_DAY_PLAN.md`](docs/project_management/HACKATHON_19_DAY_PLAN.md)
* **Customer & End-User Discovery Forms (Google Apps Script):** [`docs/strategy/discovery_forms_apps_script.gs`](docs/strategy/discovery_forms_apps_script.gs)

---

## 3. 60-Second Developer Setup (Backend + Mendeley Battle-Tester)

1. **Clone Backend & Documentation:**
   ```powershell
   git clone https://github.com/xByteA/Graduation-Project-Backend.git
   git clone https://github.com/xByteA/Graduation-Project-Documentation.git
   ```
2. **Build & Run All 7 Deterministic Backend & Mendeley Real-Data Suites:**
   ```powershell
   cd Graduation-Project-Backend
   dotnet build .\Tests_Unit\Tests_Unit.csproj /p:UseSharedCompilation=false -nodeReuse:false -maxCpuCount:1
   dotnet run --project .\Tests_Unit\Tests_Unit.csproj --no-build
   ```
3. **Start the Localhost System Troubleshooter & Active Shift Dashboard (`http://127.0.0.1:5050/`):**
   ```powershell
   dotnet run --project .\Tests_Unit\Tests_Unit.csproj --no-build -- --serve
   ```
