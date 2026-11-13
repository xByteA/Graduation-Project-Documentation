# NephroEdge Backend Architecture & Decision Log (Incremental Design Doc)

> **Living Engineering Document** — Updated incrementally at each architectural decision gate.  
> **Reference Architecture:** Team Modular Monolith Diagram (`LocalDB` [SQLite] $\leftrightarrow$ `Two-Way Sync Queue` $\leftrightarrow$ `Modular Monolith` [PostgreSQL / SQL Server] $\leftrightarrow$ `gRPC AI Service` [NoSQL Store]).

---

## 1. Question & Topic Triage (Scope Discipline)

To prevent abstraction-layer drift, engineering questions are strictly gated by milestone:

| Question / Topic | Assigned Milestone | Status |
| :--- | :--- | :--- |
| **Q1. Relational Normalization (1NF / 2NF / 3NF / BCNF)** | **M1 & M2 (Active Now)** | In Review / Refactoring |
| **Q2. T-SQL Stored Procedures & Functions vs. Views / Triggers / Parameterized SQL** | **M1 & M2 (Active Now)** | In Review |
| **Q5. Removing Fake Seed Simulations & Structuring Visual Studio `*_Unit` Projects** | **M1 & M2 (Active Now)** | In Review |
| **Q7. How & Where SQLite (`LocalDB`) Fits vs. Central Server RDBMS** | **M1 & M2 (Active Now)** | In Review |
| **Q3. Unified Business Layer vs. Vertical Domain Units** | **M3 (Next — Domain Modules)** | Parked for M3 (Preliminary Deployment Map Added Below) |
| **Q4. Modular Monolith ("Monolithic Microservices") & gRPC Boundary** | **M3 (Next — Domain Modules)** | Parked for M3 (Preliminary Deployment Map Added Below) |
| **Q6. Where NoSQL Fits (Isolated behind AI Service / CDSS Persistence)** | **M3 / M4 (AI & Controller Boundary)** | Parked for M3/M4 |
| **Q8. Auto-Running Session Management Sync from Admin Portal (`media_1793702590713_6b877969.png`)** | **M2 Sync & M5 Admin Portal** | Active in M2 Sync Design / Full Admin UI in M5 |
| **Q9. Exact Controller-to-Unit Interaction Chain (`MobileController`, `DoctorController`, `AdminController`)** | **M2 Boundary & M3/M4** | Documented in Section 5 Below |

---

## 2. ADR-001: Enforcing Strict 3NF/BCNF in Base Tables + SQL `VIEW` Projections

### Context & Problem Found in Initial M1 Prototype
The initial M1 draft mixed **read-model denormalization** directly into the base relational tables:
1. **1NF Violation (Non-Atomic Columns):**
   - `Patients.FullName` stored a single concatenated string instead of `FirstName`, `MiddleName`, `LastName`.
   - `ActiveShiftSessions` stored `PreSessionSymptomsCsv`, `IntraSessionMedicationsCsv`, and `SessionComplicationsCsv` as comma-delimited strings.
2. **2NF / 3NF Violation (Transitive & Partial Dependencies):**
   - `Patients.Age` was stored alongside `DateOfBirth` ($PatientId \rightarrow DateOfBirth \rightarrow Age$), guaranteeing stale data over time.
   - `Patients.PrimaryRenalEtiologyName` was stored alongside `PrimaryRenalEtiologyCode` instead of referencing a normalized `RenalEtiologies` lookup catalog.
   - `Patients.CurrentDryWeightKg`, `CurrentVascularAccessType`, and `ViralStatusSummary` duplicated state already tracked in temporal history tables (`PatientDryWeightHistory`, `PatientVascularAccessHistory`, `PatientViralSerology`).
   - `DialysisSessions.PatientName` and `DryWeightKg` duplicated attributes from `Patients` and `PatientDryWeightHistory`.

### Decision (Optimal Practice)
1. **Normalize all base tables to strict 3NF/BCNF:**
   - Split names into `FirstName`, `MiddleName`, `LastName`.
   - Drop `Age` column; compute dynamically from `DateOfBirth`.
   - Extract lookup catalogs: `RenalEtiologyCatalog`, `ClinicalSymptomCatalog`, `ComplicationCatalog`, `LoincLabCatalog`, `MedicationCatalog`.
   - Replace all `Csv` columns with normalized 1-to-Many junction tables (`SessionPreSymptoms`, `SessionMedicationAdministrations`).
   - Enforce `FOREIGN KEY` and `CHECK` constraints inside the database engine.
2. **Use SQL `VIEW`s (`vw_PatientClinicalSummary`, `vw_ActiveShiftSessionBoard`) for Fast Single-Query Reads:**
   - Instead of denormalizing tables (which causes update anomalies), define pre-joined SQL `VIEW`s in the schema. ADO.NET `DbDataReader` reads from the `VIEW` in a single round-trip while the underlying storage stays 100% normalized.

