# Component Dependency Graph

> Updated by Graphify Step 4 on 2026-11-13 (`ADR-008`). Captures verified constructor and `IServiceScopeFactory` DI dependencies across `NephroEdge.Desktop`, `Services_Unit`, `Middleware_Unit`, and `Persistence_Unit`.

## Diagram

```mermaid
flowchart LR
    classDef hub fill:#0f3d3e,stroke:#0d9488,color:#ffffff
    classDef singleton fill:#1e293b,stroke:#64748b,color:#ffffff
    classDef scaffold fill:#3b2f1e,stroke:#d97706,color:#ffffff

    subgraph Desktop["Presentation: NephroEdge.Desktop (Avalonia .NET 9)"]
        BOOT["ClinicWorkspaceBootstrap"]
        VM_MAIN["MainWindowViewModel"]
        VM_BANNER["StickyPatientBannerViewModel"]
        VM_SHIFT["ShiftGridViewModel"]
        VM_ANA["AnalyticsViewModel"]
        VM_RX["SafetyRxWorkbenchViewModel"]
        VM_SYNC["SyncMonitorViewModel"]
    end

    subgraph Services["Business & CDSS: Services_Unit (Scoped / Transient)"]
        DI_REG["ServicesUnitServiceExtensions"]
        SYNC_HOST["SyncBridge: LocalSyncHttpHost (:5050)"]

        subgraph SvcCore["Services_Unit/Core"]
            SVC_PAT["PatientService / IPatientService"]:::hub
            SVC_SES["SessionService / ISessionService"]:::hub
            SVC_HS["OrderHandshakeService / IOrderHandshakeService"]:::hub
        end

        subgraph SvcAnalytics["Services_Unit/Analytics"]
            ANA_LAB["LabTimeSeriesAnalyzer / ILabTimeSeriesAnalyzer"]
            ANA_SES["SessionHistoryAnalyzer / ISessionHistoryAnalyzer"]
            ANA_KTV["DaugirdasKtVCalculator (Pure Static)"]
        end

        subgraph SvcDss["Services_Unit/DecisionSupport"]
            DSS_MOD["DecisionSupportModule / IDecisionSupportModule"]
            DSS_CFG["SessionConfigCalculator & DecisionTreeEvaluator"]
            DSS_FHIR["FhirR4SessionBundleExporter / IFhirR4SessionBundleExporter"]
        end

        subgraph SvcRisk["Services_Unit/RiskPrediction"]
            RISK_MOD["RiskPredictionModule / IRiskPredictionModule"]
            RISK_STAGE["ArtifactFilter, FeatureExtractor, Predictors"]
        end
    end

    subgraph Middleware["Pipeline: Middleware_Unit (Deferred M2-AUTH)"]
        MW_SKEL["IMiddlewarePipeline & MiddlewareSkeletons"]:::scaffold
    end

    subgraph Persistence["Storage: Persistence_Unit (Interfaces + Dapper/LiteDB)"]
        R_PAT["IPatientRepository / PatientRepository"]:::hub
        R_SES["ISessionRepository / SessionRepository"]:::hub
        R_HS["IOrderHandshakeRepository / OrderHandshakeRepository"]
        R_LAB["ILabRepository / LabRepository"]
        R_INC["IIncidentRepository / IncidentRepository"]
        R_CAT["ICatalogRepository / CatalogRepository"]
        R_SYNC["ISyncQueueRepository / SyncQueueRepository"]
        R_AUD["IValidatorAuditRepository / ValidatorAuditRepository"]
        R_MED["IMedicationRepository / MedicationRepository"]
        R_AI["IAiNoSqlRepository / AiNoSqlRepository"]
        R_SEED["SchemaBootstrap & MendeleyDataset Repositories"]
        DRV_SQL["DbConnectionFactory (Singleton)"]:::singleton
        DRV_NOSQL["NoSqlDatabaseFactory (Singleton)"]:::singleton
    end

    %% Bootstrap & Host Wiring
    BOOT --> DI_REG & SYNC_HOST & R_SEED & R_PAT
    DI_REG --> SvcCore & SvcAnalytics & SvcDss & SvcRisk & SYNC_HOST & Persistence

    %% Desktop ViewModel Dependencies
    VM_MAIN --> SVC_SES & SYNC_HOST
    VM_BANNER --> SVC_PAT
    VM_SHIFT --> SVC_SES & R_SES & SVC_PAT & RISK_MOD & SVC_HS
    VM_ANA --> SVC_PAT & R_CAT & R_LAB & ANA_LAB & ANA_SES & ANA_KTV
    VM_RX --> SVC_PAT & SVC_HS & R_CAT & SVC_SES & R_SES & R_MED & ANA_LAB & RISK_MOD & DSS_MOD & DSS_FHIR
    VM_SYNC --> R_SYNC & SVC_PAT & SVC_HS & SYNC_HOST

    %% SyncBridge Dependencies
    SYNC_HOST --> SVC_SES & R_SES & SVC_HS & R_SYNC

    %% Services_Unit Internal & Persistence Edges
    SVC_PAT --> R_PAT & R_CAT & SVC_HS
    SVC_SES --> R_SES & R_INC & RISK_MOD & R_AUD & R_PAT & ANA_KTV
    SVC_HS --> R_HS & R_SYNC & R_AUD
    ANA_LAB --> R_LAB
    ANA_SES --> R_SES
    DSS_MOD --> DSS_CFG
    RISK_MOD --> RISK_STAGE & R_AI
    Services -.->|"csproj Reference"| MW_SKEL

    %% Repository -> Driver Edges
    R_PAT & R_SES & R_HS & R_LAB & R_INC & R_CAT & R_SYNC & R_AUD & R_MED & R_SEED --> DRV_SQL
    R_AI --> DRV_NOSQL
```

## Analysis Notes

- **Circular dependencies:** `[]` — Strict directed acyclic graph (`NephroEdge.Desktop` $\rightarrow$ `Services_Unit` $\rightarrow$ `Persistence_Unit`). Within `Services_Unit/Core`, dependencies flow acyclically (`PatientService` $\rightarrow$ `IOrderHandshakeService`, `SessionService` $\rightarrow$ `IRiskPredictionModule` & `DaugirdasKtVCalculator`).
- **Hub nodes:** `IPatientService`, `ISessionService`, `IOrderHandshakeService`, `IPatientRepository`, `ISessionRepository`, and `DbConnectionFactory`.
- **Singletons vs. Scoped/Transient:** Only `DbConnectionFactory` and `NoSqlDatabaseFactory` are registered as `Singleton`; all 10 atomic repository interfaces, `Core` services, `Analytics` analyzers, `DecisionSupport` / `RiskPrediction` engines, and `LocalSyncHttpHost` are `Scoped` or `Transient`.
- **Removed legacy debt:** `Services_Unit/Interfaces/IServiceContracts.cs`, `Services_Unit/Scaffolds/ServiceSkeletons.cs`, and `*Context` DTOs (`SessionPatientContext`, `PrescriptionEvaluationContext`, `BiomarkerTitrationContext`) have been deleted. `PersistenceFacade` remains registered in `ServicesUnitServiceExtensions` solely for legacy test-harness compatibility, while runtime `Services_Unit` and `NephroEdge.Desktop` consume atomic `I*Repository` interfaces directly.
- **Deferred scaffolds (`Middleware_Unit`):** `Services_Unit.csproj` references `Middleware_Unit.csproj`, where `MiddlewareSkeletons.cs` remains deferred until `M2-AUTH` (`OUT_OF_SCOPE_BACKLOG.md`).
