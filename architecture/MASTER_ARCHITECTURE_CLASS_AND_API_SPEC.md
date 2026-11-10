# NephroEdge — Master Architecture, Mermaid Class Diagram & v1 API Contract Specification

> **Repository:** [`xByteA/Graduation-Project-Documentation`](https://github.com/xByteA/Graduation-Project-Documentation)  
> **Enforced Sacred Amendments:**
> * **Amendment X (`NEPHRO-NO-FABRICATED-MED-RULES-01`):** Zero AI-invented medical rules; 100% accredited guidelines (MIT MIMIC-IV, KDIGO 2026, KDOQI, CDC MMWR, NLM RxNorm/DDInter, HL7 FHIR R4 / CQL, LOINC 99737-9, IEC 60601-1-8, IEC 62304 Class C, FDA Jan 2026 CDS Criterion 4).
> * **Amendment XI (`NEPHRO-NO-SINGLETON-LUST-01`):** Zero Singletons on domain services, repositories, or scaling/AI modules (`Scoped` / `Transient` only; stateless driver factories only).
> * **Amendment XII (`NEPHRO-DORA-GITHUB-SYNC-01`):** DORA small-step workflow synchronized across the 5 `xByteA` repositories (`Backend`, `Documentation`, `AI`, `Mobile`, `Desktop`).
> * **Amendment XIII (`NEPHRO-TEST-EVERY-CLASS-01`):** Zero untested backend classes (`7/7` suites passing against the 12,404-row Mendeley clinical dataset).
> * **Sacred Amendment XIV (`NEPHRO-SACRED-ONE-CLASS-ONE-FILE-01`):** Strictly **1 Class / 1 Interface / 1 Record Per `.cs` File** and **Zero God-Object Switchboards**.

---

## Part 1: Master System Topology & Headstart Milestone Source of Truth

### 1.1 Enterprise 6-Layer Architecture & Ready-Made Open-Source Repo Map
![NephroEdge Master Layered Architecture](nephroedge-master-layered-architecture.png)

### 1.2 Dual-Speed Data Architecture, Role-Based Interfaces & 3 Scalable CDSS Modules
![NephroEdge CDSS & Dual-Speed Architecture](nephroedge-cdss-data-modules.png)

---

## Part 2: Backend & Medical Plug-In Abstraction Layer — Mermaid UML Class Diagram

> **Sacred Amendment XIV Compliance:** Every box in the Mermaid `classDiagram` below maps `1:1` to its own dedicated `.cs` file. Multi-class dump files (`RelationalEntities.cs`, `IServiceContracts.cs`, `ServiceSkeletons.cs`, `MiddlewareSkeletons.cs`) and God-switchboards (`PersistenceFacade`) are decomposed into atomic, constructor-injected interfaces (`Scoped` / `Transient`).

### 2.1 Controllers, Middleware Pipeline, Business Services & Medical Plug-In Abstraction Layer

```mermaid
classDiagram
    direction TB

    %% =====================================================================
    %% 1. CONTROLLERS (API & DESKTOP IN-PROCESS ENTRY POINTS)
    %% =====================================================================
    class DoctorClinicalController {
        <<Scoped - DoctorClinicalController.cs>>
        -IPatientClinicalService _patientService
        -IPrescriptionDecisionService _prescriptionService
        -ISessionOptimizationService _optimizationService
        -ILabTrendService _labService
        -ICareCoordinationService _careLinkService
        +GetPatientBannerAndSummary(patientId) OperationResult~DoctorPatientWorkspaceDto~
        +EvaluateAndSignPrescription(ctx, request) OperationResult~SignedPrescriptionHandshakeDto~
        +EvaluateAnemiaTitration(ctx, request) OperationResult~AnemiaTitrationRecommendationDto~
        +UpdateTargetDryWeightScd2(ctx, request) OperationResult~DryWeightUpdateResultDto~
        +DispatchNurseDirective(ctx, directive) OperationResult~DirectiveAckDto~
    }

    class NurseShiftController {
        <<Scoped - NurseShiftController.cs>>
        -ISessionLifecycleService _sessionService
        -IRiskPredictionService _riskService
        -IIncidentReportingService _incidentService
        +GetActiveShiftBoard(sessionDate, shiftNumber) OperationResult~IReadOnlyList~ActiveSessionBoardView~~
        +AppendTelemetryAndEvaluateIdh(ctx, sessionId, tick) OperationResult~TelemetryEvaluationDto~
        +LogBedsideIncident(ctx, incident) OperationResult~string~
    }

    %% =====================================================================
    %% 2. MIDDLEWARE_UNIT (1 FILE PER INTERCEPTOR - SCOPED)
    %% =====================================================================
    class RequestContext {
        <<Record - RequestContext.cs>>
        +string CorrelationId
        +string StaffId
        +string StaffRole
        +string SourceNodeId
        +string OccurredAtUtc
    }

    class OperationResult~T~ {
        <<Record - OperationResult.cs>>
        +bool IsSuccess
        +string ErrorCode
        +string ErrorMessage
        +T Payload
    }

    class IPhysiologicalValidationMiddleware {
        <<Interface - IPhysiologicalValidationMiddleware.cs>>
        +ValidateVitalBounds(SystolicBp, DiastolicBp, HrBpm, TempC) OperationResult~bool~
        +ValidatePrescriptionBounds(Qb, Qd,UfMaxMlKgHr, BathTempC) OperationResult~bool~
    }

    class IAuditAndTelemetryMiddleware {
        <<Interface - IAuditAndTelemetryMiddleware.cs>>
        +RecordExecutionAudit(RequestContext, actionCategory, targetId, passed, ruleCode) void
    }

    %% =====================================================================
    %% 3. SERVICES_UNIT (ATOMIC BUSINESS LAYER - SCOPED, ZERO SINGLETONS)
    %% =====================================================================
    class IPrescriptionDecisionService {
        <<Interface - IPrescriptionDecisionService.cs>>
        +EvaluateCandidatePrescription(patientId, DialysisPrescriptionRecord) PrescriptionSafetyReportDto
        +SignAndSupersedePrescription(RequestContext, DialysisPrescriptionRecord) SignedPrescriptionHandshakeDto
    }

    class PrescriptionDecisionService {
        <<Scoped - PrescriptionDecisionService.cs>>
        -IPatientRepository _patientRepo
        -IMedicationRepository _medRepo
        -IAdeDecisionSupportPlugin _adePlugin
        -IPrescriptionDosingPlugin _dosingPlugin
        -ISyncQueueRepository _outboxRepo
    }

    class IRiskPredictionService {
        <<Interface - IRiskPredictionService.cs>>
        +EvaluateIntradialyticRisk(sessionId, IntradialyticTelemetryRecord) IdhRiskAssessmentDto
        +EvaluateCohortWaterAndTubingSafety(sessionDate, shiftNumber) CohortAnomalyReportDto
    }

    class RiskPredictionService {
        <<Scoped - RiskPredictionService.cs>>
        -ISessionRepository _sessionRepo
        -IIncidentRepository _incidentRepo
        -IAiNoSqlRepository _aiNoSqlRepo
        -IIdhRiskPredictionPlugin _idhPlugin
        -ICohortSurveillancePlugin _cohortPlugin
    }

    class ISessionOptimizationService {
        <<Interface - ISessionOptimizationService.cs>>
        +RecommendSessionConfig(patientId, preWeightKg, preSbp, preDbp) SessionConfigRecommendationDto
    }

    class SessionOptimizationService {
        <<Scoped - SessionOptimizationService.cs>>
        -IPatientRepository _patientRepo
        -ISessionRepository _sessionRepo
        -ISessionConfigOptimizerPlugin _optimizerPlugin
    }

    class ILabTrendService {
        <<Interface - ILabTrendService.cs>>
        +RecordLabAndVerifyBatchVariance(LabOrderRecord, IReadOnlyList~LabResultRecord~) OperationResult~int~
        +GetCrossPeriodTrends(patientId, loincCode) IReadOnlyList~LabCrossPeriodComparisonView~
    }

    %% =====================================================================
    %% 4. MEDICAL PLUG-IN ABSTRACTION LAYER (SERVICES_UNIT/PLUGINS)
    %% Wraps Accredited GitHub Repos (Local Deterministic) & Heavy AI Service
    %% =====================================================================
    class IIdhRiskPredictionPlugin {
        <<Interface - IIdhRiskPredictionPlugin.cs>>
        +string PluginProviderName
        +EvaluateIdhAndTreeShapDrivers(IdhFeatureContextDto) IdhPluginPredictionResult
    }

    class MimicIvDeterministicIdhPlugin {
        <<Transient - MimicIvDeterministicIdhPlugin.cs>>
        +EvaluateIdhAndTreeShapDrivers(IdhFeatureContextDto) IdhPluginPredictionResult
        +CheckNadirSbpDropAndUfRate() bool
    }

    class HeavyAiRemoteIdhPluginAdapter {
        <<Scoped - HeavyAiRemoteIdhPluginAdapter.cs>>
        -HttpClient _httpClient
        +EvaluateIdhAndTreeShapDrivers(IdhFeatureContextDto) IdhPluginPredictionResult
    }

    class IAdeDecisionSupportPlugin {
        <<Interface - IAdeDecisionSupportPlugin.cs>>
        +EvaluateDrugAndDialysateConflicts(patientId, candidateRxNorms, latestLabs) AdeConflictReportDto
    }

    class RxNormCqlDeterministicAdePlugin {
        <<Transient - RxNormCqlDeterministicAdePlugin.cs>>
        -IAiNoSqlRepository _noSqlRepo
        +EvaluateDrugAndDialysateConflicts(patientId, candidateRxNorms, latestLabs) AdeConflictReportDto
        +EnforceCrClUnder10EnoxaparinBlock() bool
        +FormatIsmpTallManDrugName(genericName) string
    }

    class IPrescriptionDosingPlugin {
        <<Interface - IPrescriptionDosingPlugin.cs>>
        +ComputeDaugirdasSecondGenSpKtV(preBun, postBun, hours, ufLiters, postWeightKg) double
        +ComputeBisRelativeFluidOverload(overhydrationLiters, totalBodyWaterLiters, phaseAngleDeg, sex) BisFluidStatusDto
        +EvaluateKdigo2026Anemia6InputProtocol(AnemiaSixInputsDto) AnemiaTitrationRecommendationDto
    }

    class KdigoKdoqiDeterministicDosingPlugin {
        <<Transient - KdigoKdoqiDeterministicDosingPlugin.cs>>
        +ComputeDaugirdasSecondGenSpKtV(preBun, postBun, hours, ufLiters, postWeightKg) double
        +ComputeBisRelativeFluidOverload(overhydrationLiters, totalBodyWaterLiters, phaseAngleDeg, sex) BisFluidStatusDto
        +EvaluateKdigo2026Anemia6InputProtocol(AnemiaSixInputsDto) AnemiaTitrationRecommendationDto
    }

    class ISessionConfigOptimizerPlugin {
        <<Interface - ISessionConfigOptimizerPlugin.cs>>
        +OptimizeMachineAndBathConfig(PatientSummaryView, preWeightKg, preSbp, historicalIdhRate) SessionConfigRecommendationDto
    }

    class KdoqiDeterministicSessionOptimizerPlugin {
        <<Transient - KdoqiDeterministicSessionOptimizerPlugin.cs>>
        +OptimizeMachineAndBathConfig(PatientSummaryView, preWeightKg, preSbp, historicalIdhRate) SessionConfigRecommendationDto
    }

    class IFhirR4InteropPlugin {
        <<Interface - IFhirR4InteropPlugin.cs>>
        +ExportPatientAndSessionLoinc99737Bundle(PatientSummaryView, DialysisSessionRecord) FhirPatientBundleDocument
    }

    class FirelyFhirR4LoincPlugin {
        <<Transient - FirelyFhirR4LoincPlugin.cs>>
        +ExportPatientAndSessionLoinc99737Bundle(PatientSummaryView, DialysisSessionRecord) FhirPatientBundleDocument
    }

    %% RELATIONSHIPS
    DoctorClinicalController --> IPrescriptionDecisionService
    DoctorClinicalController --> ISessionOptimizationService
    DoctorClinicalController --> ILabTrendService
    NurseShiftController --> IRiskPredictionService
    PrescriptionDecisionService ..|> IPrescriptionDecisionService
    RiskPredictionService ..|> IRiskPredictionService
    SessionOptimizationService ..|> ISessionOptimizationService

    PrescriptionDecisionService --> IAdeDecisionSupportPlugin
    PrescriptionDecisionService --> IPrescriptionDosingPlugin
    RiskPredictionService --> IIdhRiskPredictionPlugin
    SessionOptimizationService --> ISessionConfigOptimizerPlugin

    MimicIvDeterministicIdhPlugin ..|> IIdhRiskPredictionPlugin
    HeavyAiRemoteIdhPluginAdapter ..|> IIdhRiskPredictionPlugin
    RxNormCqlDeterministicAdePlugin ..|> IAdeDecisionSupportPlugin
    KdigoKdoqiDeterministicDosingPlugin ..|> IPrescriptionDosingPlugin
    KdoqiDeterministicSessionOptimizerPlugin ..|> ISessionConfigOptimizerPlugin
    FirelyFhirR4LoincPlugin ..|> IFhirR4InteropPlugin
```

---

### 2.2 Persistence Layer (`Persistence_Unit`) — Atomic Repositories, 3NF Records & Views

```mermaid
classDiagram
    direction TB

    %% =====================================================================
    %% DRIVERS (STATELESS FACTORIES ONLY)
    %% =====================================================================
    class DbConnectionFactory {
        <<Stateless Driver Factory - DbConnectionFactory.cs>>
        +string DatabaseFilePath
        +string ConnectionString
        +CreateOpenConnection() SqliteConnection
    }

    class NoSqlDatabaseFactory {
        <<Stateless Driver Factory - NoSqlDatabaseFactory.cs>>
        +string LiteDbFilePath
        +OpenDatabase() LiteDatabase
    }

    %% =====================================================================
    %% ATOMIC REPOSITORIES (1 FILE PER REPOSITORY - SCOPED)
    %% =====================================================================
    class IPatientRepository {
        <<Interface - IPatientRepository.cs>>
        +GetTotalPatientCount() int
        +InsertPatient(PatientRecord) void
        +AppendDryWeightHistory(DryWeightHistoryRecord) long
        +GetDryWeightTimeline(patientId) IReadOnlyList~DryWeightHistoryRecord~
        +AppendVascularAccessHistory(VascularAccessHistoryRecord) long
        +InsertPrescription(DialysisPrescriptionRecord) void
        +GetActivePrescription(patientId) DialysisPrescriptionRecord
        +GetPatientClinicalSummaryFromView(patientId) PatientSummaryView
    }

    class ISessionRepository {
        <<Interface - ISessionRepository.cs>>
        +InsertSession(DialysisSessionRecord) void
        +AddSessionPreSymptom(SessionPreSymptomRecord) void
        +AppendTelemetryTick(IntradialyticTelemetryRecord) long
        +CompleteSession(sessionId, endTimeUtc, postWeight, postSbp, postDbp, actualUf, spKtV, urr) void
        +GetActiveShiftSessionBoard(sessionDate, shiftNumber) IReadOnlyList~ActiveSessionBoardView~
        +GetRecentPatientNadirSbpLags(patientId, sessionCount) IReadOnlyList~int~
    }

    class ILabRepository {
        <<Interface - ILabRepository.cs>>
        +InsertLabOrder(LabOrderRecord) void
        +InsertLabResult(LabResultRecord) void
        +GetCrossPeriodComparisonForPatient(patientId, loincCode) IReadOnlyList~LabCrossPeriodComparisonView~
    }

    class IMedicationRepository {
        <<Interface - IMedicationRepository.cs>>
        +InsertSessionMedicationLog(SessionMedicationLogRecord) void
        +GetMedicationLogsForSession(sessionId) IReadOnlyList~SessionMedicationLogRecord~
    }

    class IIncidentRepository {
        <<Interface - IIncidentRepository.cs>>
        +InsertIncident(ClinicalIncidentRecord) void
        +ResolveIncident(incidentId, resolvedAtUtc) void
        +GetIncidentsBySession(sessionId) IReadOnlyList~ClinicalIncidentRecord~
    }

    class ISyncQueueRepository {
        <<Interface - ISyncQueueRepository.cs>>
        +EnqueueOutboxEvent(eventId, aggregateType, aggregateId, opType, json, nodeId, utc) long
        +GetPendingOutboxBatch(maxBatchSize) IReadOnlyList~SyncOutboxEventRecord~
        +MarkEventSynced(eventId, syncedAtUtc) void
    }

    class IValidatorAuditRepository {
        <<Interface - IValidatorAuditRepository.cs>>
        +AppendAuditLog(ValidatorAuditLogRecord) long
        +GetRecentAuditLogs(limit) IReadOnlyList~ValidatorAuditLogRecord~
    }

    class IAiNoSqlRepository {
        <<Interface - IAiNoSqlRepository.cs>>
        +UpsertMlPrediction(MlPredictionDocument) void
        +GetPredictionsBySession(sessionId) IReadOnlyList~MlPredictionDocument~
        +GetInteractionsByRxNorm(rxNormCui) IReadOnlyList~DrugInteractionRuleDocument~
        +UpsertFhirPatientBundle(FhirPatientBundleDocument) void
    }

    class IMendeleyDatasetRepository {
        <<Interface - IMendeleyDatasetRepository.cs>>
        +SeedFromMendeleyZip(zipPath, maxRows, activeBeds, sessionDate) MendeleySeedReport
    }

    %% =====================================================================
    %% CORE 3NF ENTITIES & PRE-COMPILED SQL VIEWS (1 FILE PER RECORD)
    %% =====================================================================
    class PatientRecord {
        <<3NF Table - PatientRecord.cs>>
        +string PatientId [PK]
        +string MedicalRecordNumber [UQ]
        +string FirstName
        +string MiddleName
        +string LastName
        +string DateOfBirth
        +string BiologicalSex
        +double HeightCm
        +string PrimaryEtiologyCode [FK]
        +string AttendingDoctorId [FK]
        +long HepatitisBStatus
        +long IsolationRequired
    }

    class DryWeightHistoryRecord {
        <<SCD Type-2 Table - DryWeightHistoryRecord.cs>>
        +long DryWeightHistoryId [PK]
        +string PatientId [FK]
        +double TargetDryWeightKg
        +string EffectiveFromUtc
        +string EffectiveToUtc
        +long IsCurrent
        +string PrescribedByDoctorId [FK]
    }

    class DialysisPrescriptionRecord {
        <<Append-Only Table - DialysisPrescriptionRecord.cs>>
        +string PrescriptionId [PK]
        +string PatientId [FK]
        +string DialyzerMembraneModel
        +double TargetDurationMinutes
        +double PrescribedBloodFlowMlMin
        +double PrescribedDialysateFlowMlMin
        +double DialysatePotassiumMeqL
        +double DialysateCalciumMeqL
        +double DialysateSodiumMeqL
        +double DialysateBicarbonateMeqL
        +string AnticoagulantRxNormCui [FK]
        +double AnticoagulantBolusUnits
        +long IsCurrent
    }

    class DialysisSessionRecord {
        <<3NF Table - DialysisSessionRecord.cs>>
        +string SessionId [PK]
        +string PatientId [FK]
        +string PrescriptionId [FK]
        +string ChairOrBedNumber
        +long ShiftNumber
        +string SessionStatus
        +double PreDialysisWeightKg
        +long PreSystolicBp
        +long PreDiastolicBp
        +double TargetUltrafiltrationMl
        +double CalculatedSpKtV
    }

    class ActiveSessionBoardView {
        <<SQL View - ActiveSessionBoardView.cs>>
        +string SessionId
        +string ChairOrBedNumber
        +string PatientFullName
        +double TargetDryWeightKg
        +double PreDialysisWeightKg
        +double FluidGainOverDryWeightKg
        +long LatestSystolicBp
        +double RemainingUfMl
        +long ActiveUnresolvedIncidentCount
    }

    class PatientSummaryView {
        <<SQL View - PatientSummaryView.cs>>
        +string PatientId
        +string FullName
        +long CalculatedAgeYears
        +string PrimaryEtiologyName
        +double CurrentDryWeightKg
        +string CurrentAccessType
        +double MaxBloodFlowRateMlMin
    }

    IPatientRepository --> DbConnectionFactory
    ISessionRepository --> DbConnectionFactory
    ILabRepository --> DbConnectionFactory
    IMedicationRepository --> DbConnectionFactory
    IIncidentRepository --> DbConnectionFactory
    ISyncQueueRepository --> DbConnectionFactory
    IValidatorAuditRepository --> DbConnectionFactory
    IAiNoSqlRepository --> NoSqlDatabaseFactory
    IMendeleyDatasetRepository --> DbConnectionFactory

    IPatientRepository ..> PatientRecord
    IPatientRepository ..> DryWeightHistoryRecord
    IPatientRepository ..> DialysisPrescriptionRecord
    IPatientRepository ..> PatientSummaryView
    ISessionRepository ..> DialysisSessionRecord
    ISessionRepository ..> ActiveSessionBoardView
```

---

## Part 3: NephroEdge v1 API Contracts (`API_CONTRACTS_V1.md`)

### 3.1 Mobile Bedside Sync Contract (`Graduation-Project-Mobile`)
* **`GET /api/v1/shift/active`**
  * Returns `vw_ActiveShiftSessionBoard` with pre-joined patient identity, active SCD-2 dry weight, IDWG fluid gain, latest BP/HR/UF telemetry, and unresolved incident count.
* **`POST /api/v1/sessions/{sessionId}/telemetry`**
  * Appends `IntradialyticTelemetryRecord` and triggers the deterministic **Local Device Controller Check** (`MimicIvDeterministicIdhPlugin`: $\text{SBP} < 90\text{ mmHg}$ or $\Delta\text{SBP} \ge 20\text{ mmHg}$ drop) + **TreeSHAP 3-Driver Micro-Bars** (FDA Jan 2026 CDS Criterion 4).
* **`POST /api/v1/sessions/{sessionId}/incidents`**
  * Logs structured 1-tap bedside incidents (`IDH`, `CRAMP`, `CLOT`, `ACCESS_BLEED`, `PYROGENIC`) per IEC 62366-1 (zero free-text requirement during acute crises).
* **`POST /api/v1/sync/outbox-batch`**
  * Syncs offline tablet queue with SHA-256 hash verification and routes concurrent prescription/dry-weight edits to `CONFLICT_REQUIRES_CLINICIAN_ACK` (never silent Last-Write-Wins).

### 3.2 Heavy AI Module Integration Contract (`Graduation-Project-AI`)
* **`POST /api/v1/ai/idh-predict` (Module 1: Risk & Complication Predictor)**
  * Evaluates the 24-feature Mendeley clinical vector + 10-session nadir SBP lags and returns `idhProbabilityScore`, `riskBand` (`LOW` | `HIGH` | `CRITICAL`), IEC 60601-1-8 alarm priority (`1.4–2.8 Hz Red` vs. `0.4–0.8 Hz Yellow`), and top-3 TreeSHAP physiological drivers.
* **`POST /api/v1/ai/ade-check` (Module 2: ADE & Prescription Decision Support)**
  * Evaluates RxNorm / DDInter drug-drug and drug-dialysate conflicts, enforces CrCl $<10\text{ mL/min}$ enoxaparin bleeding blocks, and returns ISMP Tall Man formatted medication alerts.
* **`POST /api/v1/ai/session-config-optimize` (Module 3: Session Config Optimizer)**
  * Recommends $Q_b$, $Q_d$, dialysate bath temperature ($35.5\text{–}36.5^\circ\text{C}$), sodium/potassium/calcium bath, and KDOQI max safe UF rate ($\le 13.0\text{ mL/kg/hr}$).

### 3.3 Doctor Controller & Essential Desktop Endpoints (`Graduation-Project-Desktop`)
> *Note: Used over `127.0.0.1:5050` during the Headstart Prototype; Desktop transitions to direct in-process C# invocation of `DoctorClinicalController` post-Headstart.*
* **`GET /api/v1/doctor/patients/{patientId}/workspace`**
  * Returns the Sticky 2-Identifier Patient & Renal Context Banner (`vw_PatientClinicalSummary`), append-only Dry Weight & Prescription timelines, BIS Relative Fluid Overload (`RFO = OH / TBW`) & Phase Angle (`<4.0°` F / `<4.5°` M), and 1-, 3-, 6-, 12-month LOINC lab trends (`vw_LabCrossPeriodComparison`).
* **`POST /api/v1/doctor/prescriptions/evaluate-and-sign`**
  * Runs deterministic ADE & renal dosing checks (`RxNormCqlDeterministicAdePlugin` + `KdigoKdoqiDeterministicDosingPlugin`), appends a new versioned `DialysisPrescriptionRecord` (never destructive `UPDATE`), and queues a **Closed-Loop Nurse Order Handshake** modal notification.
* **`POST /api/v1/doctor/anemia/evaluate-titration`**
  * Evaluates the 6 mandatory sequential KDIGO 2026 / AnemiaCare HD inputs (`CurrentHb`, `HbDelta2To4Weeks`, `TrendDirection`, `TsatPercent`, `FerritinNgMl`, `CurrentWeeklyEsaDose`) with 100% deterministic protocol encoding.
* **`POST /api/v1/doctor/dry-weight/update`**
  * Appends a new `DryWeightHistoryRecord` (triggering `trg_ClosePreviousDryWeight` SCD Type-2 closure) and dispatches a nurse confirmation handshake.
* **`GET /api/v1/troubleshooter/status`**, **`POST /api/v1/troubleshooter/seed-mendeley`**, **`POST /api/v1/troubleshooter/run-suites`**
  * Localhost System Troubleshooter endpoints battle-testing the 12,404-row Mendeley archive.
