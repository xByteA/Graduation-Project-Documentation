# Dialysis Management System

**Intelligent Renal Dialysis Monitoring and Clinical Decision Support System**

A hemodialysis management app for doctors, nurses, and admins, with an AI sub-system that supports patient safety and clinical decision-making.

## Table of Contents

- [Part 1: System Features](#part-1-system-features)
- [Part 2: UI/UX Features](#part-2-uiux-features)
- [Part 3: AI Features](#part-3-ai-features)

---

## Part 1: System Features

### General

- Authentication
- Authorization
- Patient Management
- Patient Medical History
- Session Management
- Medication Management
- Incident Reporting
- Reports

### Doctor

- View Assigned Patients
- Write Prescription (Long Term)
- Write Medication Report
- Write Session Medications
- View Patient Medical Reports
- View Lab Results

### Nurse

- View assigned patients
- Manage session
- Write session vitals
- Write incident report
- Record early warning score (Rule-based calculation)

### Admin

- Manage Doctors
- Manage Nurses
- Manage Patients

---

## Part 2: UI/UX Features

### General

- Responsive Design (Mobile + Desktop)
- Design System (Colors, Typography, Spacing, Reusable Components)
- Light / Dark Mode
- Arabic / English Support (RTL / LTR Layouts)
- Login / Logout Screens
- Role-Based Navigation (Doctor, Nurse, Admin menus)
- Role-Based Dashboards
- Global Patient Search and Filters
- Notifications and Alerts Center
- Shared Components (Tables, Forms, Cards, Modals, Tabs)
- Form Validation and Clear Error Messages
- Loading, Empty, and Error States
- Accessibility (Contrast, Font Scaling, Touch Targets)
- Reports Viewing and Export (PDF)

### Doctor

- Doctor Dashboard (Assigned Patients, Today's Sessions, Pending Alerts)
- Assigned Patients List with Search
- Patient Profile with Tabs
  - Overview
  - Medical History
  - Medical Reports
  - Lab Results
  - Medication History
  - Sessions
- Prescription Form (Long Term) with Inline Warnings
- Medication Report Form
- Session Medications Form
- Medical Reports Viewer
- Lab Results Viewer (Trends and Abnormal Value Highlighting)
- Communication with Nurses

### Nurse

- Nurse Dashboard (Assigned Patients, Current Session, Alerts)
- Assigned Patients List
- Session Screen (Date, Shift, Assignment, Start / End Session)
- Session Vitals Entry Form (Quick Input, Mobile Friendly)
- Excess Water Entry
- Early Warning Score Display (Color-Coded Risk Level)
- Incident Report Form
- Communication with Doctors

### Admin

- Admin Dashboard (Staff, Patients, Sessions Overview)
- Manage Doctors Screens (List, Add, Edit, Deactivate)
- Manage Nurses Screens (List, Add, Edit, Deactivate)
- Manage Patients Screens (List, Add, Edit, Deactivate)
- Staff-to-Patient Assignments
- Session Scheduling (Calendar / Shift View)

---

## Part 3: AI Features

### Feature 1: Real-Time Incident Prediction and Hospital Admission Risk Assessment

> **Note:** Still under discussion and not yet finalized. Needs more research to confirm it is feasible or solvable.

- Predict Intradialytic Hypotension (IDH) events in advance
- Estimate patient risk of hospital / ICU admission from clinical trends
- Real-time risk alerts to the nurse and doctor
- Risk level display (Low / Medium / High) on session and patient screens

### Feature 2: CDSS for Renal Dosing and Adverse Drug Event (ADE) Mitigation

- Review prescribed medications against the patient's kidney function
- Flag unsafe or contraindicated dosing before it reaches the patient
- Prescription warnings shown at the time of writing a prescription
- Suggested dose adjustments for the doctor to review
- Warning history and doctor acknowledgement / override record

### Feature 3: Patient History Summarization and Interactive Doctor Q&A Assistant

- Summarize a patient's medical history
- Natural-language questions from the doctor about the patient's records
- Quick, relevant answers based on the patient's own data
- Chat-style assistant panel inside the patient profile