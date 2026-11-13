# NephroEdge Out-of-Scope Engineering Backlog

> **Purpose:** Actionable checklist of features deferred from the Active Shift Prototype phase. No heavy prose—just target unit, classes/tables, and acceptance criteria so engineers can build immediately when unblocked.
> **Master Docs Hub:** [xByteA/Graduation-Project-Documentation](https://github.com/xByteA/Graduation-Project-Documentation)

---

## 1. Deferred to Post-Prototype (Immediate Next Wave)

### 1.1 Patient Registration & NID Intake (`M2-REG`)
- **Why Deferred:** Prototype uses the pre-seeded Mendeley clinical cohort (`12,469` validated sessions) to test active shift operations immediately.
- **Target Repo & Unit:** `Graduation-Project-Backend` (`Services_Unit/PatientService.cs`) + `Graduation-Project-Desktop` (`Doctor_interface/`).
- **Implementation Tasks:**
  - [ ] Implement `IPatientService.RegisterPatientAsync` calling `PatientRepository.CreateAsync`, `DryWeightHistoryRepository.AppendAsync`, and `VascularAccessRepository.AppendAsync` inside a single SQLite/Postgres transaction.
  - [ ] Add 14-digit Egyptian National ID parser (century, DOB, governorate code, gender digit, Luhn/checksum validation).
  - [ ] Add Mosteller BSA ($\sqrt{\text{H}\times\text{W}/3600}$) and Watson TBW calculators (cited from accredited KDOQI formulas).
  - [ ] Wire CDC MMWR viral hepatitis (`HBsAg = 'POS'` $\rightarrow$ `RequiresIsolationRoom = 1`) mandatory room check.

### 1.2 Staff Authentication, PIN Login & RBAC Verification (`M2-AUTH`)
- **Why Deferred:** Prototype runs in trusted local clinic workstation/troubleshooter mode on seeded test data.
- **Target Repo & Unit:** `Graduation-Project-Backend` (`Middleware_Unit/Pipeline/` & `Services_Unit/IdentityService.cs`).
- **Implementation Tasks:**
  - [ ] Implement `AuthenticationMiddleware`: validate offline-verifiable HMAC-SHA256 JWT or 6-digit staff PIN against `StaffMembers.PasswordHash`.
  - [ ] Implement `RbacAuthorizationMiddleware`: enforce role matrix (`DOCTOR`, `NURSE`, `ADMIN`, `VALIDATOR`) per endpoint/command.
  - [ ] Implement `IdentityService.AuthenticateStaffAsync`: issue scoped `RequestContext` token with `StaffId` and `StaffRole`.
  - [ ] Add unit tests in `Tests_Unit` for expired tokens, role violations (`NURSE` attempting `SignPrescriptionAsync`), and inactive staff (`IsActive = 0`).

### 1.3 Desktop Direct In-Process C# Binding (`M6-DESKTOP-DIRECT`) — DONE (`NephroEdge.Desktop`)
- **Status (Resolved 2026-11-13, `ADR-007`/`ADR-008`):** Completed in `NephroEdge.Desktop` (Avalonia `.NET 9`); only legacy web prototypes (`Doctor_interface/` / `Nurse interface/`) remain outside direct C# DI.
- **Target Repo & Unit:** `Graduation-Project-Desktop` + `Graduation-Project-Backend`.
- **Implementation Tasks:**
  - [x] Reference `Services_Unit` and `Persistence_Unit` `.csproj` directly inside `NephroEdge.Desktop` (`ClinicWorkspaceBootstrap` hosts `AddNephroEdgeBackend`; `Middleware_Unit` auth/RBAC stays deferred under `1.2 M2-AUTH`).
  - [x] Invoke `Services_Unit` (`Core`, `Analytics`, `DecisionSupport`, `RiskPrediction`) and atomic `Persistence_Unit` repository interfaces directly via Scoped `IServiceScopeFactory` DI (zero HTTP hop, superseding `PersistenceFacade` in Desktop).
  - [x] Keep `:5050` (`LocalSyncHttpHost`) strictly for Bedside Mobile tablet sync (`Graduation-Project-Mobile`) and legacy prototypes, and reserve HTTP/gRPC endpoints for Heavy AI (`Graduation-Project-AI`).

---

## 2. Deferred to Post-Headstart Scaling (Months 2–9)

### 2.1 Heavy AI CDSS Service (`Graduation-Project-AI`)
- **Why Deferred:** Heavy ML inference requires external API/GPU compute (`Graduation-Project-AI`), whereas the prototype uses deterministic local controller checks (MIT MIMIC-IV IDH threshold $\Delta\text{SBP} \ge 20\text{ mmHg}$) and Mendeley ground-truth tags.
- **Target Repo & Unit:** `xByteA/Graduation-Project-AI` + `Services_Unit/AiCdssService.cs` (**MUST be Scoped/Transient, NEVER Singleton per Amendment XI**).
- **Implementation Tasks:**
  - [ ] **Module 1 (Risk & Crash Predictor):** Train/serve XGBoost / MedGemma model on the 12,469-session Mendeley dataset (`D_Hipotension`) + lab trends to predict Intra-Session IDH, bi-weekly hospital admission risk, and electrolyte drift (Hyperkalemia, Hyponatremia, Metabolic Acidosis).
  - [ ] **Module 2 (ADE & Prescription Support):** Integrate NLM RxNav + DDInter 2.0 graph database to flag nephrotoxic drug pairs and dialysate-medication conflicts.
  - [ ] **Module 3 (Session Config Optimizer):** Recommend optimal $Q_b$, $Q_d$, bath temperature ($35.5\text{–}36.5^\circ\text{C}$), and conductivity per patient hemodynamic profile.
  - [ ] **AutoML & Validator Loop:** Log every AI inference vs. physician override in LiteDB (`cdss_inference_ledger`) and SQL (`ValidatorAuditEvents`).

### 2.2 Open-Source ERP & E-Invoicing Bridges (`M5-ERP`)
- **Target Repo & Unit:** `Graduation-Project-Backend` (`Services_Unit/SyncOrchestrationService.cs`).
- **Implementation Tasks:**
  - [ ] **ERPNext Healthcare Webhook:** Drain `SyncOutboxQueue` (`SESSION_CLOSE`) to deduct dialyzer (`D_Dializador`), bloodlines, acid/bicarb concentrate (`D_Bano`), and heparin/EPO stock.
  - [ ] **Odoo Community Edition Webhook:** Push closed session consumables + procedure codes to generate patient/insurer invoice and submit Egyptian ETA / Saudi ZATCA Phase 2 e-invoice JSON/XML.

### 2.3 Cloud Multi-Branch Sync & Hardware RS-232 Relay (`SCALE-INFRA`)
- **Target Repo & Unit:** `Graduation-Project-Backend` (`Persistence_Unit/Drivers/PostgresServerDriver.cs`).
- **Implementation Tasks:**
  - [ ] Wire `Dotmim.Sync` bidirectional delta sync between clinic edge SQLite (`Light/Local DB`) and central PostgreSQL (`Heavy DB`) using Hybrid Logical Clocks (`HlcTimestamp`) + SHA-256 payload verification.
  - [ ] Build RS-232 / HL7 IEEE 11073 serial listener for Fresenius 4008S/5008S and B. Braun Dialog+ machines to auto-populate `POST /api/v1/sessions/{id}/telemetry`.

### 2.4 Unit-Wide Cohort & Water Room Surveillance (`M2-SURVEILLANCE`)
- **Why Deferred:** Headstart prototype prioritizes individual patient active shift workflows, deterministic decision trees, and doctor orders over spatial-temporal clinic sensor clustering.
- **Target Repo & Unit:** `Graduation-Project-Backend` (`Services_Unit/Surveillance/CohortWaterAndTubingSurveillancePlugin.cs`).
- **Implementation Tasks:**
  - [ ] Implement spatial-temporal clustering algorithm across active chairs on `vw_ActiveShiftBoard`.
  - [ ] Detect unit-wide blood pressure spikes or sudden hemolysis signatures indicating dialysate water contamination (chloramine / endotoxin thresholds).
  - [ ] Broadcast unit-wide emergency alert to nurse and doctor dashboards.
