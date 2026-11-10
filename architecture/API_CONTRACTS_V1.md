# NephroEdge v1 API Contracts (Headstart Prototype)

> **Scope:** Simple, list-based v1 API reference covering only:
> 1. **Mobile Bedside Syncing** (`Graduation-Project-Mobile` $\leftrightarrow$ `Graduation-Project-Backend`)
> 2. **Heavy AI Integration Contract** (`Graduation-Project-Backend` $\leftrightarrow$ `Graduation-Project-AI` vs. Local Controller Split)
> 3. **Essential Desktop Base & Troubleshooter Endpoints** (`Graduation-Project-Desktop` — *temporary for Headstart; Desktop moves to direct in-process C# calls post-Headstart*)
>
> **Base URL (Local Clinic Host):** `http://127.0.0.1:5050`
> **Auth Policy (Prototype Phase):** Auth/Registration deferred per `OUT_OF_SCOPE_BACKLOG.md`. Pass optional header `X-Device-Id: NURSE-TAB-01` for audit tracing.
> **Master Docs Hub:** [xByteA/Graduation-Project-Documentation](https://github.com/xByteA/Graduation-Project-Documentation)

---

## 1. Mobile Bedside Sync Contract (`Graduation-Project-Mobile`)

Used by the Nurse Bedside Tablet over clinic Wi-Fi/LAN to pull the active shift and push 1-tap vitals, incidents, and offline outbox batches.

* **`GET /api/v1/shift/active`**
  * **Purpose:** Returns the zero-latency Active Shift board (`vw_ActiveShiftSessionBoard`) with pre-joined patient demographics, target dry weight, IDWG fluid gain, and latest vitals.
  * **Query Params:** `limit` (optional, default `50`), `status` (optional: `IN_PROGRESS`, `PRE_CHECK`, `COMPLETED`).
  * **Response (`200 OK`):**
    * `shiftCount`: integer
    * `sessions[]`: list of `{ sessionId, patientId, mrn, patientFullName, gender, sessionStatus, machineId, preDialysisWeightKg, currentTargetDryWeightKg, interdialyticWeightGainKg, preSystolicBp, preDiastolicBp, latestSystolicBp, latestDiastolicBp, latestHeartRateBpm, latestVenousPressureMmHg, latestArterialPressureMmHg, latestTmpMmHg, latestFluidRemovedMl, latestTelemetryTimestampUtc }`

* **`POST /api/v1/sessions/{sessionId}/telemetry`**
  * **Purpose:** Appends a time-series hemodynamic & machine reading (`IntradialyticTelemetry`) and runs the **Local Device Controller Check** (deterministic MIT MIMIC-IV IDH check: $\text{SBP} < 90\text{ mmHg}$ or $\Delta\text{SBP} \ge 20\text{ mmHg}$ drop from `preSystolicBp`).
  * **Request Body (JSON):**
    * `recordedAtUtc`: ISO-8601 string
    * `systolicBp`: int (`40..300`)
    * `diastolicBp`: int (`20..200`)
    * `heartRateBpm`: int (`25..260`)
    * `bloodFlowRateMlMin`: double (`0..600`, $Q_b$)
    * `dialysateFlowRateMlMin`: double (`0..1200`, $Q_d$)
    * `ultrafiltrationRateMlHr`: double (`0..4000`)
    * `totalFluidRemovedMl`: double (`>= 0`)
    * `arterialPressureMmHg`: double (`-400..50`)
    * `venousPressureMmHg`: double (`-50..500`)
    * `transmembranePressureMmHg`: double (`-100..600`)
    * `dialysateTemperatureCelsius`: double (`34.0..39.0`)
    * `dialysateConductivityMsCm`: double (`10.0..18.0`)
  * **Response (`201 Created`):**
    * `telemetryId`: string
    * `localControllerAlert`: `{ isIdhDetected: bool, sbpDropMmHg: int, ruleCitation: "MIT MIMIC-IV / KDOQI (SBP < 90 or Drop >= 20 mmHg)", recommendedAction: string }`

* **`POST /api/v1/sessions/{sessionId}/incidents`**
  * **Purpose:** Logs an acute bedside clinical incident (`ClinicalIncidents`) and atomic nursing interventions (`IncidentInterventions`) + symptoms (`IncidentSymptoms`).
  * **Request Body (JSON):**
    * `reportedByStaffId`: string (e.g. `"STAFF-NURSE-01"`)
    * `incidentType`: `"IDH" | "CRAMP" | "CLOT" | "ACCESS_BLEED" | "PYROGENIC" | "AIR_EMBOLISM" | "OTHER"`
    * `severityLevel`: `"LOW" | "MODERATE" | "HIGH" | "CRITICAL"`
    * `clinicalNotes`: string
    * `symptomSnomedCodes[]`: string array (e.g. `["45007003"]` for Hypotension)
    * `interventions[]`: array of `{ actionCode, actionDescription, sequenceOrder }` (e.g. `STOP_UF`, `TRENDELENBURG`, `SALINE_BOLUS_100ML`)
  * **Response (`201 Created`):**
    * `incidentId`: string
    * `recordedAtUtc`: string

* **`POST /api/v1/sync/outbox-batch`**
  * **Purpose:** Pushes queued offline tablet mutations (`SyncOutboxQueue`) when Wi-Fi reconnects, verifying `PayloadSha256` and `HlcTimestamp`.
  * **Request Body (JSON):**
    * `deviceId`: string
    * `items[]`: array of `{ outboxId, hlcTimestamp, aggregateType, aggregateId, operationType, payloadJson, payloadSha256 }`
  * **Response (`200 OK`):**
    * `acceptedCount`: int
    * `rejectedCount`: int
    * `results[]`: array of `{ outboxId, status: "SYNCED" | "HASH_MISMATCH" | "ERROR", message }`

---

## 2. Heavy AI Module Integration Contract (`Graduation-Project-AI`)

> **Architectural Split (Amendment XII):**
> * **Local Device Controller Split (In-Process inside Backend/Edge):** Fast, deterministic safety guardrails that NEVER require internet/API connectivity (physiological `CHECK` bounds, MIT MIMIC-IV $\Delta\text{SBP} \ge 20\text{ mmHg}$ drop detection, Daugirdas $spKt/V$ math).
> * **Heavy AI Service (`Graduation-Project-AI` via API):** Compute-heavy ML/LLM inference (MedGemma, XGBoost/LightGBM on Mendeley 24-feature vectors, DDInter graph traversal, AutoML evaluation). Instantiated via **Scoped** HTTP/RPC clients (never Singleton per Amendment XI).

* **`POST /api/v1/ai/idh-predict` (Module 1: Risk & Complication Predictor)**
  * **Direction:** `Graduation-Project-Backend` $\rightarrow$ `Graduation-Project-AI`
  * **Request Body (JSON — Mendeley 24-Feature Compatible):**
    * `sessionId`: string
    * `patientId`: string
    * `ageYears`: int (`D_Edad`)
    * `sexCode`: `"M" | "F"` (`D_Sexo`)
    * `targetDryWeightKg`: double (`D_PesoSeco`)
    * `preDialysisWeightKg`: double (`D_PesoPre`)
    * `interdialyticWeightGainKg`: double (`D_Ganancia`)
    * `targetUltrafiltrationMl`: double (`D_UF * 1000`)
    * `bloodFlowRateMlMin`: double (`D_FlujoSangre`)
    * `dialysateFlowRateMlMin`: double (`D_FlujoBano`)
    * `dialysateTempCelsius`: double (`D_TemperaturaBano`)
    * `dialysateConductivityMsCm`: double (`D_ConductividadBano`)
    * `systolicBp`: int (`D_TAS`)
    * `diastolicBp`: int (`D_TAD`)
    * `heartRateBpm`: int (`D_Pulso`)
    * `arterialPressureMmHg`: double (`D_PresionArterial`)
    * `venousPressureMmHg`: double (`D_PresionVenosa`)
    * `transmembranePressureMmHg`: double (`D_PTM`)
  * **Response (`200 OK`):**
    * `inferenceId`: string (stored in LiteDB `cdss_inference_ledger`)
    * `modelId`: string (e.g. `"MOD-IDH-MENDELEY-V1"`)
    * `idhProbabilityScore`: double (`0.0 .. 1.0`)
    * `riskBand`: `"LOW" | "MODERATE" | "HIGH" | "CRITICAL"`
    * `admissionRisk30DayScore`: double (`0.0 .. 1.0`)
    * `topContributingFeatures[]`: array of `{ featureName, shapWeight, clinicalValue }`

* **`POST /api/v1/ai/ade-check` (Module 2: ADE & Prescription Decision Support)**
  * **Direction:** `Graduation-Project-Backend` $\rightarrow$ `Graduation-Project-AI`
  * **Request Body (JSON):**
    * `patientId`: string
    * `candidateRxNormCodes[]`: string array (e.g. `["10582", "5224"]`)
    * `activeMedicationPoolRxNorms[]`: string array (from LiteDB `patient_medication_pools`)
    * `latestLabs[]`: array of `{ loincCode, numericValue, unit }` (e.g. Potassium `2823-3`, Hemoglobin `718-7`)
  * **Response (`200 OK`):**
    * `hasCriticalConflict`: bool
    * `interactions[]`: array of `{ drugARxNorm, drugBRxNorm, severity, ddInterCitation, clinicalExplanation }`
    * `labContraindications[]`: array of `{ loincCode, rxNormCode, guidelineCitation, warningMessage }`

* **`POST /api/v1/ai/session-config-optimize` (Module 3: Session Config Optimizer)**
  * **Direction:** `Graduation-Project-Backend` $\rightarrow$ `Graduation-Project-AI`
  * **Request Body (JSON):**
    * `patientId`: string
    * `preWeightKg`: double
    * `dryWeightKg`: double
    * `preSystolicBp`: int
    * `preDiastolicBp`: int
    * `historicalIdhRate`: double
  * **Response (`200 OK`):**
    * `recommendedQbMlMin`: double
    * `recommendedQdMlMin`: double
    * `recommendedBathTempCelsius`: double
    * `recommendedConductivityMsCm`: double
    * `recommendedMaxUfRateMlKgHr`: double
    * `citation`: string

* **`GET /api/v1/ai/models/active`**
  * **Direction:** `Graduation-Project-Backend` $\leftrightarrow$ `Graduation-Project-AI`
  * **Purpose:** Lists active predictor models in `predictor_models` (`LiteDB`) with validation metrics (ROC-AUC, sensitivity, override rate).

---

## 3. Essential Desktop Base & Troubleshooter Endpoints (`Graduation-Project-Desktop`)

> **Important Lifecycle Note:** These endpoints power the Desktop Active Shift UI and the Localhost System Troubleshooter during the Headstart Period. Post-Headstart, Desktop transitions to **direct programmatic C# calls** (`Services_Unit` / `Persistence_Unit` in-process).

* **`GET /` (Interactive Localhost System Troubleshooter & Active Shift Dashboard)**
  * **Purpose:** Serves the browser/Photino troubleshooter UI at `http://127.0.0.1:5050` to battle-test the Mendeley dataset, run all 7 backend test suites interactively, inspect active shift beds, and fire test telemetry/incidents.

* **`GET /api/v1/troubleshooter/status`**
  * **Purpose:** Returns SQLite WAL health, table row counts (`Patients`, `DialysisSessions`, `IntradialyticTelemetry`, `ClinicalIncidents`), LiteDB document counts, and Mendeley dataset load statistics.

* **`POST /api/v1/troubleshooter/seed-mendeley`**
  * **Purpose:** Streams real clinical hemodialysis sessions from `Tests_Unit/Test_Data/7kmtsmsgfw-1/dataset_11.csv.zip` into the 3NF SQLite database, opening an active shift (`IN_PROGRESS`) plus historical completed sessions (`COMPLETED`), and returns ingestion diagnostics (rows parsed, rows inserted, physiological `CHECK` outliers clamped/rejected, ground-truth IDH incidents created, elapsed ms).
  * **Request Body (JSON):** `{ "sampleSize": 250, "activeShiftBeds": 12 }`

* **`POST /api/v1/troubleshooter/run-suites`**
  * **Purpose:** Executes all 7 deterministic verification suites live against the backend and returns pass/fail assertions + latency per suite.

* **`GET /api/v1/patients/{patientId}/summary`**
  * **Purpose:** Returns `vw_PatientCurrentClinicalState` + active `DialysisPrescription` + recent `DialysisSessions` for the Doctor/Nurse desktop modal.

* **`GET /api/v1/patients/{patientId}/labs/trends`**
  * **Purpose:** Returns `vw_CrossPeriodLabComparison` (rolling 30-day vs. 90-day LOINC lab delta) for desktop chart rendering.

* **`POST /api/v1/prescriptions/sign`**
  * **Purpose:** Doctor signs/updates a `DialysisPrescription` and triggers SCD Type-2 automatic history closure on `PatientDryWeightHistory` if `TargetDryWeightKg` changed.
