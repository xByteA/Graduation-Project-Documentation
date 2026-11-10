# NephroEdge Desktop — 19-Day Headstart Period Build Plan (Source of Truth)

> **One sentence:** In the 19-day **Headstart Period** we ship a dependable digitization core: the **Doctor desktop + Admin web app** register patients, write orders, run nurse sessions, reconcile clinic inventory with open-source ERPs (ERPNext/Odoo), and talk to each other in real time. It is built on trusted medical standards (Firely FHIR, MIT MIMIC-IV, Synthea) so clinicians and clinic owners believe the data on day one.  
> **Headstart Period Invariant:** Any code written during this 19-day sprint remains permanently in the project as the clean-architecture foundation for the Graduation Project.

| Scope | Details |
| :--- | :--- |
| **Build Now (Headstart)** | Patient Registration ✅ · Doctor Orders · Nurse Session Controller · Doctor ↔ Nurse Live Link · ERP Billing/Consumables Outbox · FHIR R4 Export |
| **Deliberately Later** | Login / sign-up / RBAC (minimal PIN in M7) · Risk prediction & CDSS (the 3 smart modules) · Dialysis-machine hardware telemetry · Cloud PostgreSQL sync |
| **Status Today** | **Milestone 1 Complete ✅ (6/6 Integration Tests Passed) · Milestone 2 Active 🔥 (Doctor Desktop & Registration Wizard)** |

---

## 1. Scope Gate — What is IN vs. What WAITS

```mermaid
flowchart LR
    subgraph IN["IN: Headstart Period Core (Digitization & ERP Bridges)"]
        R["[M2 Active] Patient Registration<br/>(NID Parser, 3NF Store, FHIR R4)"]
        D["[M3 Target] Doctor Controller<br/>(Orders, Dry Weight, Access, Labs)"]
        N["[M4 Target] Nurse Controller<br/>(Shift Board, Session Vitals, spKt/V)"]
        E["[M6 Target] Open-Source ERP Bridge<br/>(ERPNext & Odoo Consumables/Invoicing)"]
        I["[M5 Target] Doctor ↔ Nurse Live Link<br/>(SignalR ShiftHub Directives + Ack)"]
        F["[M2/M6] FHIR Export + Reports<br/>(Firely SDK, GAHAR Shift Sheets)"]
    end

    subgraph LATER["WAITS: Post-Headstart Scaling (Graduation Project Horizon)"]
        A["Full Authentication & RBAC<br/>(OAuth2 / Keycloak)"]
        C["AI CDSS: The 3 Scalable Modules<br/>(Risk Predictor, ADE, Session Config)"]
        M["Dialysis Machine Hardware Telemetry<br/>(RS-232 / TCP Relay)"]
        S["Cloud PostgreSQL Two-Way Sync<br/>(Dotmim.Sync Multi-Branch)"]
    end

    R --> D --> N --> E --> I --> F
    F -.->|"clean data unblocks"| C
    E -.->|"financial proof unblocks"| S
    I -.->|"workflow unblocks"| M
```

---

## 2. The Big Picture: Headstart Period Architecture & Milestone System

