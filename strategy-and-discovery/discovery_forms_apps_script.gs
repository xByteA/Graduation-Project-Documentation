/**
 * ============================================================================
 * NEPHROEDGE — B2B CUSTOMER DISCOVERY & CLINICAL QUALITY VALIDATION SUITE
 * Google Apps Script (FormApp) Automated Survey Generator
 *
 * Grounded in:
 *  - The Mom Test (Rob Fitzpatrick): Past behavior & workaround spend over hypotheticals
 *  - SPIN Selling: Situation -> Problem -> Implication (Emotional) -> Need-Payoff
 *  - PESTEL Healthcare Matrix (Egypt GAHAR/UHIA/ETA & GCC CBAHI/ZATCA)
 * ============================================================================
 */

/**
 * Master runner: Generates both Form 1 (Executive/Buyer) and Form 2 (Clinical End-User)
 * and logs the Edit and Live Published URLs to the Execution Log.
 */
function createAllNephroEdgeDiscoveryForms() {
  createExecutiveBuyerDiscoveryForm();
  createClinicalEndUserValidationForm();
}

/**
 * ============================================================================
 * FORM 1: B2B DECISION MAKERS & PURCHASE POWER ANALYSIS
 * Target Segment: Dialysis Center Owners, Hospital CEOs/COOs, Medical Directors,
 *                 Operations/Quality (GAHAR/CBAHI) Heads, and Finance Directors.
 * ============================================================================
 */
