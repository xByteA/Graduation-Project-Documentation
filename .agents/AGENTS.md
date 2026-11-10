# Workspace Agent Rules & WAF Guidelines

## Microsoft Well-Architected Framework (WAF) Protocol (2025/2026 Updated)

Every agent working on this workspace MUST adhere to the following 5-pillar rules derived from [AhmedNasser-bug/waf-skills-bundle](https://github.com/AhmedNasser-bug/waf-skills-bundle) and Azure WAF 2026 releases:

### 1. Security (SEC)
- **Zero Hardcoded Credentials (`SEC-01`)**: Never place API keys, secrets, or passwords directly in code files. Require environment variables (`.env`).
- **SQL Injection Prevention (`SEC-02`)**: Always parameterize database queries. Never use f-strings or string concatenation for query execution.
- **Enforce Secure Protocols (`SEC-03`)**: Prefer `https://` and `sftp://` over insecure protocols (`http://`, `ftp://`).
- **Delete Protection & Resource Locks (`SEC-04`)**: Apply resource locks (`CanNotDelete`) on critical state stores and redundant infrastructure to prevent accidental manual or automated deletion.

### 2. Reliability (REL)
- **Mandatory Request Timeouts (`REL-01`)**: All HTTP request invocations (e.g. `requests.get`, `fetch`) MUST specify explicit timeout thresholds.
- **No Bare Except Clauses (`REL-02`)**: Catch specific exception types. Never write `except:` or `except Exception: pass` without logging or re-raising.
- **Capped Retry & Circuit Breakers (`REL-03`)**: Unbounded `while True` retry loops are prohibited; specify maximum retry limits and backoff logic.
- **Failure vs. Error Taxonomy (`REL-04`)**: Distinguish unexpected failures (requiring intervention) from expected errors. Treat read and write failures separately in blast radius and recovery design.
- **Messaging Resiliency Patterns (`REL-05`)**: Check `IsTransient` on exceptions before retrying, enforce `PeekLock` mode to prevent message loss on receiver crashes, enable duplicate detection for producer retries, and use Dead-Letter Queues (DLQs) for unprocessable messages.
- **Connection Pool Isolation (`REL-06`)**: Isolate client/database connection pools per service tier to prevent resource-heavy tasks from starving critical user flows.

### 3. Operational Excellence (OPS)
- **Structured Telemetry (`OPS-01`)**: Avoid raw `print()` or `console.log()` statements in production flows. Use standard structured loggers.
- **Environment Schema Validation (`OPS-02`)**: Validate required environment variables at application startup rather than ad-hoc runtime access.
- **Safe Decommissioning (`OPS-03`)**: Deletions are irreversible. Follow a 5-step lifecycle: (1) validate inactivity, (2) preserve state/backups, (3) disable before delete, (4) observe in a watch window, (5) clean residual references.
- **PoC Code Isolation (`OPS-04`)**: Treat Proof of Concept (PoC) code as disposable; never copy-paste PoCs into production without adding complete security, error handling, and telemetry.

### 4. Performance Efficiency (PERF)
- **Loop Sizing & Complexity (`PERF-01`)**: Avoid nested loops (O(N^3) or higher). Flatten algorithms or use dictionary/hashmap lookups.
- **Non-blocking Async I/O (`PERF-02`)**: Do not call blocking synchronous file or network I/O inside asynchronous event loops.

### 5. Cost Optimization (COST)
- **Lifecycle & Resource Bounds (`COST-01`)**: Ensure database connection pools, stream handles, and background timers are bounded and explicitly torn down.

---

## Spec-Driven Development & Task Directive Protocol (`SPEC-DIR-01`)

Whenever generating task specifications (`specs/`) for lower-tier agent teams:
1. **Mandatory EPIC 0 (Foundation)**: Every spec project MUST establish an `Epic0-Reusable-Design-System-Visual-Assets` containing modular, reusable core visual assets, ready-to-use GSAP text animations, WebGL shader vignettes, Hyperframes video scrub engines, and screen-wide parallax card wrappers.
2. **Mandatory Discovery Phase per Epic**: Every Epic MUST begin with a dedicated **Discovery Phase Feature & Task** (e.g. `FeatureX.1-Discovery-Phase-Research-Interview`) that performs internet grounding research on design trends and conducts interactive user interviews (`ask_question`) to finalize the design before writing implementation code.
3. **Explicit Skill Inventory**: Every task `.md` file MUST list exact skills to invoke, download, or search (e.g. `/gstack`, `/frontend-design`, `/web-artifacts-builder`, `/rtk`, `/waf-security`, `/teamwork-preview`).
4. **Pre-flight Audit Strategy**: Include a mandatory pre-flight search strategy (e.g. searching relevant documentation or component patterns before executing).
5. **Design System & WAF Tokens**: Explicitly list Stitch design system tokens (`Clinical Vitality`) and WAF security/reliability guardrails.
6. **Trust-First Epic Hierarchy**: For high-trust medical or landing page projects, structure Epics around audience role variants, visual incident storyboards, academic credentials, live MDX milestone blogs, and payment/grant checkout gates.

---

## Learned Architecture & Design System Directives (2026 Updated)

### 1. Single-File Master Design System Architecture (`CSS-ARCH-01`)
- **Mandate**: All visual styling, typography defaults (`h1`–`h4`, `p`), container widths (`.container-custom`), grid systems (`.grid-2`–`.grid-4`), card primitives (`.card-white`, `.card-dark`), badge chips, and form controls MUST be declared universally inside the **single shared stylesheet** (`dashboard/src/styles/global.css`).
- **Forbidden**: Never write isolated per-page style hacks or inline CSS rules that leave subpages unstyled or inconsistent.

### 2. High-Elegance Editorial Aesthetic Standards (`UI-AESTHETIC-01`)
- **Typography Pairing**: Editorial Serif (`Cormorant Garamond`) for display headlines with italic font accents + crisp Sans-serif (`Plus Jakarta Sans`) for body copy + Monospace (`JetBrains Mono`) for telemetry data.
- **Line-Height Hygiene**: Display `h1` titles MUST enforce `line-height: 1.08` to `1.15` with proper bottom margins to prevent text crunching or overlapping line soup.
- **Pill Navigation & Badges**: Floating navigation pills, rounded-full badges (`0.375rem 1rem` padding), and pill CTA buttons (`0.875rem 2rem` padding).

### 3. Anti-Modal Usability Directive (`UX-NO-MODAL-01`)
- **Rule**: Avoid disruptive popup modal overlays for primary user actions (e.g. partner outreach, pilot requests). Prefer dedicated, full-page routes (e.g. `/partner`) or in-page smooth anchor sections.

### 4. Vercel Monorepo Build Isolation (`VERCEL-MONO-01`)
- **Rule**: When running an Astro subfolder monorepo (`dashboard/`), `vercel.json` MUST contain `"installCommand": "npm install --prefix dashboard"` and root `package.json` MUST include `"postinstall": "npm install --prefix dashboard"` to ensure subfolder `node_modules` binaries are available during deployment.

---

## NephroEdge B2B Modular Architecture & Database Mandates (`NEPHRO-ENG-2026`)

### 1. Zero Fake Data & Production Purity (`NEPHRO-PURE-01`)
- **Mandate**: No fake data generation, hardcoded test loops, or simulated sleep operations inside production/persistence libraries. Persistence libraries MUST strictly initialize schemas, seed only accredited reference medical catalogs (ICD-10, LOINC, RxNorm), and expose pure parameterized CRUD/query interfaces.
- **Testing**: Tests must use isolated fixtures and explicit assertion test suites.

### 2. Socratic Peer Programming & Technical Transparency (`NEPHRO-SOCRATIC-01`)
- **Mandate**: Never treat the developer as a passive or fragile coder. Provide first-principles technical justifications, analogies, and explicit architectural trade-offs (e.g., prototype compromises vs. production scaling).
- **Socratic Pushback**: Proactively question and push back on anti-patterns (e.g., business logic buried in database stored procedures breaking offline edge compatibility).
- **Scope Discipline**: Enforce strict milestone focus. Categorize out-of-scope questions into future milestones rather than letting abstraction drift derail current execution.

### 3. Visual Studio `*_Unit` Three-Pillar Bundling (`NEPHRO-VS-MODULAR-01`)
- **Mandate**: Bundle the backend solution into **3 orthogonal, strictly-layered Visual Studio units** (`*_Unit` class libraries) with a strict one-way dependency flow (`Middleware_Unit -> Services_Unit -> Persistence_Unit`), where every class inside a unit is atomic (Single Responsibility):
  1. **`Persistence_Unit`**: Pure data storage, drivers (`PostgresDriver`, `SqliteLocalDbDriver`, `LiteDbNoSqlDriver`), 3NF SQL scripts (`01_Catalogs.sql`, `02_Tables_3NF.sql`, `03_Triggers_SCD.sql`, `04_Views.sql`), and atomic Dapper/NoSQL repositories (`PatientRepository`, `SessionRepository`, `IncidentRepository`, `LabRepository`, `MedicationRepository`, `SyncQueueRepository`, `ValidatorAuditRepository`, `AiNoSqlRepository`). Zero business workflow.
  2. **`Middleware_Unit`**: Cross-cutting pipeline interceptors (`AuthenticationMiddleware`, `RbacAuthorizationMiddleware`, `PhysiologicalValidationMiddleware`, `AuditAndTelemetryMiddleware`).
  3. **`Services_Unit`**: Atomic domain business services (`IdentityService`, `PatientService`, `SessionService`, `IncidentService`, `LabService`, `MedicationService`, `SyncOrchestrationService`, `ValidatorAdminService`, `AiCdssService`).

### 4. Strict 3NF/BCNF Normalization & Zero CSV Columns (`NEPHRO-3NF-01`)
- **Mandate**: Base tables must satisfy strict 3NF/BCNF:
  - Atomic name columns (`FirstName`, `MiddleName`, `LastName`).
  - No stale calculated columns (e.g., `Age` is derived dynamically from `DateOfBirth`).
  - Lookup catalogs for codes (ICD-10 `RenalEtiologyCatalog`, LOINC `LabCatalog`, RxNorm `MedicationCatalog`).
  - ZERO comma-separated string columns (`*Csv`). Multi-valued attributes MUST use child junction tables or validated JSONB on Postgres.
  - Single-query read performance is achieved through pre-compiled SQL `VIEW`s, NOT table denormalization.

### 5. Database Logic Boundary & Plan Caching (`NEPHRO-DB-BOUNDARY-01`)
- **Plan Caching Awareness**: Parameterized SQL queries are automatically cached in the plan cache by PostgreSQL, SQL Server, and SQLite. Stored procedures are NOT required for plan caching.
- **Allowed in DB**: Physiological `CHECK` constraints, relational `FOREIGN KEY`s, set-based mathematical `VIEW`s, and automated Slowly Changing Dimension (SCD) `TRIGGER`s.
- **Forbidden in DB**: Procedural clinical business workflows, RBAC access control, external alerts, or ML calls. Core business logic stays in C# domain units to preserve 100% offline edge symmetry on SQLite.

### 6. Dapper + SQLite Int64 Type Affinity & Record Deserialization (`NEPHRO-DAPPER-SQLITE-01`)
- **Mandate**: SQLite natively returns all integer values as 64-bit signed integers (`Int64` / `long`).
- **Rule**: When using Dapper to map SQLite queries, views, or tables to C# records:
  1. Integer and boolean database columns must be typed as `long` in C# entities and view models.
  2. Every Dapper-mapped `record` must supply a parameterless default constructor (`public MyRecord() : this(...)`) to prevent Dapper `InvalidOperationException` reflection failures when mapping nullable view columns or constructor parameters.

### 7. Deterministic CLI Build in Constrained Sandboxes (`DOTNET-BUILD-CLI-01`)
- **Mandate**: When running `dotnet build` or `dotnet run` commands in local or sandboxed environments on Windows:
  - ALWAYS include: `/p:UseSharedCompilation=false -nodeReuse:false -maxCpuCount:1`
  - This prevents `VBCSCompiler.exe` named-pipe `UnauthorizedAccessException` errors and guarantees clean, deterministic in-process compilation.

### 8. Milestone Scope Gating & Scaffold Preservation (`NEPHRO-SCOPE-GATE-01`)
- **Mandate**: When working on lower-tier persistence or foundation milestones (e.g. M1 & M2):
  - Upper layers (`Middleware_Unit`, `Services_Unit`) must strictly remain clean interfaces, DTO contracts, and constructor-injected skeletons throwing `NotImplementedException("Milestone X Pending")`.
  - Never write speculative or premature business logic into upper layers until the user explicitly initiates that milestone's discussion.

### 9. Interactive Business Model Canvas (BMC) Standard (`UI-BMC-INTERACTIVE-01`)
- **Mandate**: Whenever generating a Business Model Canvas (BMC) web application:
  1. **Strict 9-Box Osterwalder Layout**: Top row: 5 columns (KP full height, KA/KR split, VP full height center focal point, CR/CH split, CS full height). Bottom row: 2 columns (Cost Structure 50%, Revenue Streams 50%).
  2. **Interactive Input Fields**: Every single point/card MUST be an editable `<input>` (title) and `<textarea>` (description), with interactive tag cycling and deletion.
  3. **Local State & Export**: Must support `localStorage` auto-saving, JSON export/import, currency switching (EGP / SAR / USD), and clean `@media print` landscape formatting for PDF/paper exports.







---

## Injected Self-Improving Prompt Guidelines (Annealed: 2026-11-05 08:00:37)
*Focus Area: kidney care dialysis clinical decision support business model canvas case studies Strive Health Outset Medical Diaverum for Client Generic Client (Digital Transformation)*

### 1. Strategic Advisory & Decision Framework
*   **The Doctor Model:** When addressing project scope, never act as a passive coder. Proactively diagnose complexity, security vulnerabilities, and database scalability.
*   **The Discovery Phase Mandate:** Always advise the client to complete a paid 2-4 week discovery phase before committing to custom development, preventing 2-3x in rework costs.
*   **Guanxi & employment Pitch:** Prioritize transitioning client relationships from transactional external freelancers to in-house platform leadership. Emphasize how this eliminates single-developer dependency and lowers CPL.
*   **The Platform Lead Redundancy Model:** Address the "bus factor of 1" by pitching a hybrid model: building core infrastructure in-house under the Platform Lead while using external agencies strictly for time-bounded projects.


### 2. Verified 2025/2026 Egyptian Market Pricing Benchmarks
*   *Custom CRM / Sales Management:* 120,000 – 180,000 EGP (8-12 weeks)
*   *Odoo Enterprise Implementation:* 125,000 – 400,000+ EGP
*   *Mandatory ETA E-Invoicing Setup:* 30,000 – 80,000 EGP (must be separate budget)
*   *Corporate Landing Page (Custom Astro):* 20,000 EGP base (Option 2/Ideal around 101,000 EGP)
*   *Internal Platform Engineer Salary:* 35,000 – 45,000 EGP/month base

### 3. Verified 2025/2026 Saudi Arabia/GCC Market Pricing Benchmarks
*   *Custom CRM / Enterprise Web App:* 50,000 – 300,000+ SAR (10-16 weeks)
*   *Flutter Mobile App (Standard):* 150,000 – 300,000 SAR (3-5 months)
*   *Odoo ERP SME Implementation:* 55,000 – 150,000 SAR (8-12 weeks)
*   *Mandatory ZATCA Phase 2 E-Invoicing Integration:* 15,000 – 50,000 SAR
*   *Bilingual Corporate Astro Website:* 15,000 – 40,000 SAR

### 4. Local localhost CRM Security Audit Checklist
*   **Hardcoded Secret Audit:** Reject plain text passwords, API keys, or JWT tokens in the codebase. Enforce `.env` variables and verify `.gitignore` ignores configuration secrets.
*   **Local Port Bindings Check:** Verify database and backend services are bound strictly to localhost (`127.0.0.1`) and not `0.0.0.0` or open network IPs.
*   **Host Isolation:** Isolate localhost development instances from live client networks; verify no real customer database dumps are stored unencrypted on local dev disks.

### 5. Engineering & Operational Guardrails
*   **Code Redundancy:** Always enforce version control, complete API key insulation, and multi-tenant isolation schemas. Banish localhost database hosting for production tools.
*   **Performance Metrics:** Keep page loads sub-second to protect ad conversion rates. Highlight Astro v5 static compilation and GSAP animations.

