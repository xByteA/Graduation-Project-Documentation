# NephroEdge: Self-Evolving Clinical Decision Support System (CDSS)
## Architecture, Data Flow, Syncing & Cloud Infrastructure Specification

> **Architectural Level Diagram File:**  
> • Primary Location: `D:\Study\Interview Tips\Sync study sheet\Projects\Hospital system\Hospital_CDSS_Architecture.drawio`  
> • Workspace Mirror: `d:\Study\Programming\Projects\Grad_project_landing\docs\architecture\Hospital_CDSS_Architecture.drawio`  
> • Generated From: `Backlog v0.9.canvas` (Obsidian Canvas)  
> • Compliance: Microsoft Well-Architected Framework (WAF 2026), HL7 / FHIR R4, HIPAA Safe Harbor

---

## 1. System Topology & Tier Breakdown

```
+-----------------------------------------------------------------------------------------------------------------------------------------+
|                                    TIER 1: PRESENTATION & CLIENT EDGE (Bedside Handheld, Web & Workstation)                             |
|  [Nurse Mobile (Offline SQLite)]        [Doctor & Supervisor Web Observatory]          [Desktop Clinical Workstation & Heavy Analytics] |
+-----------------------------------------------------------------------------------------------------------------------------------------+
                                                                |   ^
                                               [DF-2] Outbox    |   | [DF-5] CDC Snapshots
                                               Flush (HTTPS)    v   | (< 50ms)
+-----------------------------------------------------------------------------------------------------------------------------------------+
|                                    TIER 2: API GATEWAY, INGESTION & SECURITY CONTROLLERS                                                |
|  [API Gateway & Router] <-> [Auth & Security (RBAC)] <-> [Data Integrity Guard] <-> [Sync & Outbox Coordinator] <-> [QAPI Controller]  |
+-----------------------------------------------------------------------------------------------------------------------------------------+
                                                                |
                                                                v
+-----------------------------------------------------------------------------------------------------------------------------------------+
|                                    TIER 3: CORE CDSS & MULTI-MODEL INFERENCE ENGINES                                                    |
|  [Low-Compute / Real-Time Rules]       [Machine Learning Models 1-4 (TreeSHAP)]       [High-Compute MedGemma Clinical LLM Engine]       |
|  • Immediate Session Config            • ML1: IDH Collapse Predictor                  • Module Query Context Synthesizer                |
|  • ADE Conflict Matrix                 • ML2: Lab Results Trend Anomaly               • MedGemma 27B / 9B Nephrology Reasoning          |
|  • Electrolyte & Acidosis Guard        • ML3: Long-Range Admission Risk               • Medical Validation Gate (Physician Sign-off)    |
|  • Time-Constrained NEWS2 Alerts       • ML4: Anemia / ESA Dosing Optimizer           • Self-Evolving Dynamic Model Manager             |
+-----------------------------------------------------------------------------------------------------------------------------------------+
                                                                |   ^
                                               [DF-9] Analytical|   | [DF-11] Continuous
                                               Lake Archival    v   | Retraining Data
+-----------------------------------------------------------------------------------------------------------------------------------------+
|                                    TIER 4: STORAGE, CLINICAL DATA LAKE & DISASTER RECOVERY                                              |
|  [Edge SQLite (WAL)]  <->  [Operational Firestore]  <->  [FHIR R4 Datastore]  <->  [Medication Pool]  <->  [Analytical Lake (Heavy DB)] |
|  [Continuous PITR Logging]                 [Encrypted Cold Storage Buckets]               [Automated Daily Multi-Region Backups]        |
+-----------------------------------------------------------------------------------------------------------------------------------------+
                                                                |
                                                                v
+-----------------------------------------------------------------------------------------------------------------------------------------+
|                                    TIER 5: CLOUD DEPLOYMENTS, FIREBASE SERVICES & DEVMLOPS                                              |
|  [Cloud Run / Functions (APIs)]  [Firebase Platform (Auth, FCM, Crashlytics)]  [DevMLOps Pipeline]  [Model Serving (Triton / Vertex)]   |
+-----------------------------------------------------------------------------------------------------------------------------------------+
```

---

## 2. Model & Controller Data Flow Matrix (DF-1 through DF-12)