```mermaid
flowchart LR
    subgraph L1["1. Client & Offline Edge Tier (Workstations)"]
        direction TB
        UI1["[M2 ACTIVE] Doctor Desktop<br/>Doctor_interface/<br/>(React 18 + Vite Native Shell)"]
        UI2["[M2 ACTIVE] Admin Web App<br/>(Same React build on Clinic LAN :5000)"]
        UIM["[M4 TARGET] Nurse Bedside Tablet<br/>nephroedge-nurse-app.apk<br/>(1-Tap Pre/Intra/Post Vitals)"]
        WRAP["[M7 TARGET] Desktop Packaging<br/>Photino.NET + Velopack (~20MB .exe)"]
        UI1 --- WRAP
    end

    subgraph L2["2. Edge Host & Monolith Engine (.NET 9 on Clinic PC)"]
        direction TB
        CTRL["[M2 ACTIVE] Clinical Controllers<br/>(Api_Host / ASP.NET Core)"]
        SVC["[M2 ACTIVE] Domain Services<br/>(Services_Unit)"]
        MW["[M1 DONE] Contracts & Envelope<br/>(Middleware_Unit Contracts)"]
        HUB["[M5 TARGET] SignalR ShiftHub<br/>(Doctor ↔ Nurse Live Socket)"]
        RES["[M6 TARGET] Fault Resilience<br/>(Polly v8 Circuit Breakers)"]
        CTRL --> SVC
        SVC --> MW
        SVC --> HUB
        SVC --- RES
    end

    subgraph L3["3. Edge Storage Tier (Dual-Speed Offline-First)"]
        direction TB
        SQL[("[M1 DONE] SQLite LocalDB<br/>3NF Tables + SCD Triggers + Views")]
        LGT[("[M4 TARGET] ⚡ Light DB View<br/>vw_ActiveShiftBoard (0ms Latency)")]
        OUT[("[M6 TARGET] Sync Outbox Queue<br/>HLC + SHA-256 Hashes")]
        NOSQL[("[M1 DONE] LiteDB NoSQL<br/>FHIR Bundles + Rule Catalogs")]
        SQL -.-> LGT
    end

    subgraph L4["4. Verified Research Repos & Clinical Standards (Amendment X)"]
        direction TB
        FHIR["[M2 ACTIVE] HL7 FHIR R4 SDK<br/>(FirelyTeam/firely-net-sdk)"]
        VAL["[M1 DONE] FluentValidation<br/>(FluentValidation/FluentValidation)"]
        MIMIC["[M4 TARGET] MIT MIMIC-IV Rules<br/>(IDH criteria ΔSBP ≥ 20 mmHg)"]
        CQL["[M3 TARGET] HL7 CQL Engine<br/>(FirelyTeam/firely-cql-sdk)"]
        FORM["[M1 DONE] Peer-Reviewed Math<br/>(Mosteller, Watson, Daugirdas)"]
    end

    subgraph L5["5. Open-Source ERP & External Billing Bridges"]
        direction TB
        ERPN["[M6 TARGET] ERPNext Healthcare<br/>(Consumables & Dialyzer Stock Sync)"]
        ODOO["[M6 TARGET] Odoo Community Edition<br/>(ETA & ZATCA E-Invoicing Bridge)"]
        MEDP["[M6 TARGET] Medplum / HAPI FHIR<br/>(Headless Clinical Repository)"]
    end

    subgraph L6["6. Post-Headstart Expansion (Graduation Project Enterprise)"]
        direction TB
        CLOUD[("[POST-HEADSTART] Central PostgreSQL<br/>(Dotmim.Sync Multi-Branch)")]
        AI["[POST-HEADSTART] AI CDSS<br/>(The 3 Scalable Modules)"]
    end

    UI1 -->|"HTTP JSON (localhost)"| CTRL
    UI2 -->|"HTTP JSON (LAN :5000)"| CTRL
    UIM -->|"LAN Wi-Fi (:5000)"| CTRL
    SVC --> SQL
    SVC --> OUT
    SVC --> NOSQL
    SVC --- FHIR
    SVC --- VAL
    SVC --- MIMIC
    SVC --- CQL
    SVC --- FORM
    OUT -->|"webhook payload"| ERPN
    OUT -->|"webhook payload"| ODOO
    FHIR -.->|"export bundle"| MEDP
    OUT -.->|"future cloud sync"| CLOUD
    SQL -.->|"future ML feature store"| AI
```

---

## 3. Medical Trust Stack & Open-Source ERP Integration Reference

