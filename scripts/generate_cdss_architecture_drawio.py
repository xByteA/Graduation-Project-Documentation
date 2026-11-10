#!/usr/bin/env python3
"""
Generates a humane, modular, hand-editable Draw.io (.drawio) file for the
NephroEdge / Hospital Self-Evolving CDSS system (based on Backlog v0.9.canvas).

Includes 3 Tabs in the same file:
- Tab 1: Combined Workspace (1. Simplified Layered System + 2. Modular Component & Payload Bag)
- Tab 2: Simplified Layered System (Clean Macro Architecture)
- Tab 3: Component, Feature & Sync Payload Bag (Drag-and-Drop Stencil Kit for DFD / Client / Arch diagrams)

Key Engineering Guarantees:
- ALL vertices use parent="1" (absolute canvas coordinates) so nothing ever shifts off-container.
- Single-pass XML escaping via ElementTree (raw HTML tags in Python strings -> rendered properly by Draw.io).
- Dark-mode & light-mode friendly high-contrast palette (explicit fillColor, strokeColor, fontColor).
"""

import xml.etree.ElementTree as ET
import xml.dom.minidom
import os


# =============================================================================
# STYLE PALETTES (Crisp in Draw.io Dark Mode & Light Mode)
# =============================================================================
def style_tray(fill="#0F172A", stroke="#334155"):
    return (
        f"rounded=1;whiteSpace=wrap;html=1;arcSize=4;"
        f"fillColor={fill};strokeColor={stroke};strokeWidth=2;dashed=1;dashPattern=8 4;"
        f"verticalAlign=top;align=left;spacingLeft=16;spacingTop=12;fontSize=15;fontStyle=1;fontColor=#F8FAFC;"
    )

def style_layer(fill="#111827", stroke="#38BDF8", header_color="#38BDF8"):
    return (
        f"rounded=1;whiteSpace=wrap;html=1;arcSize=6;"
        f"fillColor={fill};strokeColor={stroke};strokeWidth=2;"
        f"verticalAlign=top;align=left;spacingLeft=16;spacingTop=10;fontSize=14;fontStyle=1;fontColor={header_color};"
    )

def style_card(fill="#1E293B", stroke="#38BDF8", font="#F8FAFC", align="center", fsize=11):
    spacing = "spacingLeft=10;spacingRight=8;" if align == "left" else ""
    return (
        f"rounded=1;whiteSpace=wrap;html=1;arcSize=10;"
        f"fillColor={fill};strokeColor={stroke};fontColor={font};"
        f"strokeWidth=2;fontSize={fsize};align={align};verticalAlign=middle;{spacing}"
    )

def style_pill(fill="#0F172A", stroke="#38BDF8", font="#38BDF8"):
    return (
        f"rounded=1;whiteSpace=wrap;html=1;arcSize=50;"
        f"fillColor={fill};strokeColor={stroke};fontColor={font};"
        f"strokeWidth=1.5;fontSize=10;fontStyle=1;align=center;verticalAlign=middle;"
    )

def style_edge(color="#38BDF8", dashed=False):
    dash = "dashed=1;dashPattern=6 4;" if dashed else ""
    return (
        f"edgeStyle=orthogonalEdgeStyle;rounded=1;orthogonalLoop=1;jettySize=auto;html=1;"
        f"strokeColor={color};strokeWidth=2;fontColor=#F8FAFC;labelBackgroundColor=#0F172A;"
        f"fontSize=10;fontStyle=1;{dash}"
    )


# Color Themes mapped to Architectural Domains & Canvas Legends
THEME_CLIENT   = {"fill": "#0F293A", "stroke": "#38BDF8", "font": "#F8FAFC"}  # Cyan / Presentation
THEME_ROLE     = {"fill": "#172554", "stroke": "#60A5FA", "font": "#F8FAFC"}  # Blue / Responsibilities
THEME_SEC      = {"fill": "#2E1065", "stroke": "#C084FC", "font": "#F8FAFC"}  # Purple / Auth & Security
THEME_SYNC     = {"fill": "#064E3B", "stroke": "#34D399", "font": "#F8FAFC"}  # Emerald / Sync & Real-Time (Color 5)
THEME_RT_CDSS  = {"fill": "#0D3B2E", "stroke": "#10B981", "font": "#F8FAFC"}  # Green / Low-Compute Real-Time CDSS (Color 5)
THEME_HIGH_AI  = {"fill": "#431407", "stroke": "#FB923C", "font": "#F8FAFC"}  # Orange-Red / High-Compute AI & QAPI (Color 1)
THEME_STORE    = {"fill": "#1E1B4B", "stroke": "#818CF8", "font": "#F8FAFC"}  # Indigo / Databases & Stores
THEME_PAYLOAD  = {"fill": "#1F2937", "stroke": "#FBBF24", "font": "#FEF3C7"}  # Gold / Data & Sync Payloads


def add_box(root, cid, html_text, style, x, y, w, h):
    cell = ET.SubElement(root, 'mxCell', {
        'id': cid,
        'value': html_text,
        'style': style,
        'vertex': '1',
        'parent': '1'
    })
    ET.SubElement(cell, 'mxGeometry', {
        'x': str(x),
        'y': str(y),
        'width': str(w),
        'height': str(h),
        'as': 'geometry'
    })
    return cell


def add_arrow(root, eid, label, style, src, tgt, waypoints=None):
    edge = ET.SubElement(root, 'mxCell', {
        'id': eid,
        'value': label,
        'style': style,
        'edge': '1',
        'parent': '1',
        'source': src,
        'target': tgt
    })
    geom = ET.SubElement(edge, 'mxGeometry', {'relative': '1', 'as': 'geometry'})
    if waypoints:
        arr = ET.SubElement(geom, 'Array', {'as': 'points'})
        for px, py in waypoints:
            ET.SubElement(arr, 'mxPoint', {'x': str(px), 'y': str(py)})
    return edge