| Data Flow ID | Origin (Controller / Model) | Transport / Protocol | Target (Store / Model / UI) | Description & SLAs |
| :--- | :--- | :--- | :--- | :--- |
| **`[DF-1] Bedside Intake`** | Mobile Handheld Controllers (`Vitals`, `eMAR`, `Incident`) | In-memory synchronous C-call | Local SQLite Engine (`nephroedge_local.db`) | **< 15ms local commit SLA**. Validates physiological bounds ($SBP \in [40, 300]$, $Temp \in [34, 42]^\circ\text{C}$). Computes MAP & Target Ultrafiltration (UF) Removal. |
| **`[DF-2] Outbox Sync`** | Mobile Outbox Sync Worker (`sync_outbox`) | HTTPS / JSON POST with UUIDv7 deduplication key | API Gateway & Ingestion Router | Flushes pending outbox records to cloud whenever network is available. Automatically retries with exponential backoff on transient faults (`REL-03`). |
| **`[DF-3] Auth & Token Validation`** | API Gateway | Internal micro-middleware | Auth & Security Controller + Integrity Guard | Validates Firebase Auth JWT tokens and RBAC claims (`Admin`, `Doctor`, `Nurse`, `Patient`). Sanitizes and de-identifies PII using HIPAA Safe Harbor tokenization (`SEC-01`). |
| **`[DF-4] Operational Cloud Commit`** | Bi-Directional Sync Coordinator | Firestore SDK / REST API | Google Cloud Firestore (Multi-Region) | Writes verified clinical observations to collections: `active_sessions`, `hourly_vitals_logs`, `clinical_alerts`, and `medication_administrations`. |
| **`[DF-5] Real-Time Telemetry Stream`** | Cloud Firestore Change-Data-Capture (CDC) | Server-Sent Events (SSE) / WebSocket | Doctor & Supervisor Web Observatory (`Port 5174`) | **< 50ms propagation latency**. Live updates to the 20-Bed Ward Matrix, Bedside Keypad Fat-Finger Error logs, and Bedside Bugger feedback items. |
| **`[DF-6] Doctor Directive Dispatch`** | Web Portal Directive Dispatcher | Firebase Cloud Messaging (FCM) + Sync Outbox | Nurse Bedside Handheld (`Port 5173`) | Doctor selects a bed and issues orders (e.g. *"Reduce UF by 30%"*, *"Cool dialysate to 35.5°C"*). FCM push wakes handset; local SQLite stores directive and alerts nurse. |
| **`[DF-7] Real-Time CDSS Evaluation`** | Sync Coordinator / Outbox | In-memory Feature Store & Pipeline | Deterministic CDSS & ML Models 1-4 | Immediate evaluation: Immediate Session Guard checks % IDWG; ADE Matrix cross-checks nephrotoxic drugs; ML1 outputs IDH collapse probability + TreeSHAP top 3 feature drivers. |
| **`[DF-8] MedGemma Reasoning Loop`** | Sync Ingestion / Clinical Incident Logger | gRPC / REST with Clinical Context Prompt | MedGemma 27B / 9B Clinical LLM & Medical Validation Gate | High-compute reasoning for rare complications, atypical drug reactions, or complex multi-morbidities. Outputs differential assessment and protocol advice; requires physician validation before execution. |
| **`[DF-9] Analytical Lake Archival`** | Cloud Firestore (on Session Finalization) | Cloud Function CDC batch worker | FHIR R4 Datastore & Collective Patient Lake | Finalized sessions transformed into HL7/FHIR R4 resources (`Patient`, `Encounter`, `Observation`, `MedicationStatement`) and loaded into analytical warehouse for cohort research. |
| **`[DF-10] QAPI & Sensor Telemetry`** | Water Room Reverse Osmosis Sensors | IoT MQTT / HTTPS | Unit QAPI Controller & Desktop Station | Real-time monitoring of water conductivity, RO membrane pressures, chemical endotoxins, and staff communication scores. Drives per-unit anomaly detection. |
| **`[DF-11] DevMLOps Retraining Pipeline`** | Collective Patient Analytical Lake (Heavy DB) | Vertex AI Pipelines / Docker runners | Model Registry & Versioned Serving (Triton) | Automated scheduled ingestion of verified clinical outcomes. Recalibrates TreeSHAP feature weights, detects feature drift, and stages candidate models for canary release. |
| **`[DF-12] Backup & Disaster Recovery`** | Cloud Firestore, FHIR Store, Analytical Lake | Automated GCP Cloud Lifecycle | Continuous PITR + Encrypted Cold Buckets | Continuous Point-in-Time Recovery (PITR) with 35-day rollback. Daily encrypted database snapshots and immutable WORM storage for 7-year regulatory compliance. |

---

## 3. High-Compute vs Low-Compute Categorization (Obsidian Canvas Color Legend)

* **Color 5 (Emerald / Cyan / Teal) — Low Compute, Real-Time / Edge:**
  - Local SQLite Database on Mobile Handset (WAL mode, < 15ms commits)
  - Bedside Vitals Flowsheet & Keypad Input Validation (< 45s Intake SLA)
  - Time-Constrained Warnings & Immediate Session Config Guard
  - Adverse Drug Event (ADE) Mitigation Matrix
  - Electrolyte Disturbance & Acidosis Protocol Rules (Hyperkalemia, Hyponatremia, Acidosis)
  - NATIONAL Early Warning Score (NEWS2 Score 0-20) Calculator
  - Transactional Outbox Worker & Bi-directional Sync Coordinator
  - Real-time SSE / Firestore Snapshot Listeners

* **Color 1 (Orange / Crimson / Gold) — High Compute, Not Real-Time / Asynchronous:**
  - MedGemma 27B / 9B Clinical LLM Inference Service (Complex differential reasoning)
  - AI/ML DevMLOps Training Pipelines (Vertex AI / PyTorch retraining)
  - Deep Longitudinal Population Cohort Analytics & Kt/V Dialysis Adequacy Trends
  - Multi-session Dialysis Complication & Hospital Admission Risk Modeling (ML Model 3)
  - Heavy Database Backups, Continuous WAL Replay & Cold Bucket Archival

---

## 4. How to Open and Edit the `.drawio` File

You can open and interact with the generated diagram using any of the following tools:

1. **Draw.io Desktop / Web Application:**
   - Go to [app.diagrams.net](https://app.diagrams.net)
   - Click **File** $\rightarrow$ **Open From** $\rightarrow$ **Device**
   - Select `D:\Study\Interview Tips\Sync study sheet\Projects\Hospital system\Hospital_CDSS_Architecture.drawio`

2. **VS Code / Cursor / Windsurf Extension:**
   - Install the **"Draw.io Integration"** extension (`hediet.vscode-drawio`)
   - Simply click `Hospital_CDSS_Architecture.drawio` in the file explorer to open the interactive canvas with full zoom, pan, layer toggling, and export capabilities (PNG, SVG, PDF).