function createExecutiveBuyerDiscoveryForm() {
  var form = FormApp.create('Hemodialysis Operations, Compliance & Resource Benchmark');
  form.setDescription(
    'This 4-minute executive benchmark studies operational efficiency, regulatory readiness, and resource management across hemodialysis units.\n\n' +
    '• Confidentiality: Responses are anonymized by default. No patient data (PHI) or personal identity is required.\n' +
    '• Benchmark Access: Participating directors may optionally request the compiled regional cost-leakage & GAHAR readiness report at the end.'
  );
  form.setCollectEmail(false);
  form.setProgressBar(true);
  form.setAllowResponseEdits(true);
  form.setConfirmationMessage(
    'Thank you for contributing to the Hemodialysis Executive Operations Benchmark. If you opted in for the regional benchmark report or a workflow audit, our clinical engineering team will share your unit profile shortly.'
  );

  // --------------------------------------------------------------------------
  // SECTION 1: ESSENTIAL FIRMOGRAPHICS (Zero-PII Classification)
  // --------------------------------------------------------------------------
  form.addSectionHeaderItem()
    .setTitle('Part 1: Unit Profile & Operational Scale')
    .setHelpText('Essential context to benchmark your unit against facilities of similar chair capacity and governance.');

  form.addMultipleChoiceItem()
    .setTitle('Which best describes your primary role in the organization?')
    .setChoiceValues([
      'Hospital CEO / Managing Director / Clinic Owner',
      'Head of Nephrology / Dialysis Medical Director',
      'Chief Operating Officer (COO) / Operations Director',
      'Quality, Patient Safety & Accreditation Director (GAHAR / JCI / CBAHI)',
      'Procurement, Supply Chain & Financial Controller',
      'Healthcare IT / Digital Transformation Lead'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('What type of healthcare facility do you operate or oversee?')
    .setChoiceValues([
      'Standalone Private Hemodialysis Center / Chain',
      'Private Multi-Specialty Hospital with a Dialysis Unit',
      'Public / Universal Health Insurance (UHIA / MoH) Affiliated Unit',
      'University / Academic Teaching Hospital Dialysis Department',
      'Charitable / NGO Medical Center'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('How many active hemodialysis chairs/bays do you oversee across your facility (or network)?')
    .setChoiceValues([
      '1 – 10 chairs',
      '11 – 25 chairs',
      '26 – 50 chairs',
      '51 – 100 chairs',
      'More than 100 chairs (Multi-branch network)'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('What is your average daily shift utilization?')
    .setChoiceValues([
      '1 – 2 shifts per day',
      '3 shifts per day (Standard full capacity)',
      '4 shifts per day (High-throughput / Emergency night shift)'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Where is your primary operation located?')
    .setChoiceValues([
      'Egypt — Greater Cairo / Giza',
      'Egypt — Alexandria',
      'Egypt — Delta / Canal / Upper Egypt Governorates',
      'Saudi Arabia / GCC (Riyadh, Jeddah, Dammam, etc.)'
    ])
    .showOtherOption(true)
    .setRequired(true);

  // --------------------------------------------------------------------------
  // SECTION 2: OPERATIONAL & MACRO FRICTION (PESTEL Closed Validation)
  // --------------------------------------------------------------------------
  form.addPageBreakItem()
    .setTitle('Part 2: Operational & Regulatory Friction')
    .setHelpText('Evaluating how external pressures and internal infrastructure affect daily unit performance.');

  form.addMultipleChoiceItem()
    .setTitle('How are patient session flowsheets, vitals, and consumables currently recorded from chairside to billing?')
    .setChoiceValues([
      '100% paper binders at the bedside, manually typed into Excel or accounting software later',
      'Paper flowsheets at the bedside + WhatsApp messages to doctors + generic hospital HIS for billing only',
      'Custom local database / desktop software built by an individual developer or small agency',
      'Enterprise Hospital Information System (HIS / EMR), though nurses still jot vitals on paper first',
      'Fully digitized chairside tablets synced directly with inventory and billing'
    ])
    .setRequired(true);

  // PESTEL Grid: Political/Legal, Economic, Social, Technological, Environmental
  form.addGridItem()
    .setTitle('Over the past 6 months, how frequently have the following operational challenges occurred in your unit?')
    .setHelpText('Please rate the actual frequency of occurrence.')
    .setRows([
      '[Inventory & Economic] Discrepancies between warehouse stock and actual bedside usage of dialyzers, bloodlines, bicarbonate, or EPO/Iron ampoules',
      '[Billing & Tax] Delays or rejected claims due to missing session documentation or ETA / ZATCA e-invoicing reconciliation mismatches',
      '[Accreditation & Legal] High staff stress or overtime spent manually compiling QAPI safety indicators, water logs, or infection isolation audits (GAHAR / MoH / CBAHI)',
      '[Workforce & Social] New or rotating nurses struggling to track complex dry-weight histories, anticoagulation doses, or vascular access changes across shifts',
      '[Connectivity & Tech] Internet or Wi-Fi dead-zones in the dialysis ward interrupting access to digital systems or lab results',
      '[Tech Dependency] Delays or system downtime because a single IT person, freelancer, or vendor was unavailable to fix a software/database issue',
      '[Infrastructure & Safety] Delayed visibility into Reverse Osmosis (RO) water room conductivity/endotoxin drifts or recurring machine alarms'
    ])
    .setColumns([
      'Never',
      'Rarely (Once a quarter)',
      'Monthly',
      'Weekly',
      'Daily / Every Shift'
    ])
    .setRequired(true);

  form.addCheckboxItem()
    .setTitle('When a patient experiences an acute intradialytic complication (e.g., sudden blood pressure crash / IDH) or an adverse medication event, where does the biggest breakdown happen?')
    .setHelpText('Select up to 3 areas that cause the most concern for management.')
    .setChoiceValues([
      'Late detection — vitals were recorded on paper but the downward trend was not noticed early enough',
      'Delayed communication between the bedside nurse and the supervising nephrologist',
      'Verbal or WhatsApp physician orders that lack a timestamped, legally defensible sign-off trail',
      'Unplanned dialyzer clotting or wasted consumables from premature session termination',
      'Difficulty reconstructing the exact timeline of events during a clinical mortality/morbidity review',
      'Inability to benchmark which shifts or protocols have the highest complication rates'
    ])
    .showOtherOption(true)
    .setRequired(true);

  // --------------------------------------------------------------------------
  // SECTION 3: HIGH-IMPACT INCIDENTS & EMOTIONAL TRIGGERS (Open Narrative)
  // --------------------------------------------------------------------------
  form.addPageBreakItem()
    .setTitle('Part 3: Critical Operational Moments')
    .setHelpText('Brief real-world reflections on where current workflows create the highest pressure.');

  form.addParagraphTextItem()
    .setTitle('Think back to the last time your unit prepared for an external inspection/audit (e.g., MoH, GAHAR, insurance payer) OR conducted a month-end inventory/financial reconciliation. What was the most frustrating or exhausting part of pulling those records together?')
    .setHelpText('Even 1–2 sentences about what took the most time or caused the most stress is very helpful.')
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('As a decision-maker, what is the single biggest "blind spot" in your unit when you are not physically on the ward floor?')
    .setHelpText('For example: knowing whether high-alert drugs were double-checked, whether water room logs were completed on time, or whether every opened consumable was actually billed.')
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('If you have ever tried introducing software or digital tools in the unit before, what caused staff to resist it or revert to paper/WhatsApp?')
    .setHelpText('If you have not tried yet, what is the #1 fear holding you back from digitizing the ward?')
    .setRequired(false);

  // --------------------------------------------------------------------------
  // SECTION 4: WORKAROUND SPEND, BUDGET REALITY & PURCHASE POWER
  // --------------------------------------------------------------------------
  form.addPageBreakItem()
    .setTitle('Part 4: Resource Allocation & Investment Benchmarks')
    .setHelpText('Understanding the true cost of current workarounds and preferred investment structures.');

  form.addCheckboxItem()
    .setTitle('Which of the following resources is your facility currently spending money or staff hours on to keep operations running?')
    .setHelpText('Select all that apply to your current setup.')
    .setChoiceValues([
      'Dedicated data-entry clerks or admin staff re-typing paper shift sheets into Excel / ERP',
      'Nurse or doctor overtime spent reconciling monthly insurance claims and lab panels',
      'External IT freelancer or local software vendor maintenance fees',
      'Subscription or license fees for an existing HIS / Accounting / ERP system (e.g., Odoo, SAP, custom)',
      'External quality & accreditation consultants (GAHAR / ISO / CBAHI preparation)',
      'Separate accounting software or third-party integrator for mandatory ETA / ZATCA E-Invoicing'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Across Consumables Leakage (unbilled/wasted dialyzers, lines, EPO/iron ampoules), rejected/delayed insurance claims, and manual admin labor, what do you estimate this "hidden operational leakage" costs your unit per month?')
    .setChoiceValues([
      'Less than 15,000 EGP / month (or < 3,000 SAR)',
      '15,000 – 40,000 EGP / month (or 3,000 – 8,000 SAR)',
      '40,000 – 100,000 EGP / month (or 8,000 – 20,000 SAR)',
      'More than 100,000 EGP / month (or > 20,000 SAR)',
      'Hard to quantify — we currently lack the tracking to measure exact leakage'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('When investing in clinical or operational software for your dialysis unit, which commercial model fits your budgeting process best?')
    .setChoiceValues([
      'Per-Chair-Per-Month (PCPM) Operating Subscription — predictable monthly fee per active bay with continuous updates & support',
      'Phased Onboarding (2–4 Week Paid Workflow Audit & Setup) followed by a lower monthly software subscription',
      'Annual Enterprise License + Annual Maintenance Contract (AMC)',
      'Turnkey Bundle (Software + Ruggedized Bedside Tablets + ETA/ERP Integration) financed annually'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('For a system that digitizes paper binders in 48 hours, works 100% offline during internet outages, automates GAHAR safety logs, and auto-reconciles dialyzer/drug stock with billing, what monthly investment per active chair feels reasonable and high-ROI?')
    .setChoiceValues([
      'Under 800 EGP / chair / month (< 150 SAR)',
      '800 – 1,400 EGP / chair / month (150 – 250 SAR)',
      '1,400 – 2,200 EGP / chair / month (250 – 350 SAR)',
      'We prefer a fixed facility-wide budget rather than per-chair pricing'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('What is your typical capital/software approval threshold before requiring full Board of Directors sign-off?')
    .setChoiceValues([
      'Up to 50,000 EGP (or up to 15,000 SAR)',
      '50,000 – 150,000 EGP (or 15,000 – 50,000 SAR)',
      '150,000 – 350,000 EGP (or 50,000 – 120,000 SAR)',
      'I have direct executive sign-off authority for unit-level operational investments'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('Would you be open to a 2-week zero-disruption pilot or paid discovery audit if it guaranteed a quantified Consumables Leakage & GAHAR Readiness Scorecard for your facility?')
    .setChoiceValues([
      'Yes — this is an active priority for us in the next 1–3 months',
      'Yes — interested for next quarter\'s budget cycle',
      'Possibly — I would first need to see a live clinical workflow demonstration',
      'No — not a priority right now'
    ])
    .setRequired(true);

  form.addTextItem()
    .setTitle('[Optional] If you would like to receive the compiled Regional Hemodialysis Operations Benchmark Report or schedule a 15-minute walkthrough, please leave your Name, Facility, and WhatsApp/Email:')
    .setRequired(false);

  Logger.log('Form 1 (Executive Buyer & Purchase Power) Created!');
  Logger.log('Edit URL: ' + form.getEditUrl());
  Logger.log('Published URL: ' + form.getPublishedUrl());
}


/**
 * ============================================================================
 * FORM 2: CLINICAL & OPERATIONAL END-USER WORKFLOW & QUALITY VALIDATION
 * Target Segment: Nephrologists (Doctors), Dialysis Nurses, Clinic Admins.
 * Features role-based branching (zero budget questions; 100% focused on
 * validating clinical quality gaps, cognitive load, and workflow friction).
 * ============================================================================
 */
function createClinicalEndUserValidationForm() {
  var form = FormApp.create('Hemodialysis Clinical Workflow & Patient Safety Experience Survey');
  form.setDescription(
    'This 3-minute survey is designed for front-line hemodialysis staff (Nephrologists, Dialysis Nurses, and Unit Administrators) to identify where daily documentation, communication, and bedside workflows create unnecessary burden or patient safety risks.\n\n' +
    '• 100% Anonymous: Your name is not required. Please answer candidly based on your real shift experience.'
  );
  form.setCollectEmail(false);
  form.setProgressBar(true);
  form.setAllowResponseEdits(true);
  form.setConfirmationMessage(
    'Thank you for sharing your front-line clinical experience. Your feedback directly shapes safer, faster bedside tools for dialysis care teams.'
  );

  // --------------------------------------------------------------------------
  // SECTION 1: SHIFT CONTEXT & UNIVERSAL QUALITY FRICTION (All End Users)
  // --------------------------------------------------------------------------
  form.addSectionHeaderItem()
    .setTitle('Part 1: Shift Environment & Daily Workflow Friction')
    .setHelpText('Understanding your typical shift workload and documentation bottlenecks.');

  form.addMultipleChoiceItem()
    .setTitle('On a typical shift, how many dialysis patients or chairs are you personally responsible for monitoring, managing, or coordinating?')
    .setChoiceValues([
      '1 – 4 patients per shift (1:4 ratio or lower)',
      '5 – 8 patients per shift',
      '9 – 15 patients per shift',
      '16+ patients (Full ward / multi-shift supervision)'
    ])
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('How reliable is the Wi-Fi / internet connection inside the actual treatment bays where you work?')
    .setChoiceValues([
      'Very reliable — fast connection everywhere',
      'Spotty — drops out in certain corners or during peak hours',
      'Unreliable / Offline — concrete walls or basement location block signals frequently',
      'We do not use Wi-Fi in the treatment bays'
    ])
    .setRequired(true);

  form.addGridItem()
    .setTitle('During a busy shift turnover or active session, how often do the following occur?')
    .setRows([
      'Searching through thick paper binders or old messages to find a patient\'s true baseline dry weight or last vascular access note',
      'Writing down the same patient vitals, machine parameters, or national ID more than once across different sheets/logs',
      'Manually calculating ultrafiltration (UF) targets, fluid gain, or dialysis adequacy (Kt/V) on a phone calculator or scrap paper',
      'Receiving or sending clinical order changes via WhatsApp or phone call because the doctor and nurse are in different locations',
      'Discovering late that a patient\'s viral serology (HBV/HCV/HIV) or isolation status was outdated or misfiled at intake',
      'Discovering a sudden blood pressure drop (Intradialytic Hypotension) only after the patient is already symptomatic (cramping, dizzy, crashing)'
    ])
    .setColumns([
      'Never',
      'Rarely',
      'Some Shifts',
      'Most Shifts',
      'Every Single Shift'
    ])
    .setRequired(true);

  // Role router item placed at the bottom of Part 1 to branch into Part 2A, 2B, or 2C
  var roleRouterItem = form.addMultipleChoiceItem()
    .setTitle('What is your primary role in the dialysis unit?')
    .setHelpText('This routes you to 3 brief questions tailored specifically to your daily tasks.')
    .setRequired(true);

  // --------------------------------------------------------------------------
  // TRACK 2A: DOCTOR / NEPHROLOGIST QUESTIONS
  // --------------------------------------------------------------------------
  var doctorPage = form.addPageBreakItem()
    .setTitle('Part 2A: Nephrologist & Physician Clinical Workflow')
    .setHelpText('Focused on prescription precision, longitudinal labs, and medical decision quality.');

  form.addCheckboxItem()
    .setTitle('[Doctors] When reviewing a patient to adjust their dialysis prescription (Dry Weight, Qb/Qd, Dialysate Bath, or Heparin), what information is hardest to see clearly at a glance?')
    .setChoiceValues([
      'Multi-month trends of monthly lab panels (BUN, Creatinine, K+, Ca2+, PO4, PTH, Hb) alongside medication changes',
      'Whether previous dry-weight reductions actually triggered intradialytic hypotension (IDH) crashes in recent sessions',
      'Potential drug-drug or dialysate-medication conflicts (e.g., high-alert anticoagulants, EPO/Iron dosing)',
      'Exact history of vascular access interventions (AVF/AVG/CVC cannulation issues or infection dates)',
      'Whether my previous prescription changes were actually applied at the chairside by the shift nurse'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addScaleItem()
    .setTitle('[Doctors] How confident are you that verbal or WhatsApp directives sent to the ward during an active shift are documented accurately with the exact time and vital signs?')
    .setBounds(1, 5)
    .setLabels('1 — Major medico-legal worry', '5 — Completely confident & traceable')
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('[Doctors] Think back to a recent complex patient where adjusting dry weight, bath electrolytes, or medications felt risky. What missing data or trend would have given you total confidence in your decision?')
    .setRequired(true);

  // --------------------------------------------------------------------------
  // TRACK 2B: NURSE QUESTIONS
  // --------------------------------------------------------------------------
  var nursePage = form.addPageBreakItem()
    .setTitle('Part 2B: Bedside & Charge Nurse Shift Workflow')
    .setHelpText('Focused on chairside vitals charting, crash prevention, and end-of-shift reconciliation.');

  form.addCheckboxItem()
    .setTitle('[Nurses] What takes the most time away from actual hands-on patient care during your shift?')
    .setChoiceValues([
      'Copying pre-, intra-, and post-dialysis blood pressures and weights onto paper flowsheets',
      'Calculating interdialytic weight gain (IDWG) and target UF volume while patients are waiting to be connected',
      'Counting and logging opened dialyzers, bloodlines, acid/bicarb canisters, and EPO/Iron ampoules at the end of the shift',
      'Calling or messaging the doctor for an urgent order change and waiting for confirmation',
      'Re-checking viral serology (Hep B / Hep C) isolation assignments for new or transferred patients'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addScaleItem()
    .setTitle('[Nurses] When a patient crashes (sudden hypotension, cramps, nausea) mid-session, how often were there subtle vital sign changes 15–30 minutes earlier that were too easy to miss during a busy ward shift?')
    .setBounds(1, 5)
    .setLabels('1 — Almost never', '5 — Happens very frequently')
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('[Nurses] Describe the most chaotic 15 minutes of a typical dialysis shift (e.g., shift changeover between morning and afternoon). What makes it so stressful?')
    .setRequired(true);

  // --------------------------------------------------------------------------
  // TRACK 2C: ADMIN & INVENTORY COORDINATOR QUESTIONS
  // --------------------------------------------------------------------------
  var adminPage = form.addPageBreakItem()
    .setTitle('Part 2C: Registration, Inventory & Unit Administration')
    .setHelpText('Focused on patient intake, National ID verification, and shift consumables tracking.');

  form.addCheckboxItem()
    .setTitle('[Admins] When registering a new dialysis patient or closing out a completed shift, where do errors or delays happen most often?')
    .setChoiceValues([
      'Incomplete or illegible 14-digit National ID, emergency contact, or insurance details on paper forms',
      'Missing or delayed viral hepatitis serology (HBsAg, Anti-HCV, HIV) clearance before assigning a chair',
      'Mismatch between the consumables written on the nurse\'s shift sheet and what was deducted from store inventory',
      'Chasing doctors or nurses to sign off on completed session sheets so billing/claims can be submitted',
      'Compiling monthly statistical reports for the Ministry of Health, UHIA, or hospital management'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addParagraphTextItem()
    .setTitle('[Admins] Walk us through the last time a patient file, lab sheet, or session billing record went missing or had a conflict. How long did it take to fix, and what caused it?')
    .setRequired(true);

  // --------------------------------------------------------------------------
  // SECTION 3: EMOTIONAL TRIGGERS & USABILITY BOUNDARIES (All End Users)
  // --------------------------------------------------------------------------
  var emotionalPage = form.addPageBreakItem()
    .setTitle('Part 3: Real Shift Reflections & Usability Standards')
    .setHelpText('Your candid thoughts on what helps vs. what gets in the way during a busy shift.');

  // Wire up the role-based branching choices and post-section jumps now that all pages exist
  roleRouterItem.setChoices([
    roleRouterItem.createChoice('Nephrologist / Resident / Attending Physician', doctorPage),
    roleRouterItem.createChoice('Hemodialysis Bedside Nurse / Charge Nurse', nursePage),
    roleRouterItem.createChoice('Unit Administrator / Reception / Inventory Coordinator', adminPage)
  ]);

  // Ensure Doctor and Nurse sections jump directly to Part 3 (emotionalPage) upon completion
  nursePage.setGoToPage(emotionalPage);
  adminPage.setGoToPage(emotionalPage);

  form.addParagraphTextItem()
    .setTitle('Think about the last time you finished a shift feeling completely drained or worried about a patient safety near-miss. What part of the paperwork or communication process made that shift harder than it needed to be?')
    .setHelpText('Your honest story helps us eliminate the exact friction points that burn out clinical staff.')
    .setRequired(true);

  form.addMultipleChoiceItem()
    .setTitle('If your unit introduced a digital bedside/workstation tool tomorrow, what is the MAXIMUM amount of time it should take to log a routine vital sign check or order change before you would find it annoying?')
    .setChoiceValues([
      'Under 10 seconds (1–3 taps maximum, zero typing)',
      '10 – 30 seconds',
      '30 – 60 seconds',
      'Over 1 minute is acceptable if it replaces paper'
    ])
    .setRequired(true);

  form.addCheckboxItem()
    .setTitle('What would make you genuinely excited to use a new clinical system on your shift instead of feeling like it is "extra data-entry work"?')
    .setChoiceValues([
      'It automatically calculates BSA, TBW, UF rate, and Daugirdas spKt/V without me touching a calculator',
      'It auto-fills age, sex, and governorate the moment I type the 14-digit National ID',
      'It flags subtle blood pressure drops (IDH risk) and medication conflicts before the patient crashes',
      'It lets doctors send a 1-tap directive that pops up instantly on the nurse\'s screen with a 1-tap acknowledgement',
      'It automatically generates the end-of-shift consumables and GAHAR sheet so I can go home on time'
    ])
    .showOtherOption(true)
    .setRequired(true);

  form.addTextItem()
    .setTitle('[Optional] Would you be interested in testing our prototype during a 15-minute usability session? If yes, leave your first name, role, and preferred contact (WhatsApp/Email):')
    .setRequired(false);

  Logger.log('Form 2 (Clinical & Operational End-User Validation) Created!');
  Logger.log('Edit URL: ' + form.getEditUrl());
  Logger.log('Published URL: ' + form.getPublishedUrl());
}
