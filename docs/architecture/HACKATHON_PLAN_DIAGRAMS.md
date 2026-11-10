# NephroEdge — Master Architecture & Headstart Period Milestone Source of Truth

> **Companion Document to:** [`BACKEND_DESIGN_LOG.md`](file:///d:/Study/Programming/Projects/Grad_project/knowledge-base/docs/architecture/BACKEND_DESIGN_LOG.md)  
> **Source Plan:** [`HACKATHON_19_DAY_PLAN.md`](file:///d:/Study/Programming/Projects/Grad_project/knowledge-base/docs/project_management/HACKATHON_19_DAY_PLAN.md)  
> **Integrations:** Open-Source ERPs (ERPNext & Odoo), Research Repos (MIMIC-IV, Synthea, Firely SDK, Medplum, HL7 CQL), and GAHAR/UHIA Egyptian Accreditation Standards.  
> **Governance:** Enforces **Amendment X (`NEPHRO-NO-FABRICATED-MED-RULES-01`)**: Zero AI-hallucinated medical logic; only accredited clinical standards.  
> **Invariant:** All code developed during the **Headstart Period** (19-day sprint) remains permanently in the project as the clean-architecture foundation for the Graduation Project.

---

## Table of Contents

1. [Scope Gate & Delivery Boundaries (Headstart Core vs. Later Expansion)](#1-scope-gate--delivery-boundaries)
2. [Master System Topology & Headstart Period Milestone Source of Truth](#2-master-system-topology--headstart-period-milestone-source-of-truth)
3. [End-to-End Patient Registration Sequence Flow](#3-patient-registration-sequence-flow)
4. [19-Day Headstart Period Phased Execution Roadmap & Milestone Gate System](#4-19-day-headstart-period-phased-roadmap)
5. [Standardized Desktop Controller 4-Box Architecture Pattern](#5-standardized-desktop-controller-4-box-pattern)
6. [Controller Class Diagrams & Scalability Plans](#6-controller-class-diagrams)
   - [6.1 PatientRegistrationController (Milestone 2 — Built & Verified)](#61-patientregistrationcontroller)
   - [6.2 ClinicSetupController (Milestone 1 — Minimal Foundation)](#62-clinicsetupcontroller)
   - [6.3 ReferenceData & ClinicalCalculatorsController (Milestone 1)](#63-referencedata--clinicalcalculatorscontroller)
   - [6.4 DoctorOrdersController (Milestone 3 — Prescription & Labs)](#64-doctororderscontroller-phase-2)
   - [6.5 NurseSessionController & Consumables (Milestone 4 — Shift Board & Inventory)](#65-nursesessioncontroller--consumables-phase-3)
   - [6.6 CareCoordinationController & ShiftHub (Milestone 5 — SignalR Live Link)](#66-carecoordinationcontroller--shifthub-phase-4)
   - [6.7 ErpBridgeController & Interop (Milestone 6 — ERPNext & Odoo Webhooks)](#67-erpbridgecontroller--interop-phase-5)
7. [Registration 3NF Relational Entity-Relationship (ER) Diagram](#7-registration-3nf-relational-er-diagram)
8. [Desktop UI Route & Anti-Modal Navigation Map](#8-desktop-ui-route-map)
9. [Overall Multi-Stage Scale Plan (Headstart to Enterprise)](#9-overall-multi-stage-scale-plan)
10. [End-to-End Modular Monolith, Open-Source ERP & AI CDSS Reference Topology](#10-end-to-end-modular-monolith-open-source-erp--ai-cdss-reference)
11. [Cross-Reference & File Index](#11-cross-reference--file-index)

---

## 1. Scope Gate & Delivery Boundaries

Establishes the strict boundary between what is built in the **Active Shift Prototype** (Mendeley Data + Desktop Active Shift + Mobile Sync + Troubleshooter) versus what is deferred to Post-Prototype (`OUT_OF_SCOPE_BACKLOG.md`).

```mermaid
flowchart LR
    subgraph IN["IN: Active Shift Prototype (Mendeley Data Battle-Tested)"]
        M["[M1 Done] 3NF SQLite WAL + Mendeley Dataset<br/>(12,469 Real HD Sessions + Troubleshooter UI)"]
        N["[M2 Prototype Focus] Active Shift Desktop + Mobile Sync<br/>(vw_ActiveShiftSessionBoard, Live Vitals, Local IDH Guard)"]
        D["[M3 Target] Doctor Orders & Prescriptions<br/>(Dialysis Rx, Dry Weight SCD-2, Labs)"]
        I["[M4 Target] Doctor ↔ Nurse Live Link<br/>(SignalR ShiftHub Directives)"]
        E["[M5 Target] Open-Source ERP Bridge<br/>(ERPNext & Odoo Consumables/Invoicing)"]
    end

    subgraph LATER["DEFERRED: Post-Prototype & Scaling (Tracked in OUT_OF_SCOPE_BACKLOG.md)"]
        R["Patient Registration & NID Intake<br/>(Deferred to Post-Prototype)"]
        A["Authentication, Staff PIN & RBAC Verification<br/>(Deferred to Post-Prototype)"]
        C["Heavy AI Service (xByteA/Graduation-Project-AI)<br/>(Risk Predictor, ADE, Session Config — Scoped Only)"]
        M_HW["Dialysis Machine Hardware Telemetry<br/>(RS-232 / TCP Relay)"]
        S["Cloud PostgreSQL Two-Way Sync<br/>(Dotmim.Sync multi-branch)"]
    end

    M --> N --> D --> I --> E
    N -.->|"unblocks post-prototype"| R
    N -.->|"unblocks post-prototype"| A
    E -.->|"enables clean data for"| C
    E -.->|"financial proof unblocks"| S
    I -.->|"workflow unblocks"| M_HW
```
        S["Cloud PostgreSQL Two-Way Sync<br/>(Dotmim.Sync multi-branch)"]
    end

    R --> D --> N --> E --> I --> F
    F -.->|"enables clean data for"| C
    E -.->|"financial proof unblocks"| S
    I -.->|"workflow unblocks"| M
```

---

## 2. Master System Topology & Headstart Period Milestone Source of Truth

This diagram serves as the **single source of truth** and the **milestone tracking system** for the **Headstart Period**. It maps every ready-made repository, frontend workstation, backend service, database engine, open-source ERP, and research validator to its exact layer and milestone horizon.

> **Headstart Period Principle:** All code written in this period remains permanently in the repository. The clean architecture boundaries and 3NF database schema ensure zero rework when expanding into the graduation project and enterprise cloud phases.

```mermaid
flowchart LR
    subgraph L1["1. Client & Offline Edge Tier (On-Premises Workstations)"]
        direction TB
        UI_DOC["[M2 ACTIVE] Doctor Desktop Workstation<br/>Doctor_interface/<br/>(React 18 + Vite + TS · NID 4-Step Form)"]
        UI_NURSE_TAB["[M4 TARGET] Nurse Bedside Tablet<br/>Nurse interface/mobile-prototype/<br/>(nephroedge-nurse-app.apk · 1-Tap Vitals)"]
        UI_NURSE_STA["[M4 TARGET] Ward Telemetry Station<br/>Nurse interface/telemetry-dashboard/<br/>(Real-Time Chair Matrix & Sync Monitor)"]
        UI_WRAP["[M7 TARGET] Desktop Packaging & Updater<br/>tryphotino/photino.NET + velopack/velopack<br/>(Native ~20MB .exe + 1-Click Silent Updates)"]
        UI_LAN["[M2 ACTIVE] Admin Web Portal<br/>(Same React bundle served over Clinic LAN :5000)"]
        UI_DOC --- UI_WRAP
    end

    subgraph L2["2. Edge Host & Monolith Engine (.NET 9 In-Process on Clinic PC)"]
        direction TB
        CTRL_REG["[M2 ACTIVE] PatientRegistrationController<br/>(NID 14-Digit Checksum, BSA, TBW, CDC Isolation)"]
        CTRL_ORD["[M3 TARGET] DoctorOrdersController<br/>(Dialysis Rx Qb/Qd, SCD-2 Dry Weight, LOINC Labs)"]
        CTRL_SES["[M4 TARGET] NurseSessionController<br/>(Shift Board View, Daugirdas spKt/V, Consumables)"]
        HUB_SIG["[M5 TARGET] SignalR ShiftHub<br/>(Doctor ↔ Nurse Live Directives & Sign-Off)"]
        CTRL_ERP["[M6 TARGET] ErpBridgeController<br/>(Transactional Outbox Dispatcher to ERPs)"]
        MW_SEC["[M1 DONE] Middleware & Resilience<br/>(RequestContext, MIMIC-IV Guardrails, Polly v8)"]
        
        CTRL_REG --> MW_SEC
        CTRL_ORD --> MW_SEC
        CTRL_SES --> MW_SEC
        HUB_SIG --> MW_SEC
        CTRL_ERP --> MW_SEC
    end

    subgraph L3["3. Edge Data Persistence Tier (Dual-Speed Database Architecture)"]
        direction TB
        DB_SQLITE[("[M1 DONE] SQLite LocalDB (3NF/BCNF)<br/>6 Relational Base Tables + SCD-2 History<br/>ICD-10, LOINC, RxNorm & SNOMED Catalogs")]
        DB_LIGHT[("[M4 TARGET] ⚡ Light DB View<br/>vw_ActiveShiftBoard<br/>Live Bedside Vitals / 0ms Latency")]
        DB_HEAVY[("[M1 DONE] 🏛️ Heavy DB (3NF Store)<br/>Longitudinal Patient & Session History<br/>Standardized eMAR & Audit Pool")]
        DB_NOSQL[("[M1 DONE] LiteDB Document Store<br/>CDSS Inference Ledger & Rule Cache")]
        QUEUE_OUT[("[M6 TARGET] Sync Outbox Queue<br/>HLC Timestamps + SHA-256 Hashes")]
        
        DB_LIGHT -.->|"sync on session close"| DB_HEAVY
    end

    subgraph L4["4. Verified Research Repos & Clinical Standards (Amendment X Verified)"]
        direction TB
        REPO_FHIR["[M2 ACTIVE] Firely .NET SDK (Hl7.Fhir.R4)<br/>FirelyTeam/firely-net-sdk<br/>(FHIR R4 Patient Exporter)"]
        REPO_MIMIC["[M4 TARGET] MIT MIMIC-IV Guardrails<br/>MIT-LCP/mimic-code<br/>(IDH ΔSBP ≥ 20 mmHg & Artifact Filter)"]
        REPO_CQL["[M3 TARGET] HL7 CQL Engine<br/>cqframework/clinical_quality_language<br/>(KDIGO/KDOQI Deterministic Rules)"]
        REPO_SYN["[M6 TARGET] Synthea ESRD Cohort<br/>synthetichealth/synthea<br/>(100 Synthetic Patient E2E Tests)"]
        FORM_MATH["[M1 DONE] Peer-Reviewed Clinical Math<br/>(Mosteller BSA, Watson TBW, Daugirdas spKt/V)"]
    end

    subgraph L5["5. Open-Source ERP & Interoperability Ecosystem (External Outbox Bridges)"]
        direction TB
        ERP_NEXT["[M6 TARGET] ERPNext Healthcare<br/>frappe/erpnext & frappe/health<br/>(Dialyzer Reuse, Lines & EPO/Iron Stock)"]
        ERP_ODOO["[M6 TARGET] Odoo Community Edition<br/>odoo/odoo + OCA Localization<br/>(Hospital Invoices, ETA & ZATCA E-Invoicing)"]
        EMR_MEDP["[M6 TARGET] Medplum / HAPI FHIR Server<br/>medplum/medplum<br/>(Headless FHIR R4 Instant Portability Proof)"]
        PORTAL_BMC["[COMMERCIAL DONE] Corporate Landing & BMC<br/>landing/ (Astro v5 + GSAP)<br/>(48-Hr Digitization & GAHAR Safety Compliance)"]
    end

    subgraph L6["6. Post-Headstart Expansion (Graduation Project Enterprise Horizon)"]
        direction TB
        CLOUD_PG[("[POST-HEADSTART] Central PostgreSQL Hub<br/>(Dotmim.Sync Multi-Branch Cloud Warehouse)")]
        CDSS_AI["[POST-HEADSTART] The 3 Scalable CDSS Modules<br/>1. Risk & Crash Predictor (MedGemma)<br/>2. ADE Mitigation & DDInter Trees<br/>3. Real-Time Session Config Optimizer"]
        IOT_RELAY["[POST-HEADSTART] Dialysis Machine Serial Relay<br/>backend/scripts/telemetry-relay.cjs<br/>(Fresenius 4008/5008 & B. Braun RS-232)"]
    end

    %% Client to Edge Host Connections
    UI_DOC -->|"HTTP JSON (localhost:5000)"| CTRL_REG
    UI_DOC -->|"Prescriptions & Orders"| CTRL_ORD
    UI_LAN -->|"Clinic LAN (:5000)"| CTRL_REG
    UI_NURSE_TAB -->|"1-Tap Bedside Vitals (Wi-Fi)"| CTRL_SES
    UI_NURSE_STA -->|"Matrix Sync Monitor"| HUB_SIG

    %% Edge Host to Data Persistence
    MW_SEC -->|"Atomic Dapper Transactions"| DB_SQLITE
    CTRL_SES -->|"Fast Bedside Reads"| DB_LIGHT
    MW_SEC -->|"Commit Aggregate"| DB_HEAVY
    MW_SEC -->|"Stage Inference / Cache"| DB_NOSQL
    MW_SEC -->|"Enqueue Event"| QUEUE_OUT

    %% Research & Clinical Standards Connections
    CTRL_REG --- FORM_MATH
    CTRL_REG --- REPO_FHIR
    CTRL_ORD --- REPO_CQL
    CTRL_SES --- REPO_MIMIC

    %% Outbox to External ERPs
    QUEUE_OUT -->|"Webhook: Session Closed"| ERP_NEXT
    QUEUE_OUT -->|"Webhook: Invoice Gen"| ERP_ODOO
    REPO_FHIR -.->|"FHIR Bundle Push"| EMR_MEDP

    %% Post-Headstart Future Data Flow
    QUEUE_OUT -.->|"Future Two-Way Sync"| CLOUD_PG
    DB_HEAVY -.->|"Future ML Features"| CDSS_AI
    IOT_RELAY -.->|"Real-Time Data Stream"| CTRL_SES

---

## 3. Patient Registration Sequence Flow

Shows the exact transactional execution of a patient registration: National ID inspection, FluentValidation, clinical formulas, and the atomic commit across 6 relational tables + transactional outbox.

```mermaid
sequenceDiagram
    autonumber
    actor Doc as Doctor / Registrar
    participant UI as Desktop React App
    participant API as PatientRegistrationController
    participant Svc as PatientRegistrationService
    participant Val as FluentValidation Pipeline
    participant Rule as Medical Rule Engines
    participant Repo as PatientRegistrationRepository
    participant DB as SQLite LocalDB (Single TX)
    participant Outbox as SyncOutboxQueue

    Doc->>UI: Enters 14-digit Egyptian National ID
    UI->>API: GET /api/patients/national-id/{nid}/insight
    API->>Svc: InspectNationalId(nid)
    Svc->>Rule: EgyptianNationalIdParser.Parse()
    Rule-->>Svc: DOB, Biological Sex, Governorate
    Svc->>Repo: Check Duplicate National ID
    Repo-->>Svc: IsDuplicate (false)
    Svc-->>UI: NationalIdInsight (Auto-fills Step 1)

    Doc->>UI: Completes 4-Step Form & Clicks Confirm
    UI->>API: POST /api/patients (RegisterPatientCommand)
    API->>Svc: Register(ctx, cmd)
    Svc->>Val: Validate(cmd)
    Val-->>Svc: ValidationResult (IsValid = true)
    
    Svc->>Rule: AnthropometricCalculator (Mosteller BSA, Watson TBW, BMI)
    Svc->>Rule: InfectionControlPolicy (CDC MMWR / KDIGO Isolation)
    
    Svc->>Repo: RegisterAtomically(PatientRegistrationAggregate)
    activate DB
    Repo->>DB: BEGIN TRANSACTION
    Repo->>DB: INSERT INTO Patients
    Repo->>DB: INSERT INTO PatientIdentifiers (National ID, MRN)
    Repo->>DB: INSERT INTO PatientContacts (Phone, Address, Emergency)
    Repo->>DB: INSERT INTO PatientViralSerology (HBV, HCV, HIV, Anti-HBs)
    Repo->>DB: INSERT INTO PatientDryWeightHistory (Baseline SCD-2)
    Repo->>DB: INSERT INTO PatientVascularAccessHistory (Baseline SCD-2)
    Repo->>Outbox: INSERT INTO SyncOutboxQueue (PatientRegistered Event)
    Repo->>DB: COMMIT TRANSACTION
    deactivate DB
    
    Svc-->>API: OperationResult.Success(PatientRegistrationReceipt)
    API-->>UI: 201 Created + Receipt (MRN, Isolation Banner, Metrics)
    UI-->>Doc: Shows Patient Profile & 1-Click FHIR Export
```

---

## 4. 19-Day Headstart Period Phased Execution Roadmap & Milestone Gate System

A strictly sequential delivery roadmap where each milestone produces a production-grade, tested capability that permanently persists into the graduation project codebase.

```mermaid
flowchart TD
    M1["Milestone 1 (Days 1–2): Core Persistence & 3NF Engine ✅ DONE<br/>• Persistence_Unit, 6 Relational Tables, SCD-2 Triggers, LiteDB NoSQL<br/>• 4 Catalogs (ICD-10, LOINC, RxNorm, SNOMED) · Passed 6/6 Deterministic Tests (1,185 ms)"]
    
    M2["Milestone 2 (Days 3–4): Patient Registration & Doctor Desktop 🔥 ACTIVE<br/>• Doctor_interface/ 4-Step Registration Wizard & Egyptian NID Auto-Fill<br/>• Anthropometrics (Mosteller BSA, Watson TBW) · CDC/KDIGO Viral Serology Isolation<br/>• FirelyTeam/firely-net-sdk FHIR R4 Patient Exporter · 1-Click Profile View"]
    
    M3["Milestone 3 (Days 5–7): Doctor Orders & Prescriptions ⏳ TARGET<br/>• DoctorOrdersController & Dialysis Prescriptions (Qb, Qd, Dialysate Bath & Heparin)<br/>• PatientDryWeightHistory (SCD-2 Automatic Closure) · Vascular Access Lifecycle<br/>• LOINC Laboratory Panel Trend Viewer · HL7 CQL Deterministic Clinical Rules"]
    
    M4["Milestone 4 (Days 8–11): Nurse Shift Board & Bedside Mobile ⏳ TARGET<br/>• Nurse Bedside App (nephroedge-nurse-app.apk) · Telemetry Ward Grid (telemetry-dashboard/)<br/>• Light DB (vw_ActiveShiftBoard) 0ms Bedside Access · Pre/Intra/Post Vitals Ticks<br/>• MIT MIMIC-IV Guardrails (IDH ΔSBP ≥ 20 mmHg) · Daugirdas 2nd-gen spKt/V Adequacy"]
    
    M5["Milestone 5 (Days 12–14): Real-Time Care Link & ShiftHub ⏳ TARGET<br/>• SignalR ShiftHub LAN WebSocket Connection (Doctor ↔ Nurse Bedside Link)<br/>• Doctor Issues Active Directive → Nurse Bedside Tablet Displays Banner <1s<br/>• Nurse Acknowledges Directive → Immutable Audit Log & Liability Shield Confirmed"]
    
    M6["Milestone 6 (Days 15–16): Open-Source ERP & Medical Trust Bridges ⏳ TARGET<br/>• Synthea ESRD 100-Patient Synthetic Test Cohort Validation (JAMIA 2018)<br/>• ERPNext Healthcare Webhook (Auto-Deducts Dialyzers, Lines & EPO/Iron Lots)<br/>• Odoo Community Webhook (Patient Invoices + Egyptian ETA & Saudi ZATCA E-Invoicing)<br/>• Medplum Headless FHIR R4 Push · GAHAR Accreditation Shift Reports"]
    
    M7["Milestone 7 (Day 17): Packaging, Hardening & Local Backups ⏳ TARGET<br/>• tryphotino/photino.NET Native Windows .exe Wrapper (~20MB Footprint)<br/>• velopack/velopack 1-Click Silent Background Delta Updater<br/>• Automated Daily SQLite WAL Backup Cron · Minimal PIN Authentication"]
    
    M8["Milestone 8 (Day 18): Clinician Simulation & Time-Motion Benchmark<br/>• Nephrologist dry-run: <90s complete registration, <15s bedside vitals entry<br/>• Paper binder comparison proof (48-hour digitization ROI metric)"]
    
    M9["Milestone 9 (Day 19): Headstart Period Demo & Milestone Sign-Off<br/>• Live end-to-end flow: Registration → Rx → Shift Execution → Live Directive → ERP Stock Deduction"]

    M1 --> M2 --> M3 --> M4 --> M5 --> M6 --> M7 --> M8 --> M9
```

### Headstart Period Milestone System Ledger (Source of Truth)

| Milestone Tag | Target Horizon | Repositories & Modules Integrated | Scientific & Regulatory Grounding | Status |
| :--- | :--- | :--- | :--- | :--- |
| **`[M1 DONE]`** | Days 1–2 | `Persistence_Unit`, SQLite 3NF LocalDB, LiteDB NoSQL, ICD-10, LOINC, RxNorm, SNOMED | CMS ICD-10-CM, Regenstrief LOINC, NLM RxNorm | **✅ 100% Complete (6/6 Tests Passed)** |
| **`[M2 ACTIVE]`** | Days 3–4 | `Doctor_interface/`, `PatientRegistrationController`, `FirelyTeam/firely-net-sdk` | Egyptian National ID Checksum, Mosteller BSA, Watson TBW, CDC Hepatitis Isolation | **🔥 Active Headstart Focus** |
| **`[M3 TARGET]`** | Days 5–7 | `DoctorOrdersController`, `cqframework/clinical_quality_language` | KDIGO 2015 Hemodialysis Guidelines, SCD-2 Dry Weight, Vascular Access | **⏳ Queued for Headstart** |
| **`[M4 TARGET]`** | Days 8–11 | `Nurse interface/mobile-prototype/`, `telemetry-dashboard/`, `MIT-LCP/mimic-code` | Daugirdas 2nd-gen spKt/V (*J Am Soc Nephrol* 1993), MIT MIMIC-IV IDH Criteria | **⏳ Queued for Headstart** |
| **`[M5 TARGET]`** | Days 12–14 | SignalR `ShiftHub`, `CareCoordinationController` | Clinical Directive Audit Trail & Physician Sign-off Liability Shield | **⏳ Queued for Headstart** |
| **`[M6 TARGET]`** | Days 15–16 | `frappe/erpnext`, `frappe/health`, `odoo/odoo`, `medplum/medplum`, `synthetichealth/synthea` | Consumables leakage mitigation, Egyptian ETA & Saudi ZATCA e-invoicing, GAHAR QAPI | **⏳ Queued for Headstart** |
| **`[M7 TARGET]`** | Day 17 | `tryphotino/photino.NET`, `velopack/velopack`, SQLite WAL Cron | Air-gapped clinic offline survivability, zero-dependency 20MB executable | **⏳ Queued for Headstart** |
| **`[COMMERCIAL]`**| Continuous | `landing/` (Astro v5, GSAP, Tailwind CSS, `business-model-canvas.html`) | 48-Hour digitization ROI, GAHAR clinical safety, BMC investor proof | **✅ Commercial Baseline Complete** |
| **`[EXPANSION]`** | Post-Headstart | The 3 CDSS Modules, MedGemma, `Dotmim.Sync`, Fresenius/B. Braun Hardware Relay | Predictive ML, Multi-clinic cloud PostgreSQL warehouse, IoT serial relay | **🚀 Graduation Project Roadmap** |

---

## 5. Standardized Desktop Controller 4-Box Pattern

To maintain team ownership and strict clean architecture, every single desktop controller in NephroEdge adheres to this exact 4-layer isolation contract:

```mermaid
flowchart LR
    subgraph HTTP["1. Controller Tier (HTTP Only)"]
        C["ASP.NET Core Controller<br/>• Inherits ClinicalControllerBase<br/>• Binds HTTP Command/Query<br/>• Translates OperationResult to RFC 9457"]
    end

    subgraph DOMAIN["2. Domain Service Tier (Business Workflows)"]
        S["Domain Service<br/>• Implements atomic Interface<br/>• Coordinates business steps<br/>• Emits Transactional Outbox events"]
    end

    subgraph RULES["3. Medical & Rule Engine (Pure, Tested)"]
        V["Clinical Validators & Rules<br/>• FluentValidation command rules<br/>• Pure mathematical formulas (BSA, TBW)<br/>• Infection control policies (Zero DB deps)"]
    end

    subgraph DATA["4. Persistence Tier (Data Access Only)"]
        R["Atomic Repository<br/>• Dapper parameterized queries<br/>• Pre-compiled SQL VIEW projections<br/>• Enforces single DB transactions"]
        DB[("SQLite LocalDB / PostgreSQL")]
        R --> DB
    end

    C --> S
    S --> V
    S --> R
```

---

## 6. Controller Class Diagrams

### 6.1 PatientRegistrationController
*Current Status: 100% Implemented & Verified in Phase 1*

```mermaid
classDiagram
    class ClinicalControllerBase {
        <<abstract>>
        #BuildRequestContext() RequestContext
        #ToActionResult~T~(OperationResult~T~) IActionResult
    }

    class PatientRegistrationController {
        -IPatientRegistrationService _registrationService
        +Register(RegisterPatientCommand) IActionResult
        +Search(search, limit, offset) IActionResult
        +GetProfile(patientId) IActionResult
        +InspectNationalId(nid) IActionResult
        +ExportFhir(patientId) IActionResult
    }

    class IPatientRegistrationService {
        <<interface>>
        +Register(ctx, cmd) OperationResult~PatientRegistrationReceipt~
        +Search(ctx, term, limit, offset) OperationResult~PagedResult~
        +GetProfile(ctx, patientId) OperationResult~PatientProfileDto~
        +InspectNationalId(ctx, nid) OperationResult~NationalIdInsight~
        +ExportFhirBundle(ctx, patientId) OperationResult~string~
    }

    class PatientRegistrationService {
        -PersistenceFacade _persistence
        -IValidator~RegisterPatientCommand~ _validator
        -FhirPatientBundleMapper _fhirMapper
    }

    class RegisterPatientCommandValidator {
        +Validate(cmd) ValidationResult
    }

    class EgyptianNationalIdParser {
        <<static>>
        +Parse(nid, today) NationalIdInsight
    }

    class AnthropometricCalculator {
        <<static>>
        +Calculate(kg, cm, age, sex) AnthropometricProfile
    }

    class InfectionControlPolicy {
        <<static>>
        +Assess(hbsAg, antiHcv, hiv, antiHbs) InfectionControlAssessment
    }

    class FhirPatientBundleMapper {
        +BuildBundleJson(profile) string
    }

    class PatientRegistrationRepository {
        -DbConnectionFactory _dbFactory
        +RegisterAtomically(aggregate)
        +SearchRegistry(term, limit, offset)
        +FindMrnByIdentifier(system, value)
        +GetProfile(patientId)
        +GetSerologyTimeline(patientId)
    }

    ClinicalControllerBase <|-- PatientRegistrationController
    PatientRegistrationController --> IPatientRegistrationService
    IPatientRegistrationService <|.. PatientRegistrationService
    PatientRegistrationService --> RegisterPatientCommandValidator
    PatientRegistrationService --> EgyptianNationalIdParser
    PatientRegistrationService --> AnthropometricCalculator
    PatientRegistrationService --> InfectionControlPolicy
    PatientRegistrationService --> FhirPatientBundleMapper
    PatientRegistrationService --> PatientRegistrationRepository
```

---

### 6.2 ClinicSetupController
*Current Status: Implemented (Minimal Foundation)*

```mermaid
classDiagram
    class ClinicSetupController {
        -IClinicSetupService _setupService
        +ListStaff(role) IActionResult
        +RegisterStaff(RegisterStaffCommand) IActionResult
    }

    class IClinicSetupService {
        <<interface>>
        +ListStaff(ctx, role) OperationResult~IReadOnlyList~StaffMemberRecord~~
        +RegisterStaff(ctx, cmd) OperationResult~StaffMemberRecord~
    }

    class ClinicSetupService {
        -PersistenceFacade _persistence
    }

    class CatalogRepository {
        -DbConnectionFactory _dbFactory
        +UpsertStaffMember(staff)
        +GetActiveStaffByRole(role)
        +GetStaffById(staffId)
    }

    ClinicalControllerBase <|-- ClinicSetupController
    ClinicSetupController --> IClinicSetupService
    IClinicSetupService <|.. ClinicSetupService
    ClinicSetupService --> CatalogRepository
```

---

### 6.3 ReferenceData & ClinicalCalculatorsController
*Current Status: 100% Implemented & Verified in Phase 1*

```mermaid
classDiagram
    class ReferenceDataController {
        -CatalogRepository _catalogs
        +GetReferenceData() IActionResult
    }

    class ClinicalCalculatorsController {
        +CalculateAnthropometrics(weight, height, age, sex) IActionResult
        +AssessInfectionControl(hbsAg, antiHcv, hiv, antiHbs) IActionResult
    }

    class ClinicalReferenceData {
        <<static>>
        +Governorates : IReadOnlyList~GovernorateInfo~
        +BloodTypes : IReadOnlyList~string~
        +VascularAccessTypes : IReadOnlyList~string~
        +SerologyStatuses : IReadOnlyList~string~
    }

    class CatalogRepository {
        +GetAllRenalEtiologies()
        +GetAllLoincLabDefinitions()
        +GetAllRxNormMedications()
        +GetAllSymptomDefinitions()
    }

    ClinicalControllerBase <|-- ReferenceDataController
    ClinicalControllerBase <|-- ClinicalCalculatorsController
    ReferenceDataController --> ClinicalReferenceData
    ReferenceDataController --> CatalogRepository
    ClinicalCalculatorsController --> AnthropometricCalculator
    ClinicalCalculatorsController --> InfectionControlPolicy
```

---

### 6.4 DoctorOrdersController (Phase 2)
*Timeline: Days 4–7*

```mermaid
classDiagram
    class DoctorOrdersController {
        -IDoctorOrdersService _ordersService
        +PrescribeDialysis(PrescriptionCommand) IActionResult
        +ChangeDryWeight(ChangeDryWeightCommand) IActionResult
        +UpdateVascularAccess(UpdateAccessCommand) IActionResult
        +RecordLabResults(RecordLabPanelCommand) IActionResult
        +GetMasterChart(patientId) IActionResult
    }

    class IDoctorOrdersService {
        <<interface>>
        +CreatePrescription(ctx, cmd) OperationResult~string~
        +ChangeDryWeight(ctx, cmd) OperationResult~long~
        +UpdateVascularAccess(ctx, cmd) OperationResult~long~
        +RecordLabPanel(ctx, cmd) OperationResult~int~
        +GetMasterChart(ctx, patientId) OperationResult~MasterChartDto~
    }

    class DoctorOrdersService {
        -PersistenceFacade _persistence
        -PrescriptionValidator _rxValidator
    }

    class PatientRepository {
        +InsertPrescription(prescription)
        +AppendDryWeightHistory(dryWeight)
        +AppendVascularAccessHistory(access)
    }

    class LabRepository {
        +InsertLabObservation(observation)
        +GetLabHistoryByPatient(patientId)
    }

    ClinicalControllerBase <|-- DoctorOrdersController
    DoctorOrdersController --> IDoctorOrdersService
    IDoctorOrdersService <|.. DoctorOrdersService
    DoctorOrdersService --> PatientRepository
    DoctorOrdersService --> LabRepository
```

---

### 6.5 NurseSessionController & Consumables (Phase 3)
*Timeline: Days 8–11*

```mermaid
classDiagram
    class NurseSessionController {
        -ISessionService _sessionService
        +GetShiftBoard(date, shiftNumber) IActionResult
        +StartSession(StartSessionCommand) IActionResult
        +RecordVitalsTick(RecordVitalsTickCommand) IActionResult
        +CompleteSession(CompleteSessionCommand) IActionResult
        +ReportIncident(ReportIncidentCommand) IActionResult
        +GetShiftConsumablesSummary(date, shiftNumber) IActionResult
    }

    class ISessionService {
        <<interface>>
        +GetActiveShiftBoard(ctx, date, shift) OperationResult~IReadOnlyList~ActiveSessionBoardView~~
        +StartSession(ctx, cmd) OperationResult~string~
        +RecordVitalsTick(ctx, cmd) OperationResult~long~
        +CompleteSession(ctx, cmd) OperationResult~SessionAdequacyDto~
        +GetShiftConsumables(ctx, date, shift) OperationResult~ShiftConsumablesDto~
    }

    class SessionService {
        -PersistenceFacade _persistence
        -PhysiologicalGuardrails _guardrails
        -AdequacyCalculator _adequacy
    }

    class PhysiologicalGuardrails {
        <<static>>
        +ValidateBloodPressure(sbp, dbp) bool
        +CheckIdhThreshold(sbpDelta, nadirSbp) bool
    }

    class AdequacyCalculator {
        <<static>>
        +CalculateSpKtVDaugirdas(preBUN, postBUN, hours, ufLiters, postWeightKg) double
        +CalculateUrrPercent(preBUN, postBUN) double
    }

    class SessionRepository {
        +GetActiveShiftBoardView(date, shift)
        +InsertSession(session)
        +InsertVitalsTick(tick)
        +UpdateSessionCompletion(postData)
    }

    ClinicalControllerBase <|-- NurseSessionController
    NurseSessionController --> ISessionService
    ISessionService <|.. SessionService
    SessionService --> PhysiologicalGuardrails
    SessionService --> AdequacyCalculator
    SessionService --> SessionRepository
```

---

### 6.6 CareCoordinationController & ShiftHub (Phase 4)
*Timeline: Days 12–14*

```mermaid
classDiagram
    class CareCoordinationController {
        -ICareCoordinationService _coordService
        +IssueDirective(IssueDirectiveCommand) IActionResult
        +AcknowledgeDirective(directiveId) IActionResult
        +GetOpenDirectives(sessionId) IActionResult
    }

    class ShiftHub {
        <<SignalR Hub>>
        +JoinShiftGroup(date, shiftNumber) Task
        +BroadcastDirective(directiveEvent) Task
        +BroadcastAcknowledgement(ackEvent) Task
    }

    class ICareCoordinationService {
        <<interface>>
        +IssueDirective(ctx, cmd) OperationResult~string~
        +AcknowledgeDirective(ctx, directiveId) OperationResult~bool~
        +GetOpenDirectives(ctx, sessionId) OperationResult~IReadOnlyList~DirectiveDto~~
    }

    class CareCoordinationService {
        -IHubContext~ShiftHub~ _hubContext
        -PersistenceFacade _persistence
    }

    ClinicalControllerBase <|-- CareCoordinationController
    CareCoordinationController --> ICareCoordinationService
    ICareCoordinationService <|.. CareCoordinationService
    CareCoordinationService --> ShiftHub
```

---

### 6.7 ErpBridgeController & Interop (Phase 5)
*Timeline: Days 15–16*

```mermaid
classDiagram
    class ErpBridgeController {
        -IErpBridgeService _erpService
        +TriggerErpSync(shiftDate, shiftNumber) IActionResult
        +GetOutboxStatus() IActionResult
    }

    class IErpBridgeService {
        <<interface>>
        +SyncCompletedShiftToErpNext(ctx, shiftDate, shiftNumber) OperationResult~int~
        +DraftShiftInvoicesInOdoo(ctx, shiftDate, shiftNumber) OperationResult~int~
    }

    class ErpBridgeService {
        -PersistenceFacade _persistence
        -HttpClient _erpHttpClient
        -PollyResiliencePipeline _resilience
    }

    class SyncQueueRepository {
        +GetPendingEvents(limit)
        +MarkEventSynced(eventId)
    }

    ClinicalControllerBase <|-- ErpBridgeController
    ErpBridgeController --> IErpBridgeService
    IErpBridgeService <|.. ErpBridgeService
    ErpBridgeService --> SyncQueueRepository
```

---

## 7. Registration 3NF Relational ER Diagram

```mermaid
erDiagram
    StaffMembers ||--o{ Patients : "attending physician"
    RenalEtiologyCatalog ||--o{ Patients : "primary cause"
    Patients ||--o{ PatientIdentifiers : "official IDs (NID, MRN)"
    Patients ||--|| PatientContacts : "contact & residence"
    Patients ||--o{ PatientViralSerology : "serology timeline"
    Patients ||--o{ PatientDryWeightHistory : "SCD-2 weight history"
    Patients ||--o{ PatientVascularAccessHistory : "SCD-2 access history"
    Patients ||--o{ DialysisPrescriptions : "active dialysis orders"
    Patients ||--o{ SyncOutboxQueue : "transactional events"

    Patients {
        TEXT PatientId PK "GUID v7"
        TEXT MedicalRecordNumber UK "Format: SITE-YEAR-SEQ"
        TEXT FirstName "Given name"
        TEXT MiddleName "Father's name"
        TEXT LastName "Family name"
        TEXT DateOfBirth "ISO-8601 date (YYYY-MM-DD)"
        TEXT BiologicalSex "CHECK IN ('M', 'F')"
        REAL HeightCm "CHECK BETWEEN 50.0 AND 250.0"
        TEXT BloodType "ABO/Rh"
        TEXT DialysisStartDate "First-ever HD date"
        TEXT PrimaryEtiologyCode FK "References ICD-10 Catalog"
        TEXT AttendingDoctorId FK "References StaffMembers"
        INTEGER HepatitisBStatus "0=Negative, 1=Positive"
        INTEGER IsolationRequired "0=General, 1=Dedicated Room/Machine"
        INTEGER IsActive "1=Active, 0=Archived"
        TEXT CreatedAtUtc "Timestamp"
        TEXT UpdatedAtUtc "Timestamp"
    }

    PatientIdentifiers {
        INTEGER IdentifierId PK "Autoincrement"
        TEXT PatientId FK "References Patients"
        TEXT IdentifierSystem "EG-NATIONAL-ID | PASSPORT | UHIA"
        TEXT IdentifierValue UK "Unique National ID"
        TEXT IssuedCountry "Default: EGY"
    }

    PatientContacts {
        TEXT PatientId PK,FK "References Patients (1-to-1)"
        TEXT MobilePhone "Primary contact"
        TEXT AlternatePhone "Optional contact"
        TEXT Governorate "Egyptian Governorate"
        TEXT CityOrDistrict "District"
        TEXT StreetAddress "Address"
        TEXT EmergencyContactName "Next of kin"
        TEXT EmergencyContactRelationship "Relationship"
        TEXT EmergencyContactPhone "Kin phone"
    }

    PatientViralSerology {
        INTEGER SerologyId PK "Autoincrement"
        TEXT PatientId FK "References Patients"
        TEXT HbsAgStatus "Positive | Negative | Unknown"
        TEXT AntiHcvStatus "Positive | Negative | Unknown"
        TEXT HivStatus "Positive | Negative | Unknown"
        REAL AntiHbsTiterMiuMl ">= 10 mIU/mL = Immune"
        TEXT TestedOnDate "Date of laboratory run"
        TEXT LabFacilityName "Accredited Lab Name"
        TEXT RecordedByStaffId FK "Staff who verified lab sheet"
    }

    PatientDryWeightHistory {
        INTEGER DryWeightHistoryId PK "Autoincrement"
        TEXT PatientId FK "References Patients"
        REAL TargetDryWeightKg "CHECK BETWEEN 20.0 AND 250.0"
        TEXT EffectiveFromUtc "Start timestamp"
        TEXT EffectiveToUtc "Closed by trg_ClosePreviousDryWeight"
        INTEGER IsCurrent "1=Current, 0=Historical"
        TEXT PrescribedByDoctorId FK "Doctor StaffId"
        TEXT ClinicalRationale "Medical note"
    }

    PatientVascularAccessHistory {
        INTEGER AccessHistoryId PK "Autoincrement"
        TEXT PatientId FK "References Patients"
        TEXT AccessType "AVF | AVG | CVC_Tunnelled | CVC_Temporary"
        TEXT AnatomicalSite "Left Radial, Right Jugular, etc."
        REAL MaxBloodFlowRateMlMin "CHECK BETWEEN 50.0 AND 600.0"
        TEXT EffectiveFromUtc "Start timestamp"
        TEXT EffectiveToUtc "Closed by trg_ClosePreviousVascularAccess"
        INTEGER IsCurrent "1=Current, 0=Historical"
        TEXT AssessedByStaffId FK "Surgeon / Nephrologist StaffId"
    }

    SyncOutboxQueue {
        INTEGER OutboxSequenceId PK "Autoincrement"
        TEXT EventId UK "Unique Event GUID"
        TEXT AggregateType "Patient | Prescription | Session"
        TEXT AggregateId "Entity ID"
        TEXT OperationType "INSERT | UPDATE"
        TEXT PayloadJson "Serialized JSON"
        TEXT PayloadSha256Hash "Cryptographic integrity hash"
        TEXT SourceNodeId "Clinic Host ID"
        TEXT SyncStatus "Pending | Synced | Failed"
        TEXT CreatedAtUtc "Timestamp"
    }
```

---

## 8. Desktop UI Route Map

Follows the strict Anti-Modal Usability Directive (`UX-NO-MODAL-01`) and Single-File Master Design System (`CSS-ARCH-01`): every clinical workflow uses dedicated full-page routes with smooth state transitions.

```mermaid
flowchart LR
    SHELL["App Shell Frame<br/>(Sidebar, Connected Edge Node Status, Acting Staff Selector)"]
    
    SHELL --> REG["/patients<br/>Patient Registry Search & Directory"]
    SHELL --> NEW["/patients/new<br/>4-Step Registration Wizard"]
    SHELL --> STAFF["/setup<br/>Clinic Staff Roster Management"]
    
    NEW --> S1["Step 1: Identity & Demographics<br/>(14-digit NID Auto-fills DOB, Sex, Governorate)"]
    S1 --> S2["Step 2: Clinical Baseline<br/>(Height & Dry Weight live-compute BMI, Mosteller BSA, Watson TBW)"]
    S2 --> S3["Step 3: Access & Viral Serology<br/>(HBsAg, Anti-HCV, HIV, Anti-HBs live-evaluate Isolation Banner)"]
    S3 --> S4["Step 4: Clinical Review & Confirm<br/>(Atomic submission across all 6 tables)"]
    
    S4 --> PROF["/patients/:id<br/>Comprehensive Patient Master Profile<br/>• Anthropometric indicators<br/>• CDC/KDIGO Infection Control Banner<br/>• 1-Click HL7 FHIR R4 Bundle Export"]
    
    REG --> PROF
```

---

## 9. Overall Multi-Stage Scale Plan

Maps how NephroEdge transitions from the single-PC 19-day hackathon deployment to national-scale institutional operation without rewriting core components.

```mermaid
flowchart TD
    subgraph STAGE_A["Stage A: 19-Day Hackathon Beachhead (Current)"]
        direction TB
        A1["Hardware: 1 In-Clinic PC"]
        A2["Persistence: SQLite LocalDB (WAL mode)"]
        A3["Identity: Acting-Doctor Header in RequestContext"]
        A4["Sync: Transactional Outbox queues events locally"]
        A5["ERP Bridge: Mock / Local ERPNext & Odoo webhooks"]
        A6["Interop: 1-Click HL7 FHIR R4 JSON Export"]
    end

    subgraph STAGE_B["Stage B: Alexandria Pilot Clinics (Months 1-3)"]
        direction TB
        B1["Hardware: 1 Edge Host + 3 Bedside Android Tablets"]
        B2["Persistence: Edge Host SQLite + Automated Nightly Backups"]
        B3["Identity: 4-Digit Staff PIN Login with Session Timeout"]
        B4["ERP Bridge: Live ERPNext dialyzer stock deduction"]
        B5["Interop: Daily printable PDF shift summary sheets"]
    end

    subgraph STAGE_C["Stage C: Multi-Branch Hospital Chains (Months 4-9)"]
        direction TB
        C1["Hardware: Multi-Clinic Edge Hosts connected to Central Cloud"]
        C2["Persistence: Central Dual-Speed PostgreSQL (Dotmim.Sync)"]
        C3["ERP Bridge: Full Odoo ETA E-Invoicing & ZATCA Phase 2 sync"]
        C4["Interop: Bidirectional Hospital HIS / LIS HL7 Connectors"]
        C5["Intelligence: AI CDSS Module 1 (Shadow Prediction Mode)"]
    end

    subgraph STAGE_D["Stage D: Enterprise, UHIA & GCC Scaling (Months 10-18)"]
        direction TB
        D1["Hardware: Cloud Cluster + Direct Dialysis Machine IoT Relays"]
        D2["Persistence: Multi-Region PostgreSQL with Read Replicas"]
        D3["Identity: Enterprise SSO, Smart ID Cards, Biometric Auth"]
        D4["Interop: National Health Authority (UHIA / MoH) Integration"]
        D5["Intelligence: All 3 Scalable CDSS Modules live in production"]
    end

    STAGE_A -->|"Zero-rewrite transition"| STAGE_B
    STAGE_B -->|"Activate Dotmim.Sync"| STAGE_C
    STAGE_C -->|"Activate ML inference loops"| STAGE_D
```

---

## 10. End-to-End Modular Monolith, Open-Source ERP & AI CDSS Reference Topology

High-level topological diagram linking client workstations, edge persistence, modular backend services, open-source ERP systems, and the post-headstart AI CDSS inference pipeline.

```mermaid
flowchart LR
    subgraph EDGE_LAYER["1. Client & Offline Edge Layer (Workstations)"]
        direction TB
        LDB_M[("[M1 DONE] LocalDB (SQLite)<br/>Bedside Tablet Store")]
        LDB_D[("[M1 DONE] LocalDB (SQLite)<br/>Workstation Store")]

        subgraph MOB["Nurse Bedside Tablet (nephroedge-nurse-app.apk)"]
            M_APP["[M4 TARGET] Chairside Interface<br/>(1-Tap Vitals & Session Log)"]
        end

        subgraph DESK["Doctor & Admin Desktop (Doctor_interface/)"]
            D_APP["[M2 ACTIVE] Clinical Workstation<br/>(4-Step NID Registration & Chart)"]
        end

        LDB_M <--> MOB
        LDB_D <--> DESK
    end

    subgraph SYNC_LAYER["2. Two-Way Sync & Outbox Queue"]
        direction TB
        MQ_UP["[M6 TARGET] Upload Outbox Queue<br/>(Dotmim.Sync / SHA-256 Hashes)"]
        MQ_DOWN["[POST-HEADSTART] Download Deltas<br/>(Cloud Deltas)"]
    end

    subgraph MONOLITH_LAYER["3. Modular Monolith (.NET 9 Engine - NephroEdge.B2B.slnx)"]
        direction TB
        subgraph MW["Middleware_Unit (Security & Guardrails)"]
            MW_1["[M1 DONE] Envelope & RequestContext"]
            MW_2["[M4 TARGET] Physiological Validation (MIMIC-IV)"]
            MW_3["[M6 TARGET] Fault Resilience & Polly v8"]
            MW_4["[M7 TARGET] Audit Telemetry & PIN Guard"]
        end

        subgraph SVC["Services_Unit (Core Clinical Domain Services)"]
            S_PAT["[M2 ACTIVE] PatientRegistrationService (NID, BSA, CDC)"]
            S_DOC["[M3 TARGET] DoctorOrdersService (Rx, SCD-2 Dry Weight)"]
            S_SES["[M4 TARGET] NurseSessionService (spKt/V, Shift Board)"]
            S_LNK["[M5 TARGET] CareCoordinationService (ShiftHub SignalR)"]
            S_MED["[M6 TARGET] Medication & Consumables Reconciler"]
            S_QAPI["[M6 TARGET] ValidatorAdminService (GAHAR Quality)"]
        end

        subgraph DAL["Persistence_Unit (Data Access Layer)"]
            PF["[M1 DONE] PersistenceFacade Switchboard"]
            REPOS["[M1 DONE] 9 Atomic Repositories"]
            DRV["[M1 DONE] DbConnectionFactory (SQLite / PostgreSQL)"]
            PF --> REPOS --> DRV
        end

        MW --> SVC --> DAL
    end

    subgraph CENTRAL_STORAGE["4. Central Dual-Speed Storage"]
        PG_LIGHT[("[M4 TARGET] ⚡ Light DB View<br/>Active Shift Session Board")]
        PG_HEAVY[("[M1 DONE] 🏛️ Heavy DB<br/>3NF Longitudinal Store & Catalogs")]
    end

    subgraph ERP_TIER["5. Open-Source ERP & Interoperability Ecosystem"]
        direction TB
        ERPN["[M6 TARGET] ERPNext Healthcare<br/>frappe/health (Consumables Deduction)"]
        ODOO["[M6 TARGET] Odoo Community Edition<br/>odoo/odoo (ETA & ZATCA E-Invoicing)"]
        MEDP["[M6 TARGET] Medplum / HAPI FHIR<br/>medplum/medplum (Headless Server)"]
        BMC["[COMMERCIAL DONE] Corporate Landing & BMC<br/>landing/ (Astro v5 + GSAP)"]
    end

    subgraph AI_CDSS_TIER["6. AI CDSS & Telemetry Engine (Post-Headstart Expansion)"]
        direction TB
        subgraph CDSS_MODULES["The 3 Scalable CDSS Modules"]
            M1["Module 1: Crash & Hospitalization Predictor<br/>(IDH ML & 14-Day Admission Risk)"]
            M2["Module 2: ADE Mitigation & Rx Decision Trees<br/>(DDInter Conflicts & LOINC Drift)"]
            M3["Module 3: Real-Time Session Config Optimizer<br/>(MedGemma Dynamic Qb, Qd & Bath)"]
        end

        LITEDB[("[M1 DONE] LiteDB Document Store<br/>Feature Store & Predictor Registry")]
        IOT["[POST-HEADSTART] Machine Telemetry Relay<br/>(Fresenius & B. Braun RS-232)"]

        CDSS_MODULES --> LITEDB
    end

    MOB --> MQ_UP
    DESK --> MQ_UP
    MQ_UP --> MW
    SVC --> MQ_DOWN
    MQ_DOWN --> MOB
    MQ_DOWN --> DESK
    DRV --> PG_LIGHT
    DRV --> PG_HEAVY
    SVC -->|"Outbox Webhook"| ERPN
    SVC -->|"Outbox Webhook"| ODOO
    SVC -->|"FHIR Bundle Push"| MEDP
    SVC <-->|"gRPC Channel"| CDSS_MODULES
    IOT --> CDSS_MODULES
```

---

## 11. Cross-Reference & Repository Inventory Index

Comprehensive index mapping all ready-made projects, open-source ERPs, research repositories, and local workspace code to their architectural roles:

| Domain / Ready-Made Project | Specific Repo / Package / Directory | Milestone | Architectural Function |
| :--- | :--- | :--- | :--- |
| **Doctor Workstation** | [`Doctor_interface/`](file:///d:/Study/Programming/Projects/Grad_project/Doctor_interface/) | **`[M2 ACTIVE]`** | React 18 + Vite + TS 4-step registration wizard, order sign-off, patient master chart. |
| **Nurse Bedside Prototype** | [`Nurse interface/mobile-prototype/`](file:///d:/Study/Programming/Projects/Grad_project/Nurse%20interface/mobile-prototype/) | **`[M4 TARGET]`** | `nephroedge-nurse-app.apk` 1-tap pre/intra/post vitals, bedside fluid gain checklist. |
| **Nurse Station Dashboard** | [`Nurse interface/telemetry-dashboard/`](file:///d:/Study/Programming/Projects/Grad_project/Nurse%20interface/telemetry-dashboard/) | **`[M4 TARGET]`** | React + Vite real-time matrix chair grid & clinic sync monitor. |
| **Desktop Wrapper & Auto-Updater** | [`tryphotino/photino.NET`](https://github.com/tryphotino/photino.NET) + [`velopack/velopack`](https://github.com/velopack/velopack) | **`[M7 TARGET]`** | Native 20MB Windows desktop runner with 1-click silent background delta updates. |
| **.NET 9 Modular Monolith** | [`backend/NephroEdge.B2B.slnx`](file:///d:/Study/Programming/Projects/Grad_project/backend/NephroEdge.B2B.slnx) | **`[M1 DONE]`** | Core C# engine hosting `Api_Host`, `Services_Unit`, `Middleware_Unit`, `Persistence_Unit`. |
| **3NF Relational Persistence** | [`backend/Persistence_Unit/`](file:///d:/Study/Programming/Projects/Grad_project/backend/Persistence_Unit/) | **`[M1 DONE]`** | SQLite WAL LocalDB, 6 normalized tables, SCD Type-2 triggers, 4 accredited catalogs. |
| **Deterministic Test Harness** | [`backend/Tests_Unit/`](file:///d:/Study/Programming/Projects/Grad_project/backend/Tests_Unit/) | **`[M1 DONE]`** | 6/6 deterministic integration test suites passing in 1,185 ms. |
| **Fault Resilience Engine** | [`Microsoft.Extensions.Resilience`](https://www.nuget.org/packages/Microsoft.Extensions.Resilience) (`Polly v8`) | **`[M6 TARGET]`** | Circuit breakers, timeouts, and fallback for local outbox & external ERP webhooks. |
| **Edge-to-Cloud Sync Engine** | [`Mimetis/Dotmim.Sync`](https://github.com/Mimetis/Dotmim.Sync) | **`[EXPANSION]`** | Bi-directional delta sync between SQLite LocalDB and central PostgreSQL hub. |
| **Medical Standards SDK** | [`FirelyTeam/firely-net-sdk`](https://github.com/FirelyTeam/firely-net-sdk) (`Hl7.Fhir.R4`) | **`[M2 ACTIVE]`** | Generates compliant HL7 FHIR R4 Patient, Observation, and Encounter resources. |
| **Clinical Rules Engine** | [`cqframework/clinical_quality_language`](https://github.com/cqframework/clinical_quality_language) + Firely CQL | **`[M3 TARGET]`** | Executes deterministic KDIGO rules audited by nephrologists (Amendment X compliant). |
| **Physiological Guardrails** | [`MIT-LCP/mimic-code`](https://github.com/MIT-LCP/mimic-code) (MIMIC-IV) | **`[M4 TARGET]`** | IDH hemodynamic drop criteria ($\Delta\text{SBP} \ge 20\text{ mmHg}$) and vital noise rejection. |
| **Synthetic ESRD Test Cohort** | [`synthetichealth/synthea`](https://github.com/synthetichealth/synthea) (ESRD Module) | **`[M6 TARGET]`** | 100-patient synthetic cohort for CI/CD automated validation without privacy risk. |
| **Consumables ERP Bridge** | [`frappe/erpnext`](https://github.com/frappe/erpnext) & [`frappe/health`](https://github.com/frappe/health) | **`[M6 TARGET]`** | Automated dialyzer reuse tracking, bloodlines, acid/bicarb concentrates, and EPO/iron lots. |
| **Hospital Invoicing & Tax Bridge**| [`odoo/odoo`](https://github.com/odoo/odoo) + OCA Localization | **`[M6 TARGET]`** | Patient billing + mandatory Egyptian ETA E-Invoicing & Saudi ZATCA Phase 2 E-Invoicing. |
| **Headless FHIR Repository** | [`medplum/medplum`](https://github.com/medplum/medplum) / [`hapifhir/hapi-fhir`](https://github.com/hapifhir/hapi-fhir) | **`[M6 TARGET]`** | Headless FHIR R4 server demonstrating instant clinical data portability for clinics. |
| **Hardware Serial Relay** | [`backend/scripts/telemetry-relay.cjs`](file:///d:/Study/Programming/Projects/Grad_project/backend/scripts/telemetry-relay.cjs) | **`[EXPANSION]`** | RS-232 / TCP serial data stream from Fresenius 4008/5008 & B. Braun Dialog+ machines. |
| **Corporate Landing & BMC** | [`landing/`](file:///d:/Study/Programming/Projects/Grad_project/landing/) | **`[COMMERCIAL]`**| Astro v5 + GSAP corporate landing page with `business-model-canvas.html` ROI proof. |
| **Architectural Decision Record** | [`knowledge-base/docs/architecture/BACKEND_DESIGN_LOG.md`](file:///d:/Study/Programming/Projects/Grad_project/knowledge-base/docs/architecture/BACKEND_DESIGN_LOG.md) | **`[ADR-004/005]`** | Formal architecture record of 10 Engineering Amendments & Headstart Milestone System. |
| **Headstart 19-Day Build Plan** | [`knowledge-base/docs/project_management/HACKATHON_19_DAY_PLAN.md`](file:///d:/Study/Programming/Projects/Grad_project/knowledge-base/docs/project_management/HACKATHON_19_DAY_PLAN.md) | **`[SOURCE PLAN]`** | Phased execution roadmap, controller class diagrams, and delivery gates. |