| Category | Real System / Repo | Milestone | Scientific / Regulatory Backing | NephroEdge Role | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Interoperability** | **HL7 FHIR R4** (`FirelyTeam/firely-net-sdk`) | **`[M2 ACTIVE]`** | HL7 International Standard | Standard FHIR `Patient` & `Observation` bundle generation for hospital EMRs | ✅ Integrated |
| **Headless EMR Repo** | **Medplum / HAPI FHIR** (`medplum/medplum`) | **`[M6 TARGET]`** | Open-source FHIR Server / Backing Store | Target cloud EMR repository to demo instant data portability | ⏳ Validated |
| **Input Validation** | **FluentValidation** (`FluentValidation/FluentValidation`) | **`[M1 DONE]`** | Industry standard .NET validation library | Strongly typed clinical & format guardrails | ✅ Integrated |
| **Standard Catalogs** | **ICD-10-CM, LOINC, RxNorm, SNOMED-CT** | **`[M1 DONE]`** | CMS, Regenstrief, NLM, SNOMED Int. | Normalized codes in base tables; zero free-text medical diagnosis | ✅ Seeded |
| **Dialysis Adequacy** | **Daugirdas 2nd-gen spKt/V** + KDOQI Guidelines | **`[M4 TARGET]`** | Daugirdas JT, *J Am Soc Nephrol* 1993;4(5):1205-13 | Mathematical calculation of dialysis dose from pre/post BUN and UF volume | ⏳ Phase 3 |
| **Physio Guardrails** | **MIT MIMIC-IV Database** (`MIT-LCP/mimic-code`) | **`[M4 TARGET]`** | MIT PhysioNet / *Sci Data* 2023 | Blood pressure artifact filtering and IDH definitions ($\Delta\text{SBP} \ge 20$) | ⏳ Phase 3 |
| **Clinical Rules Engine** | **HL7 CQL** (`cqframework/clinical_quality_language`) | **`[M3 TARGET]`** | HL7 / CDC / CMS Standard | Shareable clinical logic executable via `FirelyTeam/firely-cql-sdk` | ⏳ Phase 2 |
| **Synthetic Test Cohort** | **Synthea ESRD Module** (`synthetichealth/synthea`) | **`[M6 TARGET]`** | Walonoski et al., *JAMIA* 2018 | Realistic 100-patient synthetic ESRD cohort for testing without privacy issues | ⏳ Phase 5 |
| **Open-Source ERP (Inventory)** | **ERPNext Healthcare** (`frappe/health`) | **`[M6 TARGET]`** | Open-source enterprise ERP | Consumables deduction (dialyzers, bloodlines, bicarb, EPO/iron ampoules) | ⏳ Phase 5 |
| **Open-Source ERP (Billing)** | **Odoo Community** (`odoo/odoo` + OCA) | **`[M6 TARGET]`** | Most popular Egyptian hospital ERP | Automatic invoice generation with ETA E-Invoicing & ZATCA Phase 2 compliance | ⏳ Phase 5 |
| **Edge-Cloud DB Sync** | **`Dotmim.Sync`** (`Mimetis/Dotmim.Sync`) | **`[EXPANSION]`** | Open-source .NET Sync Engine | Multi-master delta sync between SQLite LocalDB and central PostgreSQL | 🚀 Grad Project |
| **Resilience & Faults** | **`Polly v8`** (`Microsoft.Extensions.Resilience`) | **`[M6 TARGET]`** | Microsoft official resilience suite | Circuit breakers, timeouts, and fallback for local outbox & gRPC channels | ⏳ Phase 5 |
| **Desktop Wrapper** | **`Photino.NET`** (`tryphotino/photino.NET`) + **`Velopack`** | **`[M7 TARGET]`** | Cross-platform WebView2 wrapper | Native 20MB Windows desktop runner with 1-click silent background updates | ⏳ Phase 6 |

---

## 4. GAHAR & UHIA Egyptian Market Compliance Mapping

| GAHAR Accreditation Standard | Clinical & Technical Mandate | NephroEdge MVP Implementation |
| :--- | :--- | :--- |
| **IPSG.1 (Patient Identification)** | Prevent wrong-patient treatment errors via $\ge 2$ independent identifiers. | Dual check: Unique Clinic `MRN` + Verified 14-digit `Egyptian National ID`. |
| **IPC.3 (Hemodialysis Infection Control)** | Separate seropositive patients to prevent cross-contamination. | CDC/KDIGO `InfectionControlPolicy` automatically sets `IsolationRequired = 1` for HBsAg-positive patients and flags dedicated machine requirement. |
| **MMU.4 (High-Alert Medications)** | Safeguards for medications with high risk of adverse outcomes. | `RxNormMedicationCatalog` flags `HighAlertFlag = 1` on Heparin, Citrate, and IV Calcium with mandatory dosage checks. |
| **QAPI.1 (Clinical Quality Monitoring)** | Continuous tracking of hemodialysis treatment adequacy and outcomes. | Automated Daugirdas 2nd-gen `spKt/V`, URR %, IDH incidence, and % AVF vs. CVC vascular access tracking. |

---

## 4. GAHAR & UHIA Egyptian Market Compliance Mapping

| GAHAR Accreditation Standard | Clinical & Technical Mandate | NephroEdge MVP Implementation |
| :--- | :--- | :--- |
| **IPSG.1 (Patient Identification)** | Prevent wrong-patient treatment errors via $\ge 2$ independent identifiers. | Dual check: Unique Clinic `MRN` + Verified 14-digit `Egyptian National ID`. |
| **IPC.3 (Hemodialysis Infection Control)** | Separate seropositive patients to prevent cross-contamination. | CDC/KDIGO `InfectionControlPolicy` automatically sets `IsolationRequired = 1` for HBsAg-positive patients and flags dedicated machine requirement. |
| **MMU.4 (High-Alert Medications)** | Safeguards for medications with high risk of adverse outcomes. | `RxNormMedicationCatalog` flags `HighAlertFlag = 1` on Heparin, Citrate, and IV Calcium with mandatory dosage checks. |
| **QAPI.1 (Clinical Quality Monitoring)** | Continuous tracking of hemodialysis treatment adequacy and outcomes. | Automated Daugirdas 2nd-gen `spKt/V`, URR %, IDH incidence, and % AVF vs. CVC vascular access tracking. |