# =============================================================================
# PART 1 BUILDER: SIMPLIFIED LAYERED SYSTEM ARCHITECTURE
# =============================================================================
def build_simplified_layered_system(root, prefix="sim_", offset_x=40, offset_y=40):
    ox, oy = offset_x, offset_y

    # Title Banner
    add_box(
        root, f"{prefix}banner",
        "<b style='font-size:16px;color:#38BDF8;'>1. SIMPLIFIED LAYERED SYSTEM ARCHITECTURE (Self-Evolving CDSS)</b><br/>"
        "<span style='font-size:11px;color:#CBD5E1;'>Clean macro-level overview of the 4 system layers. Drag components from the Component Bag (Right) to build custom views.</span>",
        style_card(fill="#0F172A", stroke="#38BDF8", align="left", fsize=12),
        ox, oy, 1220, 60
    )

    # -------------------------------------------------------------------------
    # LAYER 1: PRESENTATION & ROLE RESPONSIBILITIES (y: oy + 80, h: 250)
    # -------------------------------------------------------------------------
    l1_y = oy + 80
    add_box(
        root, f"{prefix}l1_bg",
        "LAYER 1: PRESENTATION CLIENTS & CLINICAL RESPONSIBILITIES",
        style_layer(fill="#0B132B", stroke="#38BDF8", header_color="#38BDF8"),
        ox, l1_y, 1220, 240
    )

    add_box(
        root, f"{prefix}web",
        "<b>🌐 Web Portal</b><br/><hr size='1' color='#38BDF8'/>"
        "• Doctor / Nurse / Patient Comms<br/>"
        "• Remote Record Monitoring<br/>"
        "• Cloud Services Center<br/>"
        "• Heavy DB Backup Trigger",
        style_card(**THEME_CLIENT, align="left"),
        ox + 25, l1_y + 45, 220, 120
    )

    add_box(
        root, f"{prefix}mobile",
        "<b>📱 Mobile App (Bedside)</b><br/><hr size='1' color='#38BDF8'/>"
        "• Short & Long-Term Data Gathering<br/>"
        "• Offline/Online Session Persistence<br/>"
        "• Per-Session Risk Profiles<br/>"
        "• Nurse Decision Support",
        style_card(**THEME_CLIENT, align="left"),
        ox + 265, l1_y + 45, 230, 120
    )

    add_box(
        root, f"{prefix}desktop",
        "<b>🖥️ Desktop Workstation</b><br/><hr size='1' color='#38BDF8'/>"
        "• Main Dashboards (Session & History)<br/>"
        "• Session & Patient Action Centers<br/>"
        "• Direct Heavy DB Access<br/>"
        "• Offline-Capable Mode",
        style_card(**THEME_CLIENT, align="left"),
        ox + 515, l1_y + 45, 230, 120
    )

    add_box(
        root, f"{prefix}nurse_resp",
        "<b>👩‍⚕️ Nurse Responsibilities</b><br/><hr size='1' color='#60A5FA'/>"
        "• Time-Constrained Warnings<br/>"
        "• Early Symptom Intervention<br/>"
        "• Machine Config Optimization<br/>"
        "• Predictive Risk Analysis",
        style_card(**THEME_ROLE, align="left"),
        ox + 765, l1_y + 45, 205, 120
    )

    add_box(
        root, f"{prefix}doc_resp",
        "<b>👨‍⚕️ Doctor Responsibilities</b><br/><hr size='1' color='#60A5FA'/>"
        "• Patient Registry & Long-Term CDSS<br/>"
        "• Electrolyte, Acidosis & Anemia<br/>"
        "• ADE Drug Conflict Mitigation<br/>"
        "• CDSS Decision Validation",
        style_card(**THEME_ROLE, align="left"),
        ox + 990, l1_y + 45, 205, 120
    )

    # Sub-bar inside Layer 1 showing Unified Client Sync Interface
    add_box(
        root, f"{prefix}client_bus",
        "<b>Unified Client Communication & Local Persistence Bus</b> (Local SQLite WAL • Session State Cache • Real-Time Streams)",
        style_card(**THEME_SYNC),
        ox + 25, l1_y + 180, 1170, 42
    )

    # -------------------------------------------------------------------------
    # LAYER 2: GATEWAY, SECURITY, SYNC & UNIT MONITORING (y: oy + 350, h: 190)
    # -------------------------------------------------------------------------
    l2_y = oy + 350
    add_box(
        root, f"{prefix}l2_bg",
        "LAYER 2: AUTHENTICATION, MEDICAL VALIDATION, SYNC BROKER & UNIT QUALITY (QAPI)",
        style_layer(fill="#131129", stroke="#C084FC", header_color="#C084FC"),
        ox, l2_y, 1220, 185
    )

    add_box(
        root, f"{prefix}auth_mod",
        "<b>🔐 Auth, RBAC & Medical Validation</b><br/><hr size='1' color='#C084FC'/>"
        "• RBAC: Admins → Doctors → Nurses → Patients<br/>"
        "• De-Identification & Attack Surface Control<br/>"
        "• Data Integrity: Patient-Data Correlation Check",
        style_card(**THEME_SEC, align="left"),
        ox + 25, l2_y + 45, 370, 120
    )

    add_box(
        root, f"{prefix}sync_mod",
        "<b>🔄 Bi-Directional Sync & Outbox Engine</b><br/><hr size='1' color='#34D399'/>"
        "• Syncs Mobile SQLite ↔ Cloud ↔ Desktop<br/>"
        "• Session State & Offline Queue Persistence<br/>"
        "• Routes Doctor Directives & Real-Time Alerts",
        style_card(**THEME_SYNC, align="left"),
        ox + 420, l2_y + 45, 380, 120
    )

    add_box(
        root, f"{prefix}qapi_mod",
        "<b>📊 Unit Quality Score & QAPI Monitoring</b><br/><hr size='1' color='#FB923C'/>"
        "• Per-Unit Anomaly Detection & QAPI Metrics<br/>"
        "• Water Room Fault Detection & Monitoring<br/>"
        "• Staff Comms Quality & Weekly Clinical KPIs",
        style_card(**THEME_HIGH_AI, align="left"),
        ox + 825, l2_y + 45, 370, 120
    )

    # -------------------------------------------------------------------------
    # LAYER 3: PROCESSING & SELF-EVOLVING CDSS (y: oy + 565, h: 270)
    # -------------------------------------------------------------------------
    l3_y = oy + 565
    add_box(
        root, f"{prefix}l3_bg",
        "LAYER 3: PROCESSING — PATIENT RISK PROFILE & ADAPTIVE AI / ML DECISION SUPPORT",
        style_layer(fill="#091E1A", stroke="#10B981", header_color="#34D399"),
        ox, l3_y, 1220, 260
    )

    add_box(
        root, f"{prefix}risk_profile",
        "<b>🩺 Patient Risk Profile & Medical CDSS</b><br/><hr size='1' color='#10B981'/>"
        "• <b>ADE Mitigation:</b> Conflicting meds & prescription decision trees<br/>"
        "• <b>Time-Constrained Warnings:</b> Immediate session config & incidents<br/>"
        "• <b>Preventive Measures:</b> Hyperkalemia, Hyponatremia, Acidosis, Anemia, Seizure<br/>"
        "• <b>Long-Range:</b> Lab trend analysis & admission complication risk",
        style_card(**THEME_RT_CDSS, align="left"),
        ox + 25, l3_y + 45, 560, 195
    )

    add_box(
        root, f"{prefix}medgemma_box",
        "<b>🧠 MedGemma & Module Query System</b><br/><hr size='1' color='#FB923C'/>"
        "• <b>Inputs:</b> New Incident + Patient Data<br/>"
        "• <b>Query System:</b> Used Model + Input Data Row<br/>"
        "• <b>Evolution:</b> Add / Update Predictive Models",
        style_card(**THEME_HIGH_AI, align="left"),
        ox + 610, l3_y + 45, 285, 195
    )

    add_box(
        root, f"{prefix}ml_cluster",
        "<b>🤖 Expandable ML Module</b><br/><hr size='1' color='#FB923C'/>"
        "• Dynamically Expands / Shrinks Over Time<br/>"
        "• <b>ML Model 1 .. ML Model 4</b> (Parallel)<br/>"
        "• Outputs Unified <b>Prediction(s)</b><br/>"
        "• Feeds Preventive & Predictive CDSS",
        style_card(**THEME_HIGH_AI, align="left"),
        ox + 915, l3_y + 45, 280, 195
    )

    # -------------------------------------------------------------------------
    # LAYER 4: BASE INFRASTRUCTURE, STORES & DEVMLOPS (y: oy + 855, h: 250)
    # -------------------------------------------------------------------------
    l4_y = oy + 855
    add_box(
        root, f"{prefix}l4_bg",
        "LAYER 4: BASE INFRASTRUCTURE — CRUD CONTROLLERS, CLINICAL STORES, DATA LAKE & DEVMLOPS",
        style_layer(fill="#11112C", stroke="#818CF8", header_color="#A5B4FC"),
        ox, l4_y, 1220, 240
    )

    add_box(
        root, f"{prefix}crud_box",
        "<b>⚙️ Staff & Patient CRUD</b><br/><hr size='1' color='#818CF8'/>"
        "• <b>Patients CRUD</b> (Core Registry)<br/>"
        "• <b>Doctors CRUD</b> & <b>Nurses CRUD</b><br/>"
        "• Collective Staff & Unit Data<br/>"
        "• Unit Analysis Record (Quality Store)",
        style_card(**THEME_STORE, align="left"),
        ox + 25, l4_y + 45, 360, 175
    )

    add_box(
        root, f"{prefix}fhir_lake",
        "<b>🗄️ Clinical Stores & Medication Data Lake</b><br/><hr size='1' color='#818CF8'/>"
        "• <b>Patients FHIR Record</b> → Patient Store & Med History<br/>"
        "• <b>Medication Pool / Data Lake</b> → Collective Patient Records<br/>"
        "• <b>Patient Analysis Store</b> (Longitudinal Analytics)<br/>"
        "• Real-Time Operational DB + Heavy Analytical DB",
        style_card(**THEME_STORE, align="left"),
        ox + 410, l4_y + 45, 440, 175
    )

    add_box(
        root, f"{prefix}devmlops_box",
        "<b>☁️ AI/ML DevMLOps & Backups</b><br/><hr size='1' color='#FB923C'/>"
        "• <b>AI/ML DevMLOps Infrastructure</b><br/>"
        "• Continuous Model Retraining (Time-Skip)<br/>"
        "• Heavy DB Automated Backups & PITR<br/>"
        "• Cloud Services Center",
        style_card(**THEME_HIGH_AI, align="left"),
        ox + 875, l4_y + 45, 320, 175
    )

    # -------------------------------------------------------------------------
    # CLEAN MACRO ARROWS BETWEEN LAYERS (Minimal, Non-Overlapping)
    # -------------------------------------------------------------------------
    add_arrow(root, f"{prefix}e1", "Auth & Correlation", style_edge("#C084FC"), f"{prefix}client_bus", f"{prefix}auth_mod")
    add_arrow(root, f"{prefix}e2", "Bi-Directional Sync", style_edge("#34D399"), f"{prefix}client_bus", f"{prefix}sync_mod")
    add_arrow(root, f"{prefix}e3", "Unit & KPI Telemetry", style_edge("#FB923C"), f"{prefix}client_bus", f"{prefix}qapi_mod")

    add_arrow(root, f"{prefix}e4", "Validated Session & Patient Stream", style_edge("#10B981"), f"{prefix}sync_mod", f"{prefix}risk_profile")
    add_arrow(root, f"{prefix}e5", "Incidents & Patient Data", style_edge("#FB923C"), f"{prefix}sync_mod", f"{prefix}medgemma_box")
    add_arrow(root, f"{prefix}e6", "Query & Model Selection", style_edge("#FB923C"), f"{prefix}medgemma_box", f"{prefix}ml_cluster")

    add_arrow(root, f"{prefix}e7", "CRUD Operations", style_edge("#818CF8"), f"{prefix}auth_mod", f"{prefix}crud_box")
    add_arrow(root, f"{prefix}e8", "Read/Write FHIR & Lake", style_edge("#818CF8"), f"{prefix}risk_profile", f"{prefix}fhir_lake")
    add_arrow(root, f"{prefix}e9", "Retraining & Model Updates", style_edge("#FB923C", dashed=True), f"{prefix}devmlops_box", f"{prefix}ml_cluster")


