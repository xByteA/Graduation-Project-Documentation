```text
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

