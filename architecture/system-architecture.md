# NephroEdge B2B System Architecture (Headstart Prototype & Scaling Boundary)

> Updated by Graphify Step 4 on 2026-11-13 (`ADR-008`). Reflects the verified `.NET 9` Avalonia Desktop + `Services_Unit` + `Persistence_Unit` + `:5050` embedded SyncBridge implementation and its explicit boundary to deferred cloud/AI scaling tiers.

## Layered Architecture Diagram

```mermaid
flowchart TD
    subgraph T1["Tier 1: Presentation & Client Edge"]
        APP["Avalonia Desktop Host (App & ClinicWorkspaceBootstrap)"]
        BANNER["StickyPatientBanner & MainWindowViewModel"]
        VM_SHIFT["ShiftGridViewModel (4-Zone Risk Grid)"]
        VM_ANA["AnalyticsViewModel (Labs + Sessions & Kt/V)"]
        VM_RX["SafetyRxWorkbenchViewModel (Orders, ADE, FHIR R4)"]
        VM_SYNC["SyncMonitorViewModel (Handshakes & :5050 Ops)"]
        MOBILE["Bedside Mobile Tablet (Offline sql.js Outbox - :5050 Client)"]
    end

    subgraph T2["Tier 2: Embedded Transport & Pipeline Boundary"]
        BRIDGE["Services_Unit/SyncBridge: LocalSyncHttpHost (:5050 HttpListener)"]
        MW["Middleware_Unit: IMiddlewarePipeline & MiddlewareSkeletons (Deferred M2-AUTH)"]
    end

    subgraph T3["Tier 3: Domain, Analytics & CDSS Modules (Services_Unit - Scoped / Transient)"]
        CORE["Services_Unit/Core: PatientService, SessionService, OrderHandshakeService, IsmpMedicationFormatter"]
        ANA["Services_Unit/Analytics: DaugirdasKtVCalculator, LabTimeSeriesAnalyzer, SessionHistoryAnalyzer"]
        DSS["Services_Unit/DecisionSupport: DecisionSupportModule, ADE Evaluators, DeterministicDosingDecisionTree, SessionConfigCalculator, FhirR4SessionBundleExporter"]
        RISK["Services_Unit/RiskPrediction: RiskPredictionModule, MimicIvTelemetryArtifactFilter, TimeSeriesWindowFeatureExtractor, HemodynamicThresholdPredictor, RemoteAiPredictionAdapter"]
    end

    subgraph T4["Tier 4: Persistence_Unit (Stateless Driver Singletons + Scoped 3NF/NoSQL Repositories)"]
        FAC_SQL["DbConnectionFactory (Singleton - SQLite WAL)"]
        FAC_NOSQL["NoSqlDatabaseFactory (Singleton - LiteDB)"]
        REPOS["Scoped Repositories: Patient, Session, Lab, Incident, Medication, OrderHandshake, SyncQueue, ValidatorAudit, Catalog, MendeleyDataset, SchemaBootstrap"]
        REPO_AI["AiNoSqlRepository (Scoped - LiteDB)"]
        DB_SQL[("SQLite WAL: 01_Catalogs_3NF, 02_Tables_3NF incl. OrderHandshakes, 03_Triggers_SCD, 04_Views_Projections")]
        DB_LITE[("LiteDB Document Store: Predictions, ADE Snapshots, FHIR Payloads")]
    end

    subgraph T5["Tier 5: Deferred Post-Headstart Scaling Targets (OUT_OF_SCOPE_BACKLOG)"]
        AI_EXT["Graduation-Project-AI (Remote MedGemma / XGBoost Inference)"]
        CLOUD_PG["Central PostgreSQL + Dotmim.Sync + ERPNext / Odoo Webhooks"]
    end

    APP --> BANNER & VM_SHIFT & VM_ANA & VM_RX & VM_SYNC
    APP -->|Hosts & Restarts| BRIDGE
    MOBILE -->|"HTTP /api/v1/* (ADB 127.0.0.1:5050 or Clinic LAN)"| BRIDGE

    VM_SHIFT & VM_ANA & VM_RX & VM_SYNC -->|"Direct In-Process IServiceScopeFactory (Zero HTTP Hop)"| CORE
    VM_ANA --> ANA
    VM_RX --> DSS & RISK & ANA
    VM_SHIFT --> RISK
    BRIDGE -->|"Per-Request IServiceScopeFactory"| CORE & REPOS

    CORE --> ANA & RISK
    CORE -.->|"Project Reference (Auth/RBAC Deferred)"| MW
    CORE & ANA --> REPOS
    RISK --> REPO_AI
    RISK -.->|"Optional HTTP Fallback"| AI_EXT

    REPOS --> FAC_SQL --> DB_SQL
    REPO_AI --> FAC_NOSQL --> DB_LITE
    REPOS -.->|"SyncOutboxQueue (Deferred)"| CLOUD_PG
```

## Runtime Topology & Boundary Notes

1. **Zero-HTTP In-Process Desktop Path:** `NephroEdge.Desktop` ViewModels (`ShiftGridViewModel`, `AnalyticsViewModel`, `SafetyRxWorkbenchViewModel`, `SyncMonitorViewModel`, `StickyPatientBannerViewModel`, `MainWindowViewModel`) resolve `Scoped` services directly from `ClinicWorkspaceBootstrap.ScopeFactory` (`ServicesUnitServiceExtensions.AddNephroEdgeBackend`) with zero IPC serialization overhead.
2. **Single-Writer Embedded `:5050` Tablet Bridge (`Services_Unit/SyncBridge`):** `LocalSyncHttpHost` wraps an embedded `HttpListener` supporting `LocalSyncBindMode.LocalhostAdbOnly` (`http://127.0.0.1:5050/`) and `LocalSyncBindMode.ClinicLanBroadcast` (`http://0.0.0.0:5050/`), creating a fresh `IServiceScope` per HTTP request across `/api/v1/health`, `/api/v1/shift/active`, `/api/v1/sessions/{sessionId}/telemetry`, `/api/v1/sessions/{sessionId}/incidents`, `/api/v1/handshakes/{handshakeId}/ack`, and `/api/v1/sync/outbox-batch`.
3. **Self-Healing Edge Storage (`ClinicWorkspaceBootstrap.NeedsFreshMendeleySeed`):** Startup verification inspects `%LOCALAPPDATA%\NephroEdge\clinic_edge.sqlite` for `#1/#2` hash-suffixed patient names, `< 12` patients, `< 12` distinct `PatientId`s on `vw_ActiveShiftSessionBoard` (`2026-11-10`, Shift `1`), or `SqliteException` schema drift, automatically purging stale SQLite/LiteDB files and reseeding Mendeley clinical cohort data.
4. **Strict Anti-Singleton Lifetime Partition (`Amendment XI`):** Only `DbConnectionFactory` and `NoSqlDatabaseFactory` are registered as `Singleton`; every repository, `Core` service, `Analytics` analyzer, `DecisionSupport` evaluator, `RiskPrediction` stage, and `LocalSyncHttpHost` is `Scoped` or `Transient`.