# =============================================================================
# PART 2 BUILDER: MODULAR COMPONENT, FEATURE & PAYLOAD BAG (STENCIL KIT)
# =============================================================================
def build_component_bag(root, prefix="bag_", offset_x=1340, offset_y=40):
    bx, by = offset_x, offset_y

    # Bag Header Banner
    add_box(
        root, f"{prefix}header",
        "<b style='font-size:16px;color:#FBBF24;'>2. MODULAR COMPONENT, FEATURE & SYNC PAYLOAD BAG (Drag & Drop Kit)</b><br/>"
        "<span style='font-size:11px;color:#CBD5E1;'>Every block below is an independent, self-contained card. Copy (Ctrl+C / Ctrl+D) or drag any block to wire up custom DFDs, Client diagrams, or Architecture views without re-typing.</span>",
        style_card(fill="#0F172A", stroke="#FBBF24", align="left", fsize=12),
        bx, by, 1920, 60
    )

    # =========================================================================
    # TRAY A: READY-TO-USE SYNC & DATA PAYLOADS (What is actually flowing!)
    # =========================================================================
    ta_y = by + 80
    add_box(
        root, f"{prefix}tray_a",
        "📦 BAG A: SYNC & DATA FLOW PAYLOADS (Drop between modules or on arrows so you never re-type what is synced)",
        style_tray(fill="#18181B", stroke="#FBBF24"),
        bx, ta_y, 1920, 290
    )

    payloads = [
        ("pay_doc_sync", "<b>🔄 [Sync Payload] Doctor ↔ Sync Module</b><hr size='1' color='#FBBF24'/>"
         "• <b>Doctor → Sync:</b> Prescriptions, UF/Dialysate Orders, Excuse Approvals, CDSS Validations<br/>"
         "• <b>Sync → Doctor:</b> Live Session States, Critical Alerts, Lab Trends, Registry Updates"),
        ("pay_nurse_sync", "<b>🔄 [Sync Payload] Nurse Mobile ↔ Sync Module</b><hr size='1' color='#FBBF24'/>"
         "• <b>Nurse → Sync:</b> Pre/Post Weight, BP (SBP/DBP/MAP), SpO2, Temp, eMAR Δt, Incidents<br/>"
         "• <b>Sync → Nurse:</b> Assigned Patient Queue, Doctor Directives, Session Config, Warnings"),
        ("pay_desk_db", "<b>🔄 [Sync Payload] Desktop ↔ Heavy DB & Cache</b><hr size='1' color='#FBBF24'/>"
         "• <b>Reads:</b> Longitudinal History (140+ Sessions), FHIR Records, Medication Pool, Unit KPIs<br/>"
         "• <b>Writes:</b> Master Care Plans, Schedule Overrides, Local Offline Cache Sync"),
        ("pay_ai_in", "<b>📥 [Data Payload] Input Data Row → AI / MedGemma</b><hr size='1' color='#FBBF24'/>"
         "• <b>Input Vector:</b> Patient Data + New Incident Flag + Active Vitals + Recent Labs<br/>"
         "• <b>Query Meta:</b> Used Model ID, Time-Skip Window, Clinical Context Prompt"),
        ("pay_ai_out", "<b>📤 [Data Payload] CDSS / AI → Clinical Interfaces</b><hr size='1' color='#FBBF24'/>"
         "• <b>Outputs:</b> Prediction(s), IDH Risk %, Top 3 TreeSHAP Drivers, ADE Conflict Alerts<br/>"
         "• <b>Actions:</b> 1-Tap Corrective Suggestions (Reduce UF, Cool Dialysate, Saline Bolus)"),
        ("pay_archive", "<b>💾 [Data Payload] Session End → Heavy DB & Backup</b><hr size='1' color='#FBBF24'/>"
         "• <b>Validated Bundle:</b> Full Session Flowsheet, eMAR Log, Resolved Incidents<br/>"
         "• <b>Targets:</b> Patients FHIR Record, Patient Store, Med History, PITR Cold Backup"),
    ]

    for idx, (pid, ptext) in enumerate(payloads):
        col = idx % 3
        row = idx // 3
        px = bx + 20 + col * 630
        py = ta_y + 45 + row * 95
        add_box(root, f"{prefix}{pid}", ptext, style_card(**THEME_PAYLOAD, align="left", fsize=10), px, py, 610, 82)

    # Compact Arrow Chips Row inside Tray A
    chips = [
        "💊 Prescriptions & ADE", "🩺 Vitals (BP/SpO2/Temp)", "⚖️ Dry & Arrival Weight",
        "💉 eMAR & Δt Time-Gap", "📋 Session Config (Qb/Qd/UF)", "🚨 Incident & Complication",
        "🧬 Patient FHIR Record", "🧪 Lab Panel & Electrolytes", "🤖 ML Prediction(s)",
        "🧠 MedGemma Prompt/Plan", "💧 Water Room & QAPI", "🔐 Auth Token & RBAC"
    ]
    for idx, ctext in enumerate(chips):
        cx = bx + 20 + idx * 157
        cy = ta_y + 240
        add_box(root, f"{prefix}chip_{idx}", ctext, style_pill(fill="#27272A", stroke="#FBBF24", font="#FDE68A"), cx, cy, 148, 32)

    # =========================================================================
    # TRAY B: PRESENTATION CLIENTS & ROLE RESPONSIBILITIES (Canvas Exact)
    # =========================================================================
    tb_y = ta_y + 310
    add_box(
        root, f"{prefix}tray_b",
        "🖥️ BAG B: PRESENTATION CLIENTS & ROLE RESPONSIBILITIES (Web, Mobile, Desktop, Nurse & Doctor Modules)",
        style_tray(fill="#0B132B", stroke="#38BDF8"),
        bx, tb_y, 1920, 320
    )

    # Web Column
    add_box(root, f"{prefix}web_root", "<b>🌐 Web Client</b><br/>(Presentation Module)", style_card(**THEME_CLIENT), bx + 20, tb_y + 45, 280, 50)
    add_box(root, f"{prefix}web_comms", "<b>Patient / Nurse / Doctor Comms</b><br/>Mainly for inter-role communication", style_card(**THEME_CLIENT, fsize=10), bx + 20, tb_y + 105, 280, 45)
    add_box(root, f"{prefix}web_doc_mon", "<b>Doctor Comms & Remote Monitoring</b><br/>Crucial for remote patient record review", style_card(**THEME_CLIENT, fsize=10), bx + 20, tb_y + 160, 280, 45)
    add_box(root, f"{prefix}web_cloud", "<b>Cloud Services Center</b><br/>Web-hosted cloud management hub", style_card(**THEME_CLIENT, fsize=10), bx + 20, tb_y + 215, 135, 45)
    add_box(root, f"{prefix}web_backup", "<b>Heavy DB Backups</b><br/>Backup management", style_card(**THEME_CLIENT, fsize=10), bx + 165, tb_y + 215, 135, 45)
    add_box(root, f"{prefix}web_vuln", "⚠️ <b>Highly Vulnerable</b> (Requires Attack Surface Control)", style_pill(fill="#450A0A", stroke="#F87171", font="#FCA5A5"), bx + 20, tb_y + 270, 280, 32)

    # Mobile Column
    add_box(root, f"{prefix}mob_root", "<b>📱 Mobile Client</b><br/>(Bedside Handheld Module)", style_card(**THEME_CLIENT), bx + 325, tb_y + 45, 300, 50)
    add_box(root, f"{prefix}mob_gather", "<b>Data Gathering</b><br/>• Short-Term (Hourly session vitals)<br/>• Long-Term (Cross-session tracking)", style_card(**THEME_CLIENT, align="left", fsize=10), bx + 325, tb_y + 105, 300, 55)
    add_box(root, f"{prefix}mob_online", "<b>Online / Offline Capabilities</b><br/>• Data Saving (Local SQLite)<br/>• Session State Persistence", style_card(**THEME_SYNC, align="left", fsize=10), bx + 325, tb_y + 170, 300, 55)
    add_box(root, f"{prefix}mob_risk", "<b>Per-Session Risk Profiles</b>", style_card(**THEME_CLIENT, fsize=10), bx + 325, tb_y + 235, 145, 38)
    add_box(root, f"{prefix}mob_ncdss", "<b>Nurse Decision Support</b>", style_card(**THEME_CLIENT, fsize=10), bx + 480, tb_y + 235, 145, 38)
    add_box(root, f"{prefix}mob_comm", "<b>Mainly for Bedside Communication</b>", style_pill(fill="#0F293A", stroke="#38BDF8", font="#7DD3FC"), bx + 325, tb_y + 280, 300, 26)

    # Desktop Column
    add_box(root, f"{prefix}desk_root", "<b>🖥️ Desktop Client</b><br/>(Workstation Module)", style_card(**THEME_CLIENT), bx + 650, tb_y + 45, 320, 50)
    add_box(root, f"{prefix}desk_dash", "<b>Main Dashboards</b><br/>• <b>Session State</b> (Live ward tracking)<br/>• <b>Patient Risk Profile</b> (Per-Session & Per-History)", style_card(**THEME_CLIENT, align="left", fsize=10), bx + 650, tb_y + 105, 320, 60)
    add_box(root, f"{prefix}desk_act", "<b>Main Action & Analysis Center</b><br/>• <b>Session Action Center</b><br/>• <b>Patient Action Center</b>", style_card(**THEME_CLIENT, align="left", fsize=10), bx + 650, tb_y + 175, 320, 55)
    add_box(root, f"{prefix}desk_hdb", "<b>Access to Main Heavy DB</b>", style_card(**THEME_STORE, fsize=10), bx + 650, tb_y + 240, 155, 40)
    add_box(root, f"{prefix}desk_off", "<b>May Be Offline</b> (Local cache)", style_card(**THEME_SYNC, fsize=10), bx + 815, tb_y + 240, 155, 40)

    # Nurse Responsibilities Column
    add_box(root, f"{prefix}n_resp_root", "<b>👩‍⚕️ Nurses Decision Support System</b><br/>(Nurse Responsibilities Group)", style_card(**THEME_ROLE), bx + 995, tb_y + 45, 420, 50)
    add_box(root, f"{prefix}n_resp_1", "<b>Time-Constrained Warnings</b><br/>Immediate bedside alerts & eMAR timers", style_card(**THEME_ROLE, fsize=10), bx + 995, tb_y + 105, 205, 60)
    add_box(root, f"{prefix}n_resp_2", "<b>Early Symptom-Based Intervention</b><br/>Rapid bedside protocol execution", style_card(**THEME_ROLE, fsize=10), bx + 1210, tb_y + 105, 205, 60)
    add_box(root, f"{prefix}n_resp_3", "<b>Predictive Risk Analysis</b><br/>Session collapse & trend warnings", style_card(**THEME_ROLE, fsize=10), bx + 995, tb_y + 175, 205, 60)
    add_box(root, f"{prefix}n_resp_4", "<b>Machine Config Optimization</b><br/>Dialysate temp, UF rate & flow tuning", style_card(**THEME_ROLE, fsize=10), bx + 1210, tb_y + 175, 205, 60)

    # Doctor Responsibilities Column
    add_box(root, f"{prefix}d_resp_root", "<b>👨‍⚕️ Doctor Responsibilities (For Doctor)</b><br/>(Long-Term & Medical Decision Support)", style_card(**THEME_ROLE), bx + 1440, tb_y + 45, 460, 50)
    add_box(root, f"{prefix}d_resp_reg", "<b>Patient Registry</b><br/>Onboarding & master chart", style_card(**THEME_ROLE, fsize=10), bx + 1440, tb_y + 105, 145, 55)
    add_box(root, f"{prefix}d_resp_lt", "<b>Long-Term CDSS</b><br/>ADE + Decision Validation", style_card(**THEME_ROLE, fsize=10), bx + 1595, tb_y + 105, 150, 55)
    add_box(root, f"{prefix}d_resp_val", "<b>Decision Validation</b><br/>Physician sign-off / override", style_card(**THEME_ROLE, fsize=10), bx + 1755, tb_y + 105, 145, 55)
    add_box(root, f"{prefix}d_resp_elec", "<b>Electrolyte & Acidosis Control</b><br/>Hyperkalemia, Hyponatremia, Hypermagnesemia, Hypercalcemia, Metabolic Acidosis", style_card(**THEME_ROLE, fsize=10), bx + 1440, tb_y + 170, 225, 65)
    add_box(root, f"{prefix}d_resp_adm", "<b>Dialysis Complications → Admission</b><br/>Long-range hospitalization risk", style_card(**THEME_ROLE, fsize=10), bx + 1675, tb_y + 170, 225, 65)
    add_box(root, f"{prefix}d_resp_chr", "<b>Chronic Disease Management</b>", style_card(**THEME_ROLE, fsize=10), bx + 1440, tb_y + 245, 225, 40)
    add_box(root, f"{prefix}d_resp_ane", "<b>Anemia Control</b> (Hb / EPO / Iron)", style_card(**THEME_ROLE, fsize=10), bx + 1675, tb_y + 245, 225, 40)

    # =========================================================================
    # TRAY C: AUTH, SECURITY, SYNC & UNIT QUALITY MODULES
    # =========================================================================
    tc_y = tb_y + 340
    add_box(
        root, f"{prefix}tray_c",
        "🔐 BAG C: AUTHENTICATION, SECURITY, SYNCING & UNIT QUALITY MONITORING MODULES",
        style_tray(fill="#131129", stroke="#C084FC"),
        bx, tc_y, 945, 280
    )

    add_box(root, f"{prefix}sec_ins", "<b>🛡️ Security Insurance Root</b><br/>Master Security & Validation Gate", style_card(**THEME_SEC), bx + 20, tc_y + 45, 280, 50)
    add_box(root, f"{prefix}sec_auth", "<b>Authorization & Authentication Control</b><br/>RBAC Chain: <b>Admins → Doctors → Nurses → Patients</b>", style_card(**THEME_SEC, fsize=10), bx + 20, tc_y + 105, 280, 50)
    add_box(root, f"{prefix}sec_deid", "<b>De-Identification Module</b><br/>Anonymizes patient PII for analytics/ML", style_card(**THEME_SEC, fsize=10), bx + 20, tc_y + 165, 280, 45)
    add_box(root, f"{prefix}sec_atk", "<b>Attack Surface Control</b><br/>Perimeter protection for Web/Cloud", style_card(**THEME_SEC, fsize=10), bx + 20, tc_y + 220, 280, 45)

    add_box(root, f"{prefix}sec_int", "<b>✅ Medical Data Integrity Validator</b><br/><i>\"Does this data correlate to this particular patient?\"</i><br/>Prevents wrong-patient record injection", style_card(**THEME_SEC, fsize=10), bx + 320, tc_y + 45, 290, 75)
    add_box(root, f"{prefix}sync_hub", "<b>🔄 Bi-Directional Sync & Outbox Module</b><br/>• Local SQLite WAL ↔ Cloud Firestore<br/>• Session State Persistence & Delta Sync<br/>• Offline Queue & Conflict Resolution", style_card(**THEME_SYNC, align="left", fsize=10), bx + 320, tc_y + 130, 290, 80)
    add_box(root, f"{prefix}roles_strip", "<b>RBAC Chips:</b> [Admin] [Doctor] [Nurse] [Patient]", style_pill(fill="#2E1065", stroke="#C084FC", font="#E9D5FF"), bx + 320, tc_y + 225, 290, 35)

    # Unit Quality Score & Monitoring inside Tray C
    add_box(root, f"{prefix}qapi_root", "<b>📊 Per-Unit Anomaly Detection</b><br/>(Unit Quality Score & Monitoring Root)", style_card(**THEME_HIGH_AI), bx + 630, tc_y + 45, 295, 50)
    add_box(root, f"{prefix}qapi_water", "<b>💧 Water Room Fault Detection</b><br/>RO conductivity, pressure & endotoxin monitoring", style_card(**THEME_RT_CDSS, fsize=10), bx + 630, tc_y + 105, 295, 48)
    add_box(root, f"{prefix}qapi_met", "<b>📈 QAPI Metrics Engine</b><br/>Quality Assurance & Performance Improvement", style_card(**THEME_HIGH_AI, fsize=10), bx + 630, tc_y + 163, 295, 45)
    add_box(root, f"{prefix}qapi_comm", "<b>💬 Staff Comms Quality → Weekly KPIs</b><br/>Tracks handoff latency & weekly clinical KPIs", style_card(**THEME_RT_CDSS, fsize=10), bx + 630, tc_y + 218, 295, 48)

    # =========================================================================
    # TRAY D: PATIENT RISK PROFILE & MEDICAL CDSS MODULES
    # =========================================================================
    add_box(
        root, f"{prefix}tray_d",
        "🩺 BAG D: PATIENT RISK PROFILE & MEDICAL DECISION SUPPORT MODULES",
        style_tray(fill="#091E1A", stroke="#10B981"),
        bx + 975, tc_y, 945, 280
    )

    dx = bx + 995
    add_box(root, f"{prefix}mdss_core", "<b>⚕️ Medical Decision Support System (MDSS)</b><br/>Core Clinical Rules & Prescription Support Router", style_card(**THEME_RT_CDSS), dx, tc_y + 45, 300, 50)
    add_box(root, f"{prefix}mdss_ade", "<b>💊 Adverse Drug Events (ADE) Mitigation</b><br/>Detects conflicting medications & nephrotoxic pairs", style_card(**THEME_RT_CDSS, fsize=10), dx, tc_y + 105, 300, 48)
    add_box(root, f"{prefix}mdss_tree", "<b>🌳 Prescription & Algorithmic Warnings</b><br/>Decision-tree viable clinical rule engine", style_card(**THEME_RT_CDSS, fsize=10), dx, tc_y + 163, 300, 45)
    add_box(root, f"{prefix}mdss_psup", "<b>📝 Prescription Support Module</b><br/>Dosing & dialyzer clearance guidance", style_card(**THEME_RT_CDSS, fsize=10), dx, tc_y + 218, 300, 48)

    add_box(root, f"{prefix}mdss_time", "<b>⏱️ Time-Constrained Warnings</b><br/>Real-time bedside threshold triggers", style_card(**THEME_RT_CDSS), dx + 315, tc_y + 45, 285, 50)
    add_box(root, f"{prefix}mdss_imm", "<b>⚡ Immediate Session Config</b><br/>Dynamic UF, Qb, Qd & dialysate temp tuning", style_card(**THEME_RT_CDSS, fsize=10), dx + 315, tc_y + 105, 285, 48)
    add_box(root, f"{prefix}mdss_inc", "<b>🚨 Incident Management</b><br/>1-tap complication logging & bolus/cooling actions", style_card(**THEME_RT_CDSS, fsize=10), dx + 315, tc_y + 163, 285, 45)
    add_box(root, f"{prefix}mdss_lab", "<b>🔬 Lab Results Trend Analysis</b><br/>Longitudinal biomarker drift detection (High Compute)", style_card(**THEME_HIGH_AI, fsize=10), dx + 315, tc_y + 218, 285, 48)

    add_box(root, f"{prefix}mdss_chr", "<b>📅 Chronic Disease Management (Long-Range)</b><br/>Longitudinal progression & comorbidity tracking", style_card(**THEME_HIGH_AI), dx + 615, tc_y + 45, 290, 50)
    add_box(root, f"{prefix}mdss_comp", "<b>🏥 Dialysis Complications → Admission</b><br/>Long-range hospitalization risk predictor", style_card(**THEME_RT_CDSS, fsize=10), dx + 615, tc_y + 105, 290, 48)
    add_box(root, f"{prefix}mdss_prev", "<b>🛡️ Preventive Measures & Active Mitigation</b><br/>Hyperkalemia, Hyponatremia, Hypermagnesemia, Hypercalcemia, Metabolic Acidosis, Anemia, Seizure", style_card(**THEME_RT_CDSS, align="left", fsize=10), dx + 615, tc_y + 163, 290, 103)

    # =========================================================================
    # TRAY E: ADAPTIVE AI, MEDGEMMA & EXPANDABLE ML MODULES
    # =========================================================================
    te_y = tc_y + 300
    add_box(
        root, f"{prefix}tray_e",
        "🧠 BAG E: ADAPTIVE PREVENTIVE & PREDICTIVE AI (MedGemma, Query System & Expandable ML)",
        style_tray(fill="#271206", stroke="#FB923C"),
        bx, te_y, 945, 260
    )

    add_box(root, f"{prefix}ai_in_inc", "<b>📥 Input: New Incident</b>", style_card(**THEME_HIGH_AI, fsize=10), bx + 20, te_y + 45, 140, 40)
    add_box(root, f"{prefix}ai_in_pat", "<b>📥 Input: Patient Data</b>", style_card(**THEME_HIGH_AI, fsize=10), bx + 170, te_y + 45, 140, 40)
    add_box(root, f"{prefix}ai_medgemma", "<b>🧠 MedGemma Engine</b><br/>Clinical LLM Orchestrator & Medical Reasoner", style_card(**THEME_HIGH_AI), bx + 20, te_y + 95, 290, 55)
    add_box(root, f"{prefix}ai_add_mod", "<b>➕ Add / Update Predictive or Preventive Model</b><br/>Dynamic model lifecycle controller", style_card(**THEME_HIGH_AI, fsize=10), bx + 20, te_y + 160, 290, 45)
    add_box(root, f"{prefix}ai_pred_out", "<b>🎯 Prediction(s) Output</b><br/>Unified risk scores & preventive alerts", style_card(**THEME_HIGH_AI), bx + 20, te_y + 212, 290, 38)

    add_box(root, f"{prefix}ai_qsys", "<b>🔍 Module Query System</b><br/>• <b>Used Model</b> (Active model selector)<br/>• <b>Input Data Row</b> (Feature vector)<br/>• <b>Input Formatter</b> (Normalized tensor)", style_card(**THEME_SYNC, align="left", fsize=10), bx + 325, te_y + 45, 280, 105)
    add_box(root, f"{prefix}ai_ml_cont", "<b>📦 Machine Learning Module Container</b><br/><i>(Can expand or shrink over time)</i>", style_card(**THEME_HIGH_AI, fsize=10), bx + 325, te_y + 160, 280, 90)

    add_box(root, f"{prefix}ai_m1", "<b>🤖 ML Model 1</b><br/>(IDH Collapse / SHAP)", style_card(**THEME_HIGH_AI, fsize=10), bx + 620, te_y + 45, 145, 95)
    add_box(root, f"{prefix}ai_m2", "<b>🤖 ML Model 2</b><br/>(Lab Trend Anomaly)", style_card(**THEME_HIGH_AI, fsize=10), bx + 780, te_y + 45, 145, 95)
    add_box(root, f"{prefix}ai_m3", "<b>🤖 ML Model 3</b><br/>(Admission Risk)", style_card(**THEME_HIGH_AI, fsize=10), bx + 620, te_y + 155, 145, 95)
    add_box(root, f"{prefix}ai_m4", "<b>🤖 ML Model 4</b><br/>(Anemia / ESA Dosing)", style_card(**THEME_HIGH_AI, fsize=10), bx + 780, te_y + 155, 145, 95)

    # =========================================================================
    # TRAY F: BASE INFRASTRUCTURE, CRUD, STORES, FHIR LAKE & BACKUPS
    # =========================================================================
    add_box(
        root, f"{prefix}tray_f",
        "🗄️ BAG F: BASE INFRASTRUCTURE, CRUD CONTROLLERS, CLINICAL STORES, DATA LAKE & DEVMLOPS",
        style_tray(fill="#11112C", stroke="#818CF8"),
        bx + 975, te_y, 945, 260
    )

    fx = bx + 995
    add_box(root, f"{prefix}inf_root", "<b>🏗️ Main Infrastructure</b>", style_card(**THEME_STORE), fx, te_y + 45, 200, 42)
    add_box(root, f"{prefix}crud_pat", "<b>Patients CRUD</b> (Real-Time)", style_card(**THEME_SYNC, fsize=10), fx, te_y + 95, 200, 36)
    add_box(root, f"{prefix}crud_doc", "<b>Doctors CRUD</b>", style_card(**THEME_STORE, fsize=10), fx, te_y + 138, 95, 36)
    add_box(root, f"{prefix}crud_nur", "<b>Nurses CRUD</b>", style_card(**THEME_STORE, fsize=10), fx + 105, te_y + 138, 95, 36)
    add_box(root, f"{prefix}st_staff", "<b>Collective Staff & Unit Data</b>", style_card(**THEME_SYNC, fsize=10), fx, te_y + 182, 200, 34)
    add_box(root, f"{prefix}st_uana", "<b>Unit Analysis Record</b> (Quality Store)", style_card(**THEME_STORE, fsize=10), fx, te_y + 222, 200, 32)

    add_box(root, f"{prefix}st_fhir", "<b>🧬 Patients FHIR Record</b><br/>Standardized clinical record", style_card(**THEME_SYNC, fsize=10), fx + 215, te_y + 45, 220, 48)
    add_box(root, f"{prefix}st_pstore", "<b>🗄️ Patient Store</b><br/>Operational patient DB", style_card(**THEME_STORE, fsize=10), fx + 215, te_y + 103, 220, 45)
    add_box(root, f"{prefix}st_mhist", "<b>💊 Patient Medication History</b><br/>Per-patient longitudinal eMAR", style_card(**THEME_STORE, fsize=10), fx + 215, te_y + 158, 220, 45)
    add_box(root, f"{prefix}st_sqlite", "<b>📱 Local SQLite Edge DB</b><br/>Offline-first bedside store", style_card(**THEME_SYNC, fsize=10), fx + 215, te_y + 212, 220, 42)

    add_box(root, f"{prefix}st_mpool", "<b>🌊 Patients Medication Pool / Data Lake</b><br/>Multi-patient drug & interaction lake", style_card(**THEME_SYNC, fsize=10), fx + 450, te_y + 45, 235, 48)
    add_box(root, f"{prefix}st_coll", "<b>📚 Collective Patient Records</b><br/>Population-wide clinical warehouse", style_card(**THEME_STORE, fsize=10), fx + 450, te_y + 103, 235, 45)
    add_box(root, f"{prefix}st_pana", "<b>📊 Patient Analysis Store</b><br/>Processed analytical feature store", style_card(**THEME_STORE, fsize=10), fx + 450, te_y + 158, 235, 45)
    add_box(root, f"{prefix}st_fstore", "<b>🔥 Cloud Firestore (Real-Time)</b><br/>Live ward & directive sync store", style_card(**THEME_SYNC, fsize=10), fx + 450, te_y + 212, 235, 42)

    add_box(root, f"{prefix}inf_mlops", "<b>🚀 AI/ML DevMLOps Infrastructure</b><br/><i>(Time-Skip Batch Compute)</i><br/>Retraining, registry & drift monitor", style_card(**THEME_HIGH_AI, fsize=10), fx + 700, te_y + 45, 205, 80)
    add_box(root, f"{prefix}inf_bkp", "<b>💾 Heavy DB Backup & PITR</b><br/>Encrypted snapshots & cold buckets", style_card(**THEME_STORE, fsize=10), fx + 700, te_y + 135, 205, 50)
    add_box(root, f"{prefix}leg_hi", "🔴 <b>High Compute • Not Real-Time</b>", style_pill(fill="#431407", stroke="#FB923C", font="#FDBA74"), fx + 700, te_y + 195, 205, 26)
    add_box(root, f"{prefix}leg_lo", "🟢 <b>Low Compute • Real-Time</b>", style_pill(fill="#064E3B", stroke="#34D399", font="#6EE7B7"), fx + 700, te_y + 228, 205, 26)