---

## 3. ADR-002: SQLite (`LocalDB`) Placement & Why We Push Back on T-SQL Stored Procedures for Business Logic

### How SQLite Fits in the Team Architecture
- **Client Edge (`LocalDB` on Mobile & Desktop):** SQLite is an **in-process C library** (no background server daemon, no TCP socket). It stores the local edge replica on the Nurse's tablet and the Doctor's offline-capable desktop so bedside operations have $0\text{ ms}$ network latency and survive hospital Wi-Fi drops.
- **Central Backend (`MODULAR MONOLITH` Persistence Layer):** Connects to a client-server RDBMS (**PostgreSQL** as drawn in the team diagram, or **Microsoft SQL Server**).

### Why Push Back on T-SQL Stored Procedures for Core Business Logic?
1. **Dialect & Offline Asymmetry:** T-SQL Stored Procedures (`CREATE PROCEDURE ... AS BEGIN ... END`) only exist in Microsoft SQL Server—they **do not exist in SQLite** (`LocalDB`) and use a different language (`PL/pgSQL`) in PostgreSQL. If business rules (e.g., UF rate safety caps, IDWG% warnings, RBAC checks) live inside T-SQL Stored Procedures, **offline clients (`LocalDB`) cannot execute business logic**, or you are forced to write and maintain the exact same logic twice (once in T-SQL, once in C#).
2. **Tight Coupling & Version-Control Split:** Putting domain workflow inside stored procedures splits business rules between C# code and database state, making automated unit testing and modular monolith isolation much harder.
3. **Where Database-Level Code *Should* Be Used:**
   - **Database `CHECK` Constraints & `FOREIGN KEY`s:** Enforce physiological and relational invariants at the storage engine level.
   - **SQL `VIEW`s & Window Functions (`LAG`, `AVG OVER`):** Offload set-based joins and longitudinal lab delta math to the SQL query planner.
   - **Database `TRIGGER`s:** Automatically close previous `EffectiveToDate` rows when a new `DryWeight` or `VascularAccess` record is inserted (Slowly Changing Dimension Type 2 automation).

---

## 4. Time-Constrained Trade-Offs, Pain Points & Future Steps Ledger

| Area | Current Hackathon / M1-M2 State | Pain Point / Risk Created | Future Production / Incubator Step |
| :--- | :--- | :--- | :--- |
| **Central RDBMS vs. Local File Engine** | Both `LocalDB` and Central Server DB currently run on local SQLite files (`Microsoft.Data.Sqlite`) so the project runs out-of-the-box in Visual Studio without requiring a Docker/Postgres server setup on every teammate's laptop. | SQLite uses file-level writer locks (even in `WAL` mode, only 1 concurrent writer at a time), which will bottleneck if 50+ nurses write simultaneously over the network to a central server. | Swap the Modular Monolith's `IDbConnectionFactory` from `SqliteConnection` to `NpgsqlConnection` (**PostgreSQL 16**) or `SqlConnection` (**SQL Server**), while keeping **SQLite** strictly as the `LocalDB` on Mobile & Desktop clients. |
| **Two-Way Sync Transport** | Currently implemented as an in-process transactional outbox table (`SyncOutboxQueue`) flushed by `SessionSyncCoordinator`. | Lacks a real message broker (RabbitMQ / Azure Service Bus / Kafka) for multi-node retry, dead-letter queueing (`REL-05`), and push fan-out. | Introduce an asynchronous **Message Queue** (RabbitMQ / Redis Streams / gRPC streaming) between Client `LocalDB` outboxes and the Modular Monolith's Sync Module. |
| **AI Service Boundary** | Currently referenced in-process via C# class library calls and local `LiteDB` documents. | Python ML ecosystems (`PyTorch`, `MedGemma`, `scikit-learn`, `TreeSHAP`) cannot run natively inside pure C# without ONNX export or an RPC bridge. | Isolate `AiCdssService_Unit` behind a **gRPC contract (`cdss.proto`)** backed by its own dedicated NoSQL store (`MongoDB` / `Firestore` / `LiteDB`), matching the exact bottom block of the team's Architecture Diagram. |

---

## 5. ADR-003: Three-Pillar Visual Studio Bundling (`Persistence_Unit`, `Middleware_Unit`, `Services_Unit`)

### Why We Replaced Mixed Vertical/Horizontal Units with 3 Orthogonal Units
Mixing horizontal technical units (`Persistence_Unit`, `Security_Unit`, `Sync_Unit`) with 6 separate vertical domain projects created cross-cutting dependency clutter. Instead, bundling into **3 strict architectural units** matches the exact 3 macro-blocks inside the team's Architecture Diagram (`SECURITY (Middlewares)` $\rightarrow$ `MODULAR MONOLITH SERVICES` $\rightarrow$ `PERSISTENCE LAYER`) while keeping every class inside each unit 100% atomic:

1. **`Middleware_Unit` (Request Interception, Security & Audit Pipeline):**
   - `AuthenticationMiddleware` (OAuth2 / JWT verification)
   - `RbacAuthorizationMiddleware` (`Doctor`, `Nurse`, `Admin` permission gate)
   - `PhysiologicalValidationMiddleware` (Pre-persistence bounds check & SHA-256 stamping)
   - `TelemetryAndIntegrityMiddleware` (Stopwatch $\mu\text{s}$ timer & `Validator_*` proof logger)
2. **`Services_Unit` (Atomic Domain & Sync Business Services):**
   - `PatientService` (`3.1`), `SessionService` (`3.2` + Auto-Shift Pre-Stager), `IncidentService`, `LabService` (`3.3`), `MedicationService` (`3.4`), `SyncOrchestrationService` (Two-Way Message Queue), `ValidatorAdminService` (QAPI & Proof Analytics), `AiCdssService` (gRPC / ML Inference & Predictors).
3. **`Persistence_Unit` (Pure Storage Drivers, 3NF SQL Scripts & Atomic Repositories):**
   - `Drivers/`: `IDbConnectionFactory` (`PostgresServerDriver`, `SqliteLocalDbDriver`, `LiteDbNoSqlDriver`).
   - `SqlScripts/`: `01_Catalogs_3NF.sql`, `02_Tables_3NF.sql`, `03_Triggers_SCD.sql`, `04_Views_Projections.sql`.
   - `Repositories/`: 1 atomic Dapper repository per aggregate (`PatientRepository`, `SessionRepository`, `IncidentRepository`, `LabRepository`, `MedicationRepository`, `SyncQueueRepository`, `ValidatorAuditRepository`, `AiNoSqlRepository`).


---

## 6. ADR-004 (The Tenth Amendment): Absolute Clinical Non-Invention & Verification Mandate (NEPHRO-NO-FABRICATED-MED-RULES-01)

### Context & Problem
In clinical healthcare systems (specifically hemodialysis), an unverified or AI-invented medical rule (such as an incorrect ultrafiltration rate limit, improper blood pressure crash threshold, or unaccredited drug conflict) introduces immediate patient safety risk and destroys medical trust with clinicians.

### Decision & Mandatory Directive
The AI assistant and developers are **strictly prohibited from inventing, synthesizing, estimating, or improvising any medical rule, clinical threshold, drug dosing formula, or diagnostic decision tree**.

Every single medical calculation, physiological threshold, drug-drug or drug-dialysate interaction rule, and clinical safety limit in NephroEdge MUST:
1. Be derived directly and verbatim from established, accredited, peer-reviewed medical consensus guidelines (e.g., KDIGO, KDOQI, CDC MMWR, MIT MIMIC-IV, NLM RxNav / DDInter) with explicit, verifiable citation.
2. OR be explicitly provided, dictated, or approved by the user / Nephrology Advisory Board.

If any clinical calculation or guideline threshold is needed and is not covered by an accredited source or user instruction, the system/agent MUST **HALT IMMEDIATELY** and request the verified clinical rule or authoritative guideline citation from the user. Never guess or approximate medical logic.

---

## 7. ADR-005: Headstart Period Milestone System & Ready-Made Repository Inventory

### Context & Problem
To ensure rapid execution during the 19-day sprint without compromising architectural discipline or accumulating technical debt, the project requires an authoritative milestone tracking system. The team explicitly designated this sprint as the **"Headstart Period"**, establishing that all code written during this phase is permanent, adhering strictly to clean architecture principles to serve as the bedrock for the Graduation Project.

Furthermore, medical trust cannot be built on proprietary, unverified code alone. The architecture must integrate research-proven open-source repositories (MIMIC-IV, Synthea, Firely SDK, Medplum, HL7 CQL) and battle-tested open-source ERP platforms (ERPNext Healthcare, Odoo Community Edition) rather than writing custom workarounds.

### Architectural Decision & Milestone Map
1. **Permanent Code Invariant:** Every controller, service, repository, and UI component developed during the Headstart Period remains in the graduation project. Zero throwaway code.
2. **Master Milestone System:**
   - **`[M1 DONE]` (Days 1–2): Core Persistence, 3NF Schema & Real Mendeley Data Battle-Test**
     - SQLite LocalDB WAL mode, 14 relational 3NF tables, SCD Type-2 triggers, LiteDB document store, 4 medical catalogs (ICD-10, LOINC, RxNorm, SNOMED), and real clinical hemodialysis cohort ingestion (`Mendeley Dataset 11` — 12,469 validated sessions) with localhost System Troubleshooter UI.
   - **`[M2 PROTOTYPE FOCUS]` (Days 3–7): Active Shift Desktop App + Bedside Mobile Sync + Open-Source Repo Integration**
     - Running Desktop base app (`Graduation-Project-Desktop`) displaying the live Active Shift (`vw_ActiveShiftSessionBoard`) seeded from Mendeley real data, synchronized with the Mobile Bedside app (`Graduation-Project-Mobile`), local device controller checks, and Heavy AI API contracts (`Graduation-Project-AI`).
     - *Note: Patient Registration UI, Staff Authentication (`IdentityService`), and RBAC Verification are explicitly deferred to Post-Prototype (`OUT_OF_SCOPE_BACKLOG.md`) so the team sprints straight to the active shift prototype.*
   - **`[M3 TARGET]` (Days 8–11): Doctor Orders, Prescriptions & Nurse Telemetry**
     - Dialysis Prescriptions (Qb, Qd, dialysate bath, anticoagulant), `PatientDryWeightHistory` SCD-2 automatic closure, vascular access tracking, LOINC lab trends, MIT MIMIC-IV IDH criteria ($\Delta\text{SBP} \ge 20\text{ mmHg}$), and Daugirdas 2nd-gen spKt/V adequacy.
   - **`[M4 TARGET]` (Days 12–14): Real-Time Care Link & ShiftHub**
     - SignalR `ShiftHub` LAN WebSocket link, real-time directive dispatch (Doctor $\rightarrow$ Nurse $<1$s banner), nurse bedside acknowledgement, and immutable physician sign-off liability shield.
   - **`[M5 TARGET]` (Days 15–16): Open-Source ERP & Medical Trust Bridges**
     - Transactional Outbox webhooks to `ERPNext Healthcare` (consumables deduction: dialyzers, bloodlines, bicarb, EPO) and `Odoo Community Edition` (hospital billing, Egyptian ETA E-Invoicing, Saudi ZATCA Phase 2 E-Invoicing), and `Firely FHIR R4` / `Medplum` export.
   - **`[M6 TARGET]` (Day 17): Packaging, Direct C# In-Process Desktop Binding & Post-Prototype Auth**
     - Transition Desktop from HTTP endpoints to direct in-process C# service invocation (`Services_Unit`), `Photino.NET` native wrapper, `Velopack` delta updater, and Post-Prototype Registration/Authentication activation.
   - **`[POST-HEADSTART EXPANSION]` (Months 2–9): Enterprise AI CDSS & Cloud Sync**
     - The 3 Scalable CDSS Modules in `Graduation-Project-AI` (Module 1: Crash/IDH Predictor via MedGemma, Module 2: ADE Decision Trees via DDInter, Module 3: Session Config Optimizer), `Dotmim.Sync` multi-branch delta sync to Central PostgreSQL, and Fresenius/B. Braun hardware RS-232 telemetry relay.
3. **Amendment X Compliance:** All medical rules, physiological boundaries, and formulas are linked directly to KDIGO, KDOQI, CDC MMWR, MIT MIMIC-IV, and NLM RxNorm standards. Zero AI-fabricated rules are permitted in the codebase.

---

## 8. ADR-006 (Amendments XI, XII & XIII): Anti-Singleton Lifetimes, DORA 5-Repo Split & Zero Untested Classes

### Context & Problem
As the team transitions from persistence foundations to the Active Shift Prototype across Desktop, Mobile, and Heavy AI modules, three operational risks must be eliminated:
1. **Singleton Abuse:** Overusing the Singleton pattern for domain services and AI scaling modules introduces shared mutable state concurrency bugs and prevents clean scoped/transient dependency injection.
2. **Monolithic Repo Drift:** Housing backend, docs, heavy remote AI, mobile, and desktop in uncoordinated local folders without DORA small-batch GitHub synchronization creates integration bottlenecks.
3. **Untested Code Regression:** Shipping backend classes without deterministic unit/integration tests against real clinical data leads to silent schema and runtime failures.

### Decisions
1. **Amendment XI (`NEPHRO-NO-SINGLETON-LUST-01`):** Singletons are strictly restricted to built-in stateless driver factories (`SqliteLocalDbDriver`, `PostgresServerDriver`, `LiteDbNoSqlDriver`). All repositories, domain services, and scaling/CDSS modules (Risk Prediction, ADE Decision Support, Session Config Optimization, Prescriptions) MUST be instantiated as `Scoped` or `Transient` via constructor dependency injection.
2. **Amendment XII (`NEPHRO-DORA-GITHUB-SYNC-01`):** Development follows DORA small-step delivery across 5 synchronized GitHub repositories under `xByteA`:
   - `xByteA/Graduation-Project-Backend`
   - `xByteA/Graduation-Project-Documentation` (referenced in all repos for quick dev setup)
   - `xByteA/Graduation-Project-AI` (heavy remote AI requiring API connection; lightweight local execution stays in the device controller split)
   - `xByteA/Graduation-Project-Mobile`
   - `xByteA/Graduation-Project-Desktop` (uses essential local endpoints during Headstart, transitioning to direct C# programmatic calls post-Headstart)
3. **Amendment XIII (`NEPHRO-TEST-EVERY-CLASS-01`):** Tasks must be small and atomic, and **zero untested backend classes** may ever be shipped. Every backend class is battle-tested in `Tests_Unit` against both synthetic edge fixtures and the 12,404-session Mendeley clinical hemodialysis dataset (`7kmtsmsgfw-1/dataset_11.csv.zip`).
4. **Sacred Amendment XIV (`NEPHRO-SACRED-ONE-CLASS-ONE-FILE-01`):**
   - **Strict 1-File-1-Class Rule:** Every C# `class`, `interface`, `record`, and `enum` MUST reside in its own dedicated `.cs` file. Multi-class dump files (`RelationalEntities.cs`, `IServiceContracts.cs`, `ServiceSkeletons.cs`, `MiddlewareSkeletons.cs`) are strictly prohibited.
   - **Zero God-Switchboards & Zero Singletons:** Eliminate monolithic switchboard facades (`PersistenceFacade`) in favor of granular, constructor-injected repository and medical plug-in interfaces (`Scoped`/`Transient` lifetimes only).
5. **Amendment XV (`NEPHRO-PURE-CS-TAXONOMY-01`):**
   - **Zero Clinical Fluff in Technical Artifacts:** Architectural diagrams, implementation plans, specifications, class models, and ADRs MUST be expressed strictly in Computer Science & Software Engineering taxonomy (Entities, schemas, state machines, DAGs, algorithmic decision trees, input/output predicates, lookup tables, AST evaluators, REST/gRPC contracts, Scoped/Transient DI, and unit assertions).
   - **Domain Rules as Data & Predicates:** Clinical protocols and guidelines are modeled strictly as formal engineering artifacts: deterministic decision trees ($f(\text{input DTO}) \to \text{evaluation result}$), conflict tables/graphs, parameter validation guardrails, or external service adapters. No narrative medical essays or clinical jargon in engineering plans.
6. **Amendment XIX (`NEPHRO-DATA-SPECIFIC-DTO-01`):**
   - **Prohibit Vague `*Context` DTO Names:** Standard clinical/CS abbreviations (`Hb`, `Cr`, `CrCl`, `SBP`, `UFR`, `spKtV`, `IDH`) are permitted, while vague generic containers (`PatientContext`, `EvaluationContext`) are prohibited for new modules. DTO type names MUST express the exact subset of transferred data and data tier (`Light` / `Heavy` / `Hybrid`).
   - **Unified `Analytics/` Module:** Consolidate longitudinal **Lab Analytics**, **Active Session Analytics**, and **Session History Analytics** into `Services_Unit/Analytics/` inside `Services_Unit.csproj` (avoiding premature multi-`.csproj` or multi-repo fragmentation during Headstart).

---

## 9. ADR-007: Prototype Desktop Stack (Avalonia UI), Embedded `:5050` Hybrid Topology, & Service Audit (2026-11-12)

### Context & Problem
Ahead of the Prototype 1 delivery target (2026-11-13 16:00) and team/dean architecture review, three coupled decisions and two technical-debt findings were identified:
1. **Desktop UI Stack Choice:** Choosing between `Photino.NET` + React 18 (requiring Edge WebView2 on Windows 10/11) and `Avalonia UI` (Skia-rendered pure `.NET 9`).
2. **API Controller Layer Necessity:** Determining whether a standalone ASP.NET Core MVC `Api_Host` (9 controllers + RBAC middleware) is required for Prototype 1 given that [`NephroEdge.B2B.slnx`](../../backend/NephroEdge.B2B.slnx) has zero controllers today and [`Nurse interface/mobile-prototype`](../../Nurse%20interface/mobile-prototype) runs in isolation over `sql.js` + `BroadcastChannel`/`:5175` instead of `.NET 9` `Persistence_Unit`.
3. **Medical Logic & Service Boundary Audit:** Reconciling planned modules (`Analytics/`), mathematical completeness, and naming/interface consistency inside `Services_Unit`.

### Architectural Decisions
1. **Desktop Stack Locked — `Avalonia UI` (`net9.0`) over `Photino.NET` + React for Headstart Prototype:**
   - **Drivers:** Runs natively on legacy Windows 7/8/10/11 clinic PCs and Linux terminals via Skia without requiring Microsoft Edge WebView2; executes directly inside the `.NET 9` CLR alongside `Persistence_Unit`, `Services_Unit`, and `Hl7.Fhir.R4` (`6.8.0`), eliminating JSON/IPC overhead, JS bridges, and multi-language debugging.
   - **Accepted Trade-Offs:** Zero UI component sharing with existing React 18 + Tailwind CSS assets (`Nurse interface/`); LAN browser Admin Portal (`:5000`) becomes a separate web surface later; self-contained builds must keep `PublishTrimmed=false` due to runtime reflection in `Dapper` (`2.1.66`), `LiteDB` (`5.0.21`), and `Hl7.Fhir.R4` (`6.8.0`).
2. **Skip Standalone `Api_Host` Controller Module — Single-Process DI + Embedded `:5050` Sync Bridge:**
   - **Desktop $\leftrightarrow$ Services:** Avalonia ViewModels invoke `Services_Unit` directly via Scoped constructor DI (**zero HTTP hop** for Desktop).
   - **Mobile $\leftrightarrow$ Backend/Persistence:** Because an Android Capacitor tablet (`sql.js` outbox) cannot read a remote Windows SQLite file directly or call Desktop DI in-process, the Desktop `.NET 9` host (or companion host process) runs an embedded localhost/LAN HTTP listener (`:5050`, extending [`TroubleshooterServer.cs`](../../backend/Tests_Unit/TroubleshooterServer.cs)) exposing `GET /api/v1/shift/active`, `POST /api/v1/sessions/{sessionId}/telemetry`, `POST /api/v1/sessions/{sessionId}/incidents`, and `POST /api/v1/sync/outbox-batch` (via `adb reverse tcp:5050 tcp:5050` or clinic Wi-Fi), preserving **single-process write ownership** over SQLite WAL and LiteDB.
   - **Auth/ERP Gate:** Full `IdentityService` JWT/PIN middleware (`MiddlewareSkeletons.cs`), 4-step NID registration UI, ERPNext/Odoo webhooks, and SignalR `ShiftHub` stay deferred (`OUT_OF_SCOPE_BACKLOG.md`) in favor of `3s` shift polling during Prototype 1.

### Transparent Codebase Gap & Technical-Debt Ledger (For Presentation Honesty)
| Area | Current Verified Code State | Gap / Technical Debt Identified | Planned Resolution |
| :--- | :--- | :--- | :--- |
| **`Services_Unit/Analytics/`** | Planned in Amendment XIX (`ADR-006`); supporting SQL queries (`GetTelemetryBySession`, `GetRecentPatientSessionNadirSbp`) and view `vw_LabCrossPeriodComparison` exist. | Dedicated `Services_Unit/Analytics/` module was interrupted before implementation; full logarithmic **Daugirdas II post-BUN `spKt/V`** (`SessionConfigCalculator.CalculateSinglePoolKtV` currently only divides `Kt / TBW`) and cross-period lab trend evaluation (`LabService`) are unwired. | Either add lean `AnalyticsService` / Daugirdas II formula now or explicitly scope as next sprint item post-demo. |
| **HL7 CQL vs. Native AST** | `Hl7.Fhir.R4` (`6.8.0`) JSON bundle export is live (`FhirR4SessionBundleExporter`). | `FirelyTeam/firely-cql-sdk` NuGet is not referenced in `Services_Unit.csproj`; decision predicates execute via custom C# AST trees (`AndPredicate`, `OrPredicate`, `CoolDialysatePredicate`). | Present accurately as CQL/ELM-modeled C# AST predicates today, reserving runtime `.cql` script loading for `firely-cql-sdk`. |
| **`Services_Unit` Naming & Interface Splits** | Module 1–2 (`SessionPatientContext`, `PrescriptionEvaluationContext`) use `*Context`; Module 3 (`RiskPrediction/`) follows Amendment XIX (`IntradialyticRiskScoringHybridInput`). | Legacy `IServiceContracts.cs` + `ServiceSkeletons.cs` still use `PersistenceFacade` + throw `NotImplementedException` (plus duplicate `IAiCdssService` vs `IRiskPredictionModule`), while single-implementation pure helpers have 1-to-1 interfaces (`ITimeSeriesFeatureExtractor`). | Un-scaffold only needed runtime services (`SessionService`, `PatientService`) with atomic repository interfaces; defer cosmetic Module 1–2 DTO renaming until post-demo cleanup. |
| **Mobile Prototype Sync** | [`mobile-prototype`](../../Nurse%20interface/mobile-prototype) uses local `sql.js` + `BroadcastChannel`/`:5175` + demo Firebase keys. | Currently disconnected from `.NET 9` `Persistence_Unit` (`:5050`). | Rewire `outboxSyncService.ts` + shift fetch to `:5050` over `adb reverse` / LAN. |

---

## 10. ADR-008: Analytics Engine, `:5050` SyncBridge & Headstart Desktop Beautification (2026-11-12/13)

### Context & Problem
Following `ADR-007`, two parallel engineering waves closed the core backend technical debt and brought the Avalonia desktop workstation (`desktop/NephroEdge.Desktop`) to clinician-ready ergonomics for Prototype 1:
1. **Part 1 (Backend Debt Closure):** `Services_Unit/Analytics/` and closed-loop order handshake persistence (`OrderHandshakes`) were unimplemented, legacy scaffold monoliths (`IServiceContracts.cs`, `ServiceSkeletons.cs`, `*Context` DTOs, and un-split repository contracts) violated Amendment XIV (`1-File-1-Class`) and Amendment XIX, and the `:5050` mobile bridge existed only as a test harness (`TroubleshooterServer.cs`).
2. **Part 2 (Desktop Progressive Disclosure & Cache Hygiene):** Early prototype screens stacked clinical forms, regulatory disclosures, and `:5050` socket diagnostics onto primary surfaces, pushed primary prescription signing below the `1366x768`/`1366x820` fold, and could retain stale `#1/#2` duplicate-patient caches in `%LOCALAPPDATA%\NephroEdge\clinic_edge.sqlite`.

### Part 1 — Resolved Technical Debt (ADR-007 Ledger Reconciliation)
| Area | Prior Debt (`ADR-007`) | Resolved State (Directly Verified) |
| :--- | :--- | :--- |
| **`Services_Unit/Analytics/` & Daugirdas II `spKt/V`** | `Services_Unit/Analytics/` unimplemented; only `SessionConfigCalculator.CalculateSinglePoolKtV` (`Kt / TBW` planning ratio) existed. | Implemented `Services_Unit/Analytics/` (`DaugirdasKtVCalculator`, `LabTimeSeriesAnalyzer` / `ILabTimeSeriesAnalyzer`, `SessionHistoryAnalyzer` / `ISessionHistoryAnalyzer`, and 6 immutable contract records). `DaugirdasKtVCalculator.Calculate` executes the accredited logarithmic Daugirdas II equation $\text{spKt/V} = -\ln(R - 0.008 t) + (4.0 - 3.5 R)(\text{UF}/W)$ (LOINC `70965-9`, KDIGO/KDOQI $\ge 1.2$ adequacy check, plus URR), wired into `SessionService.CompleteSessionWithAutoKtV` and `AnalyticsViewModel`. (`SessionConfigCalculator.CalculateSinglePoolKtV` remains strictly for pre-session planning.) |
| **`Services_Unit/SyncBridge/` (`:5050` Bridge)** | Embedded `:5050` sync bridge existed only in concept / `TroubleshooterServer.cs`. | Implemented `LocalSyncHttpHost` (`LocalSyncHostOptions`, `LocalSyncBindMode.LocalhostAdbOnly` `127.0.0.1` vs `ClinicLanBroadcast` `0.0.0.0`, `SyncHostDiagnosticsSnapshot`) resolving strictly `Scoped` services via `IServiceScopeFactory` per HTTP request across 6 endpoints: `GET /api/v1/health`, `GET /api/v1/shift/active`, `POST /api/v1/sessions/{sessionId}/telemetry`, `POST /api/v1/sessions/{sessionId}/incidents`, `POST /api/v1/handshakes/{handshakeId}/ack`, and `POST /api/v1/sync/outbox-batch`. |
| **Closed-Loop Order Handshakes (`OrderHandshakeRepository`)** | No SQLite persistence or conflict state machine for doctor-to-nurse directives. | Added `OrderHandshakes` table + `IX_OrderHandshakes_Status` index in `02_Tables_3NF.sql`, atomic `OrderHandshakeRepository` (`IOrderHandshakeRepository`) + `OrderHandshakeRecord` / `OrderHandshakeAckOutcome`, and `OrderHandshakeService` (`IOrderHandshakeService`) enforcing `PENDING_ACK` $\rightarrow$ `ACKNOWLEDGED` or optimistic `SyncVersion` `CONFLICT_REQUIRES_CLINICIAN_ACK` + `ValidatorAuditLogs` & `SyncOutboxQueue` writes. |
| **1-File-1-Class & Amendment XI/XIX Refactor** | `IServiceContracts.cs` + `ServiceSkeletons.cs` monoliths, `*Context` DTOs in Modules 1–2, and missing `Persistence_Unit/Interfaces/`. | Deleted `IServiceContracts.cs` and `ServiceSkeletons.cs`; promoted live runtime services under `Services_Unit/Core/` (`PatientService`, `SessionService`, `OrderHandshakeService`, `IsmpMedicationFormatter`); split 10 repository interfaces into `Persistence_Unit/Interfaces/`; renamed `*Context` DTOs to `SessionConfigPatientInput`, `PrescriptionSafetyInput`, and `AnemiaTitrationInput`; consolidated Scoped/Transient DI in `ServicesUnitServiceExtensions.AddNephroEdgeBackend` (`Singleton` strictly limited to `DbConnectionFactory` & `NoSqlDatabaseFactory`). |

### Part 2 — Desktop Progressive Disclosure UX & Auto-Heal Decisions (`NephroEdge.Desktop`)
1. **1-Row Global IPSG.1 Patient Context (`StickyPatientBanner`):** Compact single-row header displaying avatar initials, full name, mutual-exclusion isolation badge (`HBV+` amber vs standard precautions), inline `MRN · PatientId · demographics`, 3 borderless metrics (`Dry Weight`, `Access`, `Bed`), and `PatientSwitcherComboBox`.
2. **4-Zone `ShiftGridView` + Unified Filter Strip:** Single-row clickable filter chip toolbar (`All Beds`, `▲ High Alarms`, `◆ Warnings`, `Pending Ack`, `HBV+`), inline search (`Esc` clear, `Enter` open), shift selector (`1–4`), and steady cyan/amber `ShiftSyncNoticeBanner` (never red per IEC 60601-1-8 alarm separation). Bed tiles follow a 4-zone hierarchy (`BED-XX` + IEC 60601-1-8 pill e.g. `▲ Low BP`; name/MRN/`HBV+`; 2-column hero BP/HR/UF bar; 1-line status + 1 CTA `Review Alert →` / `Open Chart →`), support whole-card tap selection (`OnBedCardPointerPressed`), and use a `4px` semantic edge bar with an outer `CardBoxShadow` selection halo.
3. **2-Tab `AnalyticsView` with Collapsed Drawers:** Segmented switcher (`Blood Labs` vs `Sessions & Kt/V`) with biomarker pills (`All`, `K+`, `Hb`, `Phosphorus`, `PTH`), 3 session KPI chips (`AVG POST-SBP`, `AVG UF`, `LAST spKt/V`), and collapsed-by-default entry/calculator drawers (`AddLabDrawerBorder`, `KtvCalculatorExpander` running `DaugirdasKtVCalculator`, `DryWeightLogExpander`).
4. **Above-the-Fold `SafetyRxWorkbenchView` with ECRI Zero-Autopopulate:** Primary 2-card grid (`1.14*` / `0.86*`) pairs compact inline `DryWeightOrderCard` and 3-column `PrescriptionOrderCard` so `SignPrescriptionButton` (`"Sign & Send to Nurse"`) sits above the fold on `1366x768` and `1366x820`. `ClearOrderEntryAndStaleContext()` clears all inputs on patient switch; standard values require explicit opt-in via `FillStandardDefaultsButton`. Secondary tools (`MedicationAnemiaExpander`, `ClinicalReasoningExpander` with FDA Criterion 4 & FHIR R4 export) default to collapsed (`IsExpanded="False"`).
5. **Conditional Conflict Review & Collapsed `:5050` Diagnostics (`SyncMonitorView`):** Primary surface presents `Bedside Order Handshakes` (`ConflictQueueListBox`) with a calm empty state (`"✓ All Bedside Orders Synchronized"`). `ConflictResolutionFormPanel` appears only when the selected order is in `CONFLICT_REQUIRES_CLINICIAN_ACK`; confirmed/waiting orders show a calm `CalmOrderStatusCard`. Technical `:5050` bridge controls (`USB ADB (127.0.0.1)` | `Clinic Wi-Fi LAN`, outbox, HTTP logs) stay tucked inside collapsed `TechnicalSyncExpander`.
6. **Stale SQLite Cache Auto-Heal (`ClinicWorkspaceBootstrap.NeedsFreshMendeleySeed`):** On startup, detects `%#%` suffix names in `Patients` / `vw_ActiveShiftSessionBoard`, `< 12` patients, `< 12` distinct `PatientId`s on active shift `2026-11-10` Shift `1`, or legacy schema errors (`SqliteException`), safely deleting stale SQLite/WAL/SHM/LiteDB files and reseeding clean Mendeley clinical cohort rows.

### Remaining Deferred Items (Honesty Ledger)
- **`firely-cql-sdk` Runtime `.cql` Execution:** Decision trees continue executing as CQL/ELM-modeled C# AST predicates (`AndPredicate`, `OrPredicate`, `CoolDialysatePredicate`) until `firely-cql-sdk` integration.
- **Mobile Prototype Live Rewire & Post-Prototype Auth:** `Nurse interface/mobile-prototype` live `:5050` wiring, `Middleware_Unit` PIN/JWT enforcement (`MiddlewareSkeletons.cs`), 4-step NID patient registration UI, and ERPNext/Odoo webhooks remain tracked in [`OUT_OF_SCOPE_BACKLOG.md`](../milestones-and-backlog/OUT_OF_SCOPE_BACKLOG.md).
- **Remaining Legacy Multi-Type Files:** `Persistence_Unit/Entities/RelationalEntities.cs`, `NoSqlDocuments.cs`, and `Middleware_Unit/Pipeline/MiddlewareSkeletons.cs` remain scheduled for 1-class-per-file splitting; all new entities (`OrderHandshakeRecord.cs`, `OrderHandshakeAckOutcome.cs`, `SessionHistoryProjection.cs`) comply strictly with Amendment XIV.
