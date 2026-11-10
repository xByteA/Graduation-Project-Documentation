# NephroEdge B2B — 3-Pillar Visual Studio Dependency Graph (`*_Unit`)

```mermaid
flowchart TD
    subgraph Client_Controllers["Presentation / Controllers (Desktop, Mobile, Admin Web)"]
        CTRL["API / UI Controllers"]
    end

    subgraph Pillar3_Services["Pillar 3: Services_Unit (Atomic Domain Services — Scaffolds for M3+)"]
        S_ID["IdentityService"]
        S_PT["PatientService"]
        S_SES["SessionService"]
        S_INC["IncidentService"]
        S_LAB["LabService"]
        S_MED["MedicationService"]
        S_SYNC["TwoWaySyncService"]
        S_ADM["ValidatorAdminService"]
        S_AI["AiCdssService"]
    end

    subgraph Pillar2_Middleware["Pillar 2: Middleware_Unit (Cross-Cutting Pipeline — Scaffolds for M3)"]
        MW_FAC["ClinicalPipelineFacade"]
        MW_AUTHN["AuthenticationMiddleware"]
        MW_AUTHZ["AuthorizationMiddleware"]
        MW_VAL["ValidationMiddleware"]
        MW_AUD["AuditTelemetryMiddleware"]
        MW_RES["OperationResult<T> & RequestContext"]
    end

    subgraph Pillar1_Persistence["Pillar 1: Persistence_Unit (100% Implemented & Verified M1 & M2)"]
        PF["PersistenceFacade (Thin Switchboard)"]
        R_CAT["CatalogRepository (ICD-10, LOINC, RxNorm, SNOMED)"]
        R_PT["PatientRepository (3NF + SCD2 Triggers + vw_PatientClinicalSummary)"]
        R_SES["SessionRepository (3NF + vw_ActiveShiftSessionBoard 'Light DB')"]
        R_INC["IncidentRepository (3NF ClinicalIncidents)"]
        R_LAB["LabRepository (3NF + vw_LabCrossPeriodComparison LAG Window)"]
        R_MED["MedicationRepository (3NF SessionMedicationLogs)"]
        R_SYNC["SyncQueueRepository (Transactional Outbox + SHA-256)"]
        R_AUD["ValidatorAuditRepository (Immutable QAPI Audit Trail)"]
        R_NOSQL["AiNoSqlRepository (LiteDB Document Store)"]
    end

    CTRL --> Pillar3_Services
    Pillar3_Services --> MW_FAC
    Pillar3_Services --> PF
    MW_FAC --> MW_AUTHN & MW_AUTHZ & MW_VAL & MW_AUD
    MW_AUTHN --> PF
    MW_AUD --> PF
    PF --> R_CAT & R_PT & R_SES & R_INC & R_LAB & R_MED & R_SYNC & R_AUD & R_NOSQL
```