def create_diagram_page(mxfile, page_id, page_name, page_w=3400, page_h=1400):
    diag = ET.SubElement(mxfile, 'diagram', {'id': page_id, 'name': page_name})
    model = ET.SubElement(diag, 'mxGraphModel', {
        'dx': '1800', 'dy': '1100', 'grid': '1', 'gridSize': '10',
        'guides': '1', 'tooltips': '1', 'connect': '1', 'arrows': '1',
        'fold': '1', 'page': '1', 'pageScale': '1',
        'pageWidth': str(page_w), 'pageHeight': str(page_h),
        'math': '0', 'shadow': '0'
    })
    root = ET.SubElement(model, 'root')
    ET.SubElement(root, 'mxCell', {'id': '0'})
    ET.SubElement(root, 'mxCell', {'id': '1', 'parent': '0'})
    return root


def generate_drawio_file():
    mxfile = ET.Element('mxfile', {
        'host': 'Electron',
        'modified': '2026-11-03T00:15:00.000Z',
        'agent': 'Antigravity Architect',
        'version': '24.0.0',
        'type': 'device'
    })

    # TAB 1: Combined Side-by-Side (1. Simplified Layered System + 2. Component & Payload Bag)
    root_combined = create_diagram_page(mxfile, 'tab-combined', '1. System + Component Bag (All-in-One)', 3350, 1300)
    build_simplified_layered_system(root_combined, prefix="c_sim_", offset_x=40, offset_y=40)
    build_component_bag(root_combined, prefix="c_bag_", offset_x=1320, offset_y=40)

    # TAB 2: Standalone Simplified Layered System
    root_layered = create_diagram_page(mxfile, 'tab-layered', '2. Simplified Layered System Only', 1350, 1200)
    build_simplified_layered_system(root_layered, prefix="l_sim_", offset_x=40, offset_y=40)

    # TAB 3: Component Bag + Blank Hand-Drawing Workspace
    root_bag = create_diagram_page(mxfile, 'tab-bag', '3. Component Bag + Hand-Drawing Canvas', 3400, 1300)
    add_box(
        root_bag, "ws_canvas_frame",
        "✏️ MY CUSTOM DIAGRAM WORKSPACE (Drag or Duplicate blocks from the Component Bag on the right into this space)",
        style_tray(fill="#090D16", stroke="#38BDF8"),
        40, 40, 1300, 1180
    )
    build_component_bag(root_bag, prefix="b_bag_", offset_x=1380, offset_y=40)

    rough = ET.tostring(mxfile, 'utf-8')
    parsed = xml.dom.minidom.parseString(rough)
    return parsed.toprettyxml(indent="  ")


if __name__ == '__main__':
    xml_out = generate_drawio_file()

    paths = [
        r"D:\Study\Interview Tips\Sync study sheet\Projects\Hospital system\Hospital_CDSS_Architecture.drawio",
        r"d:\Study\Programming\Projects\Grad_project_landing\docs\architecture\Hospital_CDSS_Architecture.drawio"
    ]
    for p in paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(xml_out)
        print(f"Written: {p} ({len(xml_out)} bytes)")
