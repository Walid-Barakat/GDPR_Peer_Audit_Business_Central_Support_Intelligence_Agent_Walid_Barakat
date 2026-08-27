from __future__ import annotations

import argparse
import html
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    LongTable,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
STEM = "Complete_GDPR_Peer_Audit_Report_Nuno_Almeida_Business_Central_Support_Agent_Walid_Barakat"
PDF_PATH = ROOT / f"{STEM}.pdf"
HTML_PATH = ROOT / f"{STEM}.html"
SHORT_PDF = "04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.pdf"
PROJECT_URL = "https://github.com/XPD-Nuno/business-central-support-intelligence-agent"


EVIDENCE = [
    ("E1", "Supplied project README", "Python architecture with agents, LangGraph, RAG, tools, typed models, reporting, and n8n.", "Architectural scaffold rather than the one-page processing brief required by the lab."),
    ("E2", "Opening presentation architecture", "Agent 1 intake, Agent 2 investigation, Pinecone RAG, and human-consultant output.", "Presentation evidence, not a production configuration export."),
    ("E3", "Enterprise-knowledge ingestion", "Separate Gradio upload of Markdown/text files into approved corpus categories.", "Does not prove that documents contain no personal data or that deletion reaches vectors and backups."),
    ("E4", "Dynamics 365 support intake", "Customer enters a request and Agent 1 asks clarifying questions before creating a structured ticket.", "Exact fields, authentication, notice, scale, and production settings are not demonstrated."),
    ("E5", "One-way glass wall", "Agent 1 output is stored as static JSON before Agent 2 reads it.", "Correction, restriction, retention, encryption, and erasure behaviour are not demonstrated."),
    ("E6", "Automated investigation", "Agent 2 uses tools and RAG to create an investigation report.", "Model provider, prompt retention, training settings, and model region are not established."),
    ("E7", "n8n delivery design", "Reports may route to email, Jira, ServiceNow, and Microsoft Teams.", "Enabled destinations, recipients, access controls, tenant regions, and deletion propagation are not proved."),
    ("E8", "Repository and discussion", "A discussed revision reports 58 passing tests.", "Passing tests do not establish GDPR lawfulness or complete production controls."),
    ("E9", "Intake guardrails", "Questions reject passwords, card data, social-security numbers, tokens, and similar secrets; demonstrations use fictional or replaced identifiers.", "Supports prototype minimisation, not a complete production necessity assessment."),
    ("E10", "Consultant review", "The investigation report is routed to a human consultant and no direct consequential action is shown.", "No authenticated accept/reject gate, override record, or technical block before downstream action is demonstrated."),
]

PERSONAL_DATA = [
    ("Identity and account identifiers", "Dynamics 365/support portal", "Authenticate and associate the case", "Normally no", "Likely, exact fields unconfirmed"),
    ("Support request and conversation", "Customer free text and Agent 1 dialogue", "Understand and structure the request", "Possible or inferable", "Confirmed category"),
    ("Attachments, logs, errors, transaction references", "Customer or connected system", "Diagnose the issue", "Possible", "Exact scope not supplied"),
    ("Structured ticket and extracted entities", "Agent 1", "Validate and hand off", "Inherits source sensitivity", "Demonstrated"),
    ("Static intake JSON", "Agent 1/file store", "Audit trail and Agent 2 input", "Inherits source sensitivity", "Demonstrated design"),
    ("Documents, chunks, embeddings, metadata", "Gradio and Pinecone", "Ground Agent 2", "Possible", "Upload and Pinecone demonstrated"),
    ("Prompts, responses, tool/model logs", "Agents and providers", "Investigation and operation", "Possible", "Provider/settings not identified"),
    ("Investigation report and inferences", "Agent 2", "Advise consultant", "Possible", "Demonstrated"),
    ("Delivery and telemetry records", "n8n and enterprise systems", "Notify, assign, audit, debug", "Inherits content", "Potential destinations demonstrated"),
]

ROLES = [
    ("Deploying support organisation", "Controller", "Determines support purposes, retention, disclosure, and action", "Must appoint processors"),
    ("Nuno/builder team", "Processor only if operating or accessing live data under instructions", "Development, maintenance, support, or managed operation", "DPA required when processing for controller"),
    ("Microsoft Dynamics 365 and Teams", "Processor/subprocessor candidate", "Intake, customer records, collaboration, logs", "DPA and tenant configuration required"),
    ("Pinecone", "Processor/subprocessor candidate", "Vector storage, retrieval, metadata", "DPA, region, subprocessors, deletion required"),
    ("LLM/embedding provider", "Processor or possible separate controller for independent reuse", "Prompts, responses, inference, embeddings", "Provider-specific role and DPA required"),
    ("n8n operator/host", "Processor/subprocessor if hosted", "Orchestration, logs, credentials, delivery", "Hosting model and DPA required"),
    ("Jira, ServiceNow, email services", "Processor/subprocessor when enabled", "Case delivery, storage, notifications", "DPA and transfer assessment required"),
    ("Human consultant", "Person acting under controller authority", "Reviews evidence and decides support action", "Authorisation, training, and confidentiality required"),
]

QUESTIONS = [
    ("Which exact fields, attachments, identifiers, logs, inferences, and volumes are processed?", "Articles 5, 9, 13/14, 30, and 35", "Treat free text as potentially sensitive and use synthetic data until inventory is approved."),
    ("Who is controller and which vendors, regions, subprocessors, retention/training settings, and DPAs apply?", "Articles 24, 28, 32, and 44-49", "Deploying organisation is provisional controller; all external services are processor candidates."),
    ("Which lawful basis applies to support, AI structuring, RAG, logs, analytics, and any model improvement?", "Articles 5, 6, 9, 13/14, and 21", "Necessary support may rely on contract; other purposes require separate assessment. Training is excluded by default."),
    ("Can the agents change priority, deny support, close cases, refund, restrict access, or trigger another consequential action?", "Articles 22 and 35", "System is advisory and a trained consultant decides every consequential action."),
    ("How are access, correction, restriction, objection, and deletion propagated across every store and destination?", "Articles 5, 12-21, 25, and 32", "Immutability means tamper-evident versioning, not permanently inaccurate or undeletable data."),
]

FINDINGS = [
    ("1", "Lawfulness, purpose limitation, and transparency", "Significant", "The architecture explains operational purposes but does not document an Article 6 basis for each operation, an Article 9 condition for sensitive content, or complete Articles 13/14 information.", "Create a purpose and lawful-basis register, Article 9 handling rule, compatibility assessment, and AI privacy notice. Prohibit model training and unrelated reuse by default.", "Controller's DPO or legal counsel"),
    ("2", "Processor governance and international transfers", "Significant", "Microsoft, Pinecone, n8n, a model provider, and delivery services are visible, but Article 28 terms, subprocessors, regions, retention settings, and Chapter V evidence are not supplied.", "Complete a vendor and transfer register; execute DPAs; verify adequacy or SCCs; conduct transfer assessments where required; document safeguards.", "Procurement, security, and DPO"),
    ("3", "DPIA screening and sensitive-data safeguards", "Significant", "Innovative AI, customer free text, possible sensitive data, inferred values, data combination, and multiple destinations may satisfy multiple EDPB high-risk indicators. No approved DPIA screen is shown.", "Complete a documented Article 35 screen before real-data deployment and a full DPIA where the final facts indicate likely high risk.", "Controller and DPO"),
    ("4", "Immutability, retention, accuracy, and rights", "Significant", "Static JSON improves traceability but can obstruct accuracy, rectification, restriction, erasure, and storage limitation if replicas persist across vectors, logs, reports, and delivery systems.", "Use tamper-evident versioning, correction events, restriction flags, source-to-vector lineage, legal-hold-aware deletion, retention schedules, and propagation receipts.", "Architecture, security, and DPO"),
    ("5", "Automated decisions and meaningful human review", "Significant implementation condition", "The video supports an intended human-in-the-loop design and shows no direct consequential action. However, it does not show an authenticated approval gate, override record, or technical block before downstream action.", "Keep outputs advisory; require source review, correction, accept/reject and override controls, final-action logging, and a tested technical approval gate.", "Product owner and DPO"),
]

CHECKLIST = [
    ("Lawful basis for each purpose", "Gap identified", "No Article 6/9 register is presented."),
    ("Purpose limitation", "Appears met at design level", "Support intake, approved-corpus RAG, and delivery serve support resolution; secondary reuse must remain excluded."),
    ("Data minimisation", "Appears met at prototype level", "Secrets are rejected and demonstrations use fictional/replaced identifiers; production necessity testing remains."),
    ("Roles and DPAs", "Gap identified", "Role candidates can be mapped, but Article 28 agreements and subprocessor approvals are absent."),
    ("International transfers", "Gap identified", "Vendors are identified, but regions, remote access, adequacy/SCCs, and transfer assessments are absent."),
    ("DPIA if required", "Gap identified", "Several high-risk indicators exist; no documented screening decision is shown."),
    ("Article 22 safeguard", "Appears met at design level; implementation incomplete", "Consultant review is intended, but enforceable approval and override logging are not demonstrated."),
    ("AI privacy notice", "Gap identified", "No Articles 13/14 notice covering AI processing is shown."),
    ("Rights within deadlines", "Gap identified", "No cross-store access, correction, restriction, or deletion workflow is shown."),
]

CONDITIONS = [
    "Approve a purpose-by-purpose lawful-basis and Article 9 assessment.",
    "Complete DPIA screening and a full DPIA where high risk is likely.",
    "Contract every processor and approve subprocessors.",
    "Verify regions, international-transfer mechanisms, and supplementary safeguards.",
    "Implement field and prompt minimisation plus sensitive-data quarantine.",
    "Define retention and test rights propagation across all replicas.",
    "Enforce and log meaningful consultant approval before consequential action.",
]

SOURCES = [
    ("GDPR, Regulation (EU) 2016/679", "https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng"),
    ("EDPB automated decision-making and profiling guidance", "https://www.edpb.europa.eu/documents/guideline/automated-decision-making-and-profiling_en"),
    ("EDPB DPIA and high-risk processing guidance", "https://www.edpb.europa.eu/documents/guideline/data-protection-impact-assessments-high-risk-processing_en"),
    ("EDPB practical DPIA guide", "https://www.edpb.europa.eu/sme/be-compliant/be-compliant_en"),
    ("EDPB international-transfer guide", "https://www.edpb.europa.eu/sme/be-compliant/international-data-transfers_en"),
    ("EDPB Opinion 28/2024 on AI models and personal data", "https://www.edpb.europa.eu/documents/opinion-board-art-64/opinion-282024-certain-data-protection-aspects-related-processing_en"),
    ("Microsoft Dynamics 365 data-subject request guidance", "https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dsr-dynamics365"),
    ("Microsoft Business Central personal-data request guidance", "https://learn.microsoft.com/en-us/dynamics365/business-central/admin-responding-to-requests-about-personal-data"),
    ("Pinecone Data Processing Addendum", "https://www.pinecone.io/legal/data-processing-addendum/"),
    ("Pinecone security overview", "https://docs.pinecone.io/guides/production/security-overview"),
]


def html_table(headers, rows, classes=""):
    head = "".join(f"<th>{html.escape(str(x))}</th>" for x in headers)
    body = "".join("<tr>" + "".join(f"<td>{html.escape(str(x))}</td>" for x in row) + "</tr>" for row in rows)
    return f'<div class="table-wrap"><table class="{classes}"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def section(section_id, title, content, open_state=True):
    opened = " open" if open_state else ""
    return f'<details id="{section_id}" class="report-section"{opened}><summary><span>{html.escape(title)}</span><span class="chevron">+</span></summary><div class="section-body">{content}</div></details>'


def render_html():
    nav = [
        ("overview", "Overview"), ("architecture", "System and architecture"),
        ("evidence", "Evidence register"), ("data-map", "Personal-data map"),
        ("roles", "Roles and transfers"), ("questions", "Clarifying questions"),
        ("findings", "Compliance findings"), ("checklist", "GDPR checklist"),
        ("recommendation", "Recommendation"), ("remediation", "Remediation plan"),
        ("debrief", "Debrief status"), ("sources", "Sources and disclaimer"),
    ]
    nav_html = "".join(f'<a href="#{sid}"><span>{i:02d}</span>{html.escape(label)}</a>' for i, (sid, label) in enumerate(nav, 1))
    overview = f"""
      <div class="hero-grid">
        <div><span class="eyebrow">Independent GDPR peer audit</span><h1>Business Central Support Intelligence Agent</h1>
        <p class="lead">Complete audit portfolio of Nuno Almeida's Project 3, independently reviewed by Walid Barakat.</p></div>
        <div class="decision-card"><small>Overall recommendation</small><strong>Proceed with conditions</strong><p>Development and synthetic-data testing may continue. Real customer data should not enter production until the stated legal, contractual, lifecycle, and human-review controls are evidenced.</p></div>
      </div>
      <div class="meta-grid"><div><b>Builder</b><span>Nuno Almeida (XPD-Nuno)</span></div><div><b>Auditor</b><span>Walid Barakat</span></div><div><b>Evidence date</b><span>27 August 2026</span></div><div><b>Debrief</b><span>Pending joint completion</span></div></div>
      <div class="notice"><b>Evidence boundary.</b> The supplied README is an architectural scaffold rather than the lab's one-page processing brief. The video and discussion support several design findings but do not establish lawful bases, signed DPAs, transfer mechanisms, a DPIA decision, retention rules, or production rights procedures.</div>
    """
    architecture = """
      <p>The system converts unstructured support requests into a structured investigation workflow. Agent 1 asks clarifying questions in a Microsoft Dynamics 365 Business Central support interface and writes a structured ticket. A static JSON handoff separates intake from Agent 2, which uses Pinecone-backed RAG and enterprise documents to prepare an investigation report. n8n can route the result to enterprise destinations for consultant review.</p>
      <div class="flow"><div>Customer request</div><div>Agent 1 intake</div><div>Static JSON handoff</div><div>Agent 2 and RAG</div><div>Consultant output</div></div>
      <div class="two-col"><div class="mini-card"><h3>Positive design evidence</h3><ul><li>Intake and investigation are separated.</li><li>Approved-corpus ingestion is separate from ticket intake.</li><li>Secrets are rejected during questioning.</li><li>Outputs are intended for human consultants.</li></ul></div><div class="mini-card"><h3>Evidence still required</h3><ul><li>Production vendor and region configuration.</li><li>Authenticated consultant approval gate.</li><li>Rights and retention propagation.</li><li>DPIA, DPAs, transfers, and privacy notice.</li></ul></div></div>
    """
    evidence = html_table(["ID", "Evidence", "Supports", "Limitation"], EVIDENCE)
    data_map = '<p>Unrestricted support text and attachments may reveal Article 9 information even where no sensitive field is intentionally collected. Incoming free text should therefore be treated as potentially sensitive until filtering or quarantine proves otherwise.</p>' + html_table(["Data category", "Source", "Purpose", "Special category", "Evidence status"], PERSONAL_DATA)
    roles = html_table(["Entity", "Provisional role", "Activity", "Required governance"], ROLES) + '<div class="notice"><b>Transfer position.</b> For every enabled service, record the processing region, remote-access countries, subprocessor chain, retention, adequacy or SCC basis, transfer assessment, encryption, and key control. Vendor headquarters alone do not determine whether a Chapter V transfer occurs.</div>'
    questions = '<div class="question-grid">' + ''.join(f'<article><span>Question {i}</span><h3>{html.escape(q)}</h3><p><b>GDPR relevance:</b> {html.escape(g)}</p><p><b>Provisional position:</b> {html.escape(a)}</p></article>' for i, (q, g, a) in enumerate(QUESTIONS, 1)) + '</div>'
    findings = ''.join(f'''<article class="finding"><div class="finding-head"><span>Finding {n}</span><b>{html.escape(sev)}</b></div><h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p><p><strong>Recommended action:</strong> {html.escape(action)}</p><p><strong>Escalation:</strong> {html.escape(esc)}</p></article>''' for n, title, sev, desc, action, esc in FINDINGS)
    checklist_rows = []
    for obligation, assessment, note in CHECKLIST:
        status = "positive" if assessment.startswith("Appears") else "gap"
        checklist_rows.append((obligation, f"[{status.upper()}] {assessment}", note))
    checklist = html_table(["Obligation", "Assessment", "Evidence-based note"], checklist_rows, "checklist") + '<p class="caption">The bracketed status labels are rendered as text so the assessment remains understandable when printed without colour.</p>'
    recommendation = '<div class="decision-wide"><span>PROCEED WITH CONDITIONS</span><p>Continue architecture work and synthetic-data testing, but do not process real customer-support data in production until all conditions below are completed and evidenced.</p></div><ol class="conditions">' + ''.join(f'<li>{html.escape(x)}</li>' for x in CONDITIONS) + '</ol>'
    remediation = """
      <h3>Priority: reconcile immutable evidence with data-subject rights</h3>
      <p>The one-way JSON handoff protects the original account from downstream modification. It must be implemented as tamper-evident and versioned, not permanently inaccurate, unrestricted, or undeletable.</p>
      <div class="timeline"><div><b>Days 1-3</b><span>Inventory stores, replicas, identifiers, retention, and legal holds.</span></div><div><b>Days 4-7</b><span>Approve a lineage, correction, restriction, retention, and erasure specification.</span></div><div><b>Weeks 2-3</b><span>Implement correction events, restriction flags, erasure propagation, and destination receipts.</span></div><div><b>Week 4</b><span>Run synthetic rights tests and obtain DPO approval before live-data use.</span></div></div>
      <p><b>Closure evidence:</b> approved specification, Article 30 record, DPIA screen, test data, execution receipts from every destination, exception records, vendor confirmations, sign-off, and a scheduled re-test.</p>
    """
    debrief = """
      <div class="pending"><b>Pending live debrief with Nuno Almeida</b><p>The builder's responses, lawful-basis comparison, agreed DPIA conclusion, gap-list comparison, disputed finding, joint actions, and two-to-three-sentence closing note must be completed together. No partner response has been fabricated.</p></div>
      <ol><li>Walid presents the independent report without interruption.</li><li>Nuno responds with context and evidence.</li><li>Both compare lawful bases and DPIA reasoning.</li><li>Both compare gap lists and record changed findings.</li><li>Both jointly draft and approve the closing note.</li></ol>
    """
    sources = '<ul class="sources">' + ''.join(f'<li><a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(name)}</a></li>' for name, url in SOURCES) + f'<li><a href="{PROJECT_URL}" target="_blank" rel="noopener">Nuno Almeida project repository</a></li></ul><div class="disclaimer"><b>What this report is not.</b> This report is not a legal opinion, not a DPIA, and not a certification of compliance. The controller should obtain qualified legal or DPO review before relying on it for production processing.</div>'

    sections = "".join([
        section("overview", "Overview and audit position", overview),
        section("architecture", "System summary and architecture", architecture),
        section("evidence", "Audit evidence register", evidence),
        section("data-map", "Personal-data and sensitivity map", data_map),
        section("roles", "Controller, processor, vendor, and transfer map", roles),
        section("questions", "Clarifying questions log", questions),
        section("findings", "Structured compliance findings", findings),
        section("checklist", "Specific GDPR obligations checklist", checklist),
        section("recommendation", "Overall recommendation and production conditions", recommendation),
        section("remediation", "Priority remediation plan", remediation),
        section("debrief", "Phase 5 debrief and joint closing note", debrief),
        section("sources", "Official sources and disclaimer", sources),
    ])

    document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Complete GDPR Peer Audit | Nuno Almeida Business Central Support Agent</title>
<style>
:root{{--navy:#082b52;--blue:#0f67b1;--bright:#1b8bd1;--pale:#e8f4fc;--ice:#f6fafe;--ink:#17263a;--muted:#60738a;--line:#bfd5e5;--green:#227447;--greenbg:#eaf7ef;--amber:#986000;--amberbg:#fff5dc;--red:#a5333a;--redbg:#fdecec;--white:#fff;--shadow:0 16px 40px rgba(8,43,82,.12)}}
*{{box-sizing:border-box}}html{{scroll-behavior:smooth}}body{{margin:0;background:linear-gradient(135deg,#edf6fc,#f9fcff 46%,#e5f1fa);color:var(--ink);font-family:Inter,ui-sans-serif,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;line-height:1.55}}a{{color:var(--blue)}}
#progress{{position:fixed;z-index:100;top:0;left:0;height:4px;width:0;background:linear-gradient(90deg,#27a9ef,#70d4ff)}}
.sidebar{{position:fixed;inset:0 auto 0 0;width:280px;background:linear-gradient(180deg,#082b52,#0a3e72);padding:26px 18px;color:white;overflow:auto;z-index:20}}.brand{{padding:8px 10px 24px;border-bottom:1px solid rgba(255,255,255,.18);margin-bottom:15px}}.brand b{{display:block;font-size:18px;letter-spacing:.04em}}.brand small{{opacity:.72}}.sidebar nav a{{display:flex;gap:10px;align-items:center;padding:9px 10px;border-radius:9px;color:white;text-decoration:none;font-size:13px;margin:2px 0}}.sidebar nav a:hover,.sidebar nav a.active{{background:rgba(255,255,255,.15)}}.sidebar nav span{{font-variant-numeric:tabular-nums;opacity:.62}}.side-status{{margin-top:18px;padding:12px;border:1px solid rgba(255,255,255,.2);border-radius:10px;background:rgba(255,255,255,.08);font-size:12px}}.side-status b{{display:block;color:#9fe0ff}}
.page{{margin-left:280px;min-height:100vh}}.toolbar{{position:sticky;top:0;z-index:15;display:flex;gap:8px;align-items:center;padding:12px 4vw;background:rgba(246,250,254,.94);backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}}.toolbar input{{flex:1;min-width:140px;border:1px solid var(--line);background:white;border-radius:10px;padding:10px 12px;color:var(--ink)}}button,.button{{border:0;border-radius:9px;padding:10px 12px;background:var(--blue);color:white;cursor:pointer;text-decoration:none;font-weight:700;font-size:12px;white-space:nowrap}}button.secondary,.button.secondary{{background:white;color:var(--navy);border:1px solid var(--line)}}button:hover,.button:hover{{filter:brightness(1.08)}}
main{{max-width:1240px;margin:auto;padding:34px 4vw 90px}}.report-section{{background:white;border:1px solid var(--line);border-radius:16px;margin:0 0 18px;box-shadow:var(--shadow);overflow:hidden;scroll-margin-top:78px}}summary{{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;padding:18px 22px;background:linear-gradient(90deg,var(--navy),var(--blue));color:white;font-weight:800;font-size:18px}}summary::-webkit-details-marker{{display:none}}.chevron{{font-size:26px;font-weight:400;transition:.2s}}details[open] .chevron{{transform:rotate(45deg)}}.section-body{{padding:24px}}h1{{font-size:clamp(32px,5vw,58px);line-height:1.05;margin:.2em 0;color:var(--navy)}}h3{{color:var(--navy)}}.eyebrow{{color:var(--blue);text-transform:uppercase;letter-spacing:.16em;font-size:12px;font-weight:900}}.lead{{font-size:18px;color:var(--muted)}}
.hero-grid{{display:grid;grid-template-columns:1.45fr .9fr;gap:22px;align-items:center}}.decision-card,.decision-wide{{background:var(--greenbg);border:2px solid #83b99a;border-radius:14px;padding:18px}}.decision-card small{{text-transform:uppercase;letter-spacing:.12em;color:var(--green)}}.decision-card strong{{display:block;color:var(--green);font-size:24px;margin:5px 0}}.decision-wide span{{font-weight:900;letter-spacing:.13em;color:var(--green)}}.meta-grid{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:20px 0}}.meta-grid div{{background:var(--ice);padding:12px;border-radius:10px;border:1px solid var(--line)}}.meta-grid b,.meta-grid span{{display:block}}.meta-grid b{{color:var(--blue);font-size:12px;text-transform:uppercase}}.notice,.disclaimer,.pending{{margin:16px 0;padding:15px;border-left:5px solid var(--blue);background:var(--pale);border-radius:8px}}.pending{{border-color:var(--amber);background:var(--amberbg)}}
.flow{{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:24px 0}}.flow div{{position:relative;text-align:center;background:var(--pale);border:1px solid var(--line);padding:18px 10px;border-radius:10px;font-weight:800;color:var(--navy)}}.flow div:not(:last-child):after{{content:"›";position:absolute;right:-9px;top:13px;color:var(--blue);font-size:25px;z-index:2}}.two-col{{display:grid;grid-template-columns:1fr 1fr;gap:15px}}.mini-card{{border:1px solid var(--line);border-radius:12px;padding:15px;background:var(--ice)}}
.table-wrap{{overflow:auto;border:1px solid var(--line);border-radius:10px}}table{{border-collapse:collapse;width:100%;font-size:13px}}th{{text-align:left;background:var(--navy);color:white;padding:11px;position:sticky;top:0}}td{{padding:10px;vertical-align:top;border-top:1px solid var(--line)}}tbody tr:nth-child(even){{background:var(--ice)}}.question-grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}}.question-grid article,.finding{{border:1px solid var(--line);border-radius:12px;padding:16px;background:var(--ice)}}.question-grid span{{color:var(--blue);font-weight:800;text-transform:uppercase;font-size:12px}}.finding{{margin-bottom:14px}}.finding-head{{display:flex;justify-content:space-between;gap:10px;color:var(--blue);font-weight:800}}.finding-head b{{color:var(--amber);background:var(--amberbg);padding:4px 8px;border-radius:7px;font-size:12px}}.caption{{font-size:12px;color:var(--muted)}}.conditions{{columns:2;column-gap:34px}}.conditions li{{break-inside:avoid;margin:8px 0}}.timeline{{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:20px 0}}.timeline div{{border-top:5px solid var(--blue);background:var(--ice);padding:13px;border-radius:8px}}.timeline b,.timeline span{{display:block}}.sources{{columns:2}}.sources li{{break-inside:avoid;margin:8px 0}}#top{{position:fixed;right:20px;bottom:20px;border-radius:50%;width:44px;height:44px;padding:0;display:none;z-index:30}}.hidden-search{{display:none!important}}body.contrast{{--navy:#001d3d;--blue:#004c99;--pale:#ddecfa;--ice:#fff;--ink:#000;--line:#6c8498}}
@media(max-width:980px){{.sidebar{{transform:translateX(-100%);transition:.25s}}body.menu-open .sidebar{{transform:none}}.page{{margin-left:0}}.hero-grid,.two-col{{grid-template-columns:1fr}}.flow{{grid-template-columns:1fr}}.flow div:after{{display:none}}.meta-grid{{grid-template-columns:1fr 1fr}}.toolbar{{overflow:auto}}}}
@media(max-width:620px){{.meta-grid,.question-grid,.timeline{{grid-template-columns:1fr}}.conditions,.sources{{columns:1}}.section-body{{padding:16px}}summary{{font-size:15px}}}}
@media print{{#progress,.sidebar,.toolbar,#top{{display:none!important}}.page{{margin:0}}body{{background:white}}main{{max-width:none;padding:0}}.report-section{{box-shadow:none;border:0;border-radius:0;page-break-before:always}}.report-section:first-child{{page-break-before:auto}}summary{{background:var(--navy)!important;color:white!important;-webkit-print-color-adjust:exact;print-color-adjust:exact}}details:not([open])>.section-body{{display:block}}a{{color:var(--navy);text-decoration:none}}}}
</style></head><body><div id="progress"></div><aside class="sidebar"><div class="brand"><b>GDPR Peer Audit</b><small>Nuno Almeida project review</small></div><nav>{nav_html}</nav><div class="side-status"><b>Proceed with conditions</b>Phase 5 joint debrief remains pending.</div></aside><div class="page"><div class="toolbar"><button class="secondary" onclick="toggleMenu()">Menu</button><input id="search" aria-label="Search audit report" placeholder="Search findings, obligations, vendors..." oninput="searchReport(this.value)"><button onclick="expandAll()">Expand all</button><button class="secondary" onclick="collapseAll()">Collapse</button><button class="secondary" onclick="copySummary()">Copy summary</button><button class="secondary" onclick="toggleContrast()">Contrast</button><button onclick="printReport()">Print / Save PDF</button><a class="button" href="{SHORT_PDF}" download>2-page PDF</a><a class="button secondary" href="{PDF_PATH.name}" download>Full PDF</a></div><main>{sections}</main></div><button id="top" onclick="scrollTo({{top:0,behavior:'smooth'}})" aria-label="Back to top">↑</button>
<script>
const details=[...document.querySelectorAll('details.report-section')];
function expandAll(){{details.forEach(x=>x.open=true)}}
function collapseAll(){{details.forEach(x=>x.open=false);document.querySelector('#overview').open=true}}
function toggleMenu(){{document.body.classList.toggle('menu-open')}}
function toggleContrast(){{document.body.classList.toggle('contrast')}}
function printReport(){{expandAll();setTimeout(()=>window.print(),120)}}
function searchReport(q){{q=q.trim().toLowerCase();details.forEach(d=>{{const hit=!q||d.textContent.toLowerCase().includes(q);d.classList.toggle('hidden-search',!hit);if(q&&hit)d.open=true}})}}
async function copySummary(){{const text='GDPR Peer Audit: Business Central Support Intelligence Agent. Overall recommendation: Proceed with conditions. Development and synthetic-data testing may continue, but real customer data should not enter production until lawful bases, DPIA screening, DPAs, transfers, retention, rights propagation, minimisation, and enforceable human approval are evidenced.';try{{await navigator.clipboard.writeText(text)}}catch(e){{const t=document.createElement('textarea');t.value=text;document.body.appendChild(t);t.select();document.execCommand('copy');t.remove()}}}}
const topBtn=document.querySelector('#top');const progress=document.querySelector('#progress');window.addEventListener('scroll',()=>{{topBtn.style.display=scrollY>500?'block':'none';const h=document.documentElement.scrollHeight-innerHeight;progress.style.width=(h?scrollY/h*100:0)+'%'}});
const observer=new IntersectionObserver(entries=>entries.forEach(e=>{{if(e.isIntersecting){{document.querySelectorAll('.sidebar a').forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+e.target.id))}}}}),{{rootMargin:'-20% 0px -70%'}});details.forEach(d=>observer.observe(d));
</script></body></html>'''
    HTML_PATH.write_text(document, encoding="utf-8")
    print(HTML_PATH)


NAVY = colors.HexColor("#082B52")
BLUE = colors.HexColor("#0F67B1")
PALE = colors.HexColor("#E8F4FC")
ICE = colors.HexColor("#F6FAFE")
INK = colors.HexColor("#17263A")
MUTED = colors.HexColor("#60738A")
LINE = colors.HexColor("#BFD5E5")
GREEN = colors.HexColor("#227447")
GREEN_BG = colors.HexColor("#EAF7EF")
AMBER = colors.HexColor("#986000")
AMBER_BG = colors.HexColor("#FFF5DC")
WHITE = colors.white


def render_pdf():
    styles = getSampleStyleSheet()
    body = ParagraphStyle("body", parent=styles["BodyText"], fontName="Helvetica", fontSize=8.7, leading=11.2, textColor=INK, spaceAfter=5)
    small = ParagraphStyle("small", parent=body, fontSize=7.2, leading=9.1, spaceAfter=0)
    tiny = ParagraphStyle("tiny", parent=body, fontSize=6.5, leading=8.0, spaceAfter=0)
    title = ParagraphStyle("title", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=25, leading=29, textColor=NAVY, alignment=TA_LEFT, spaceAfter=8)
    subtitle = ParagraphStyle("subtitle", parent=body, fontName="Helvetica-Bold", fontSize=13, leading=16, textColor=BLUE, spaceAfter=12)
    h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=15, leading=18, textColor=NAVY, spaceBefore=4, spaceAfter=7)
    h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=11, leading=14, textColor=BLUE, spaceBefore=5, spaceAfter=4)
    badge = ParagraphStyle("badge", parent=small, fontName="Helvetica-Bold", textColor=AMBER, alignment=TA_CENTER)
    source_style = ParagraphStyle("source", parent=body, fontSize=7.4, leading=9.5, textColor=MUTED)

    def para(text, style=body):
        return Paragraph(text, style)

    def header_footer(canvas, doc):
        canvas.saveState(); w, h = A4
        canvas.setFillColor(NAVY); canvas.rect(0, h - 14 * mm, w, 14 * mm, fill=1, stroke=0)
        canvas.setFillColor(WHITE); canvas.setFont("Helvetica-Bold", 7.4)
        canvas.drawString(14 * mm, h - 9 * mm, "COMPLETE GDPR PEER AUDIT | BUSINESS CENTRAL SUPPORT INTELLIGENCE AGENT")
        canvas.setFillColor(BLUE); canvas.rect(0, 0, w, 8 * mm, fill=1, stroke=0)
        canvas.setFillColor(WHITE); canvas.setFont("Helvetica", 6.5)
        canvas.drawString(14 * mm, 3 * mm, "Independent auditor: Walid Barakat | Builder: Nuno Almeida")
        canvas.drawRightString(w - 14 * mm, 3 * mm, f"Page {doc.page}")
        canvas.restoreState()

    doc = BaseDocTemplate(str(PDF_PATH), pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm, topMargin=19 * mm, bottomMargin=12 * mm, title="Complete GDPR Peer Audit Report", author="Walid Barakat")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="audit", frames=frame, onPage=header_footer)])
    story = []

    def table(headers, rows, widths=None, font=tiny):
        data = [[para(h, ParagraphStyle("th", parent=font, fontName="Helvetica-Bold", textColor=WHITE)) for h in headers]]
        data += [[para(str(c), font) for c in row] for row in rows]
        t = LongTable(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
            ("BACKGROUND", (0, 1), (-1, -1), ICE), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [WHITE, ICE]),
            ("GRID", (0, 0), (-1, -1), .35, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ])); return t

    def callout(text, bg=PALE, border=BLUE):
        t = Table([[para(text, body)]], colWidths=[doc.width])
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg), ("BOX", (0, 0), (-1, -1), .8, border), ("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)])); return t

    story += [Spacer(1, 12 * mm), para("Complete GDPR Peer Audit Report", title), para("Business Central Support Intelligence Agent", subtitle), para("Independent review of Nuno Almeida's Project 3", h2), Spacer(1, 5 * mm)]
    meta_rows = [("Builder", "Nuno Almeida (XPD-Nuno)"), ("Independent auditor", "Walid Barakat"), ("Evidence date", "27 August 2026"), ("Overall position", "Proceed with conditions"), ("Phase 5 debrief", "Pending joint completion")]
    story += [table(["Audit item", "Recorded value"], meta_rows, [48 * mm, doc.width - 48 * mm], small), Spacer(1, 8 * mm)]
    story += [callout("<b>Executive position:</b> Development and synthetic-data testing may continue. Real customer-support data should not enter production until lawful bases, DPIA screening, processor contracts, transfer mechanisms, retention, rights propagation, data minimisation, and enforceable consultant approval are completed and evidenced.", GREEN_BG, GREEN), Spacer(1, 6 * mm)]
    flow = [[para(x, ParagraphStyle("flow", parent=small, fontName="Helvetica-Bold", textColor=NAVY, alignment=TA_CENTER)) for x in ["Customer request", "Agent 1 intake", "Static JSON", "Agent 2 and RAG", "Consultant output"]]]
    ft = Table(flow, colWidths=[doc.width / 5] * 5)
    ft.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE), ("BOX", (0, 0), (-1, -1), .6, BLUE), ("INNERGRID", (0, 0), (-1, -1), .35, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 10), ("BOTTOMPADDING", (0, 0), (-1, -1), 10)]))
    story += [ft, Spacer(1, 12 * mm), para("This complete portfolio accompanies the controlling two-page lab report. It consolidates the full evidence trail, maps, questions, findings, remediation plan, debrief status, and official sources.", body), PageBreak()]

    story += [para("Contents", h1)]
    contents = [("1", "Scope, independence, and system architecture"), ("2", "Evidence register and limitations"), ("3", "Personal-data and sensitivity map"), ("4", "Controller, processor, vendor, and transfer map"), ("5", "Clarifying questions log"), ("6", "Structured compliance findings"), ("7", "Specific GDPR obligations checklist"), ("8", "Recommendation and production conditions"), ("9", "Priority remediation plan"), ("10", "Pending debrief and joint closing note"), ("11", "Official sources and disclaimer")]
    story += [table(["Section", "Content"], contents, [24 * mm, doc.width - 24 * mm], small), Spacer(1, 8 * mm), callout("<b>Evidence discipline:</b> Positive design evidence is not treated as proof of legal compliance. Legal, contractual, and lifecycle controls remain gaps unless the supplied materials or discussion establish them."), PageBreak()]

    story += [para("1. Scope, independence, and system architecture", h1), para("This audit was formed independently without using Nuno's GDPR conclusions. It evaluates only the supplied README, presentation video, discussion evidence, project materials available to the reviewer, and official sources.", body), para("System summary", h2), para("Agent 1 asks clarifying questions in a Dynamics 365 Business Central support interface and converts free text into a structured ticket. A static JSON handoff separates intake from Agent 2. Agent 2 uses Pinecone-backed retrieval and enterprise documents to produce an investigation report. n8n can deliver outputs to email, Jira, ServiceNow, and Microsoft Teams for consultant review.", body), para("Evidence boundary", h2), callout("The README is an architectural scaffold rather than the lab's requested one-page processing brief. The video supports architecture, minimisation, and intended human review. It does not establish lawful bases, signed DPAs, transfer routes, a DPIA decision, retention, or operational data-subject rights."), Spacer(1, 5 * mm), para("Special-category position", h2), para("No dedicated special-category field is evidenced. However, unrestricted customer text and attachments can reveal or permit inference of health, disability, trade-union, religious, political, biometric, racial or ethnic, or sexual-life information. Free text should therefore be treated as potentially sensitive until a filter or quarantine step proves otherwise.", body), PageBreak()]

    story += [para("2. Evidence register and limitations", h1), table(["ID", "Evidence", "Supports", "Limitation"], EVIDENCE, [12 * mm, 38 * mm, 61 * mm, doc.width - 111 * mm]), PageBreak()]
    story += [para("3. Personal-data and sensitivity map", h1), para("The inventory is provisional because the source materials do not provide field-level schemas or a production data-flow export.", body), table(["Data category", "Source", "Purpose", "Special category", "Evidence"], PERSONAL_DATA, [38 * mm, 34 * mm, 41 * mm, 31 * mm, doc.width - 144 * mm]), Spacer(1, 5 * mm), callout("<b>Minimisation evidence:</b> The demonstrated intake rejects passwords, payment-card details, social-security numbers, tokens, and similar secrets. Demonstration identities are fictional or replaced. This supports prototype practice but not a production field-by-field necessity assessment."), PageBreak()]

    story += [para("4. Roles, processors, vendors, and international transfers", h1), table(["Entity", "Provisional role", "Activity", "Required governance"], ROLES, [37 * mm, 43 * mm, 48 * mm, doc.width - 128 * mm]), Spacer(1, 5 * mm), para("International-transfer conclusion", h2), para("The presentation identifies services but not their configured regions, remote-access countries, subprocessor chains, or Chapter V mechanisms. The controller should record each enabled service, data category, purpose, country, remote access, adequacy or SCC basis, transfer assessment, retention, encryption, and key control.", body), PageBreak()]

    story += [para("5. Clarifying questions log", h1)]
    qrows = [(str(i), q, g, a) for i, (q, g, a) in enumerate(QUESTIONS, 1)]
    story += [table(["No.", "Question", "GDPR relevance", "Provisional assumption"], qrows, [10 * mm, 61 * mm, 37 * mm, doc.width - 108 * mm], small), Spacer(1, 6 * mm), callout("These questions should be answered with supporting artifacts. A verbal assurance can clarify facts, but DPAs, transfer mechanisms, DPIA decisions, retention schedules, and tested controls require documentary evidence."), PageBreak()]

    story += [para("6. Structured compliance findings", h1)]
    for n, name, sev, desc, action, esc in FINDINGS:
        head = Table([[para(f"Finding {n}: {name}", ParagraphStyle("fh", parent=h2, spaceBefore=0, spaceAfter=0)), para(sev.upper(), badge)]], colWidths=[doc.width - 46 * mm, 46 * mm])
        head.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), PALE), ("BOX", (0, 0), (-1, -1), .55, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
        box = Table([[para(f"<b>Description:</b> {desc}<br/><b>Recommended action:</b> {action}<br/><b>Escalation:</b> {esc}", small)]], colWidths=[doc.width])
        box.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), .55, LINE), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
        story += [KeepTogether([head, box]), Spacer(1, 4 * mm)]
    story += [PageBreak()]

    story += [para("7. Specific GDPR obligations checklist", h1), para("The video and discussion remove the need for undifferentiated 'Cannot determine' labels. They support three conditional positive findings and confirm six documentary or implementation gaps.", body), table(["Obligation", "Assessment", "Evidence-based note"], CHECKLIST, [48 * mm, 43 * mm, doc.width - 91 * mm], small), Spacer(1, 6 * mm), callout("<b>Conditional positive evidence:</b> purpose limitation, data minimisation, and intended human review. <b>Confirmed gaps:</b> lawful-basis documentation, DPAs and role confirmation, international-transfer evidence, DPIA screening, AI privacy information, and operational rights handling."), PageBreak()]

    story += [para("8. Overall recommendation and production conditions", h1), callout("<b>PROCEED WITH CONDITIONS.</b> Continue architecture work and synthetic-data testing, but do not process real customer-support data in production until the conditions below are completed and evidenced.", GREEN_BG, GREEN), Spacer(1, 6 * mm)]
    cond_rows = [(str(i), x, "Pending evidence") for i, x in enumerate(CONDITIONS, 1)]
    story += [table(["No.", "Production condition", "Status"], cond_rows, [12 * mm, doc.width - 52 * mm, 40 * mm], small), Spacer(1, 8 * mm), para("Rationale", h2), para("The intake-investigation separation, secret-data guardrails, and consultant orientation are useful controls. They reduce risk but do not replace the controller's accountability documents, processor governance, international-transfer analysis, lifecycle controls, security validation, and operational human-approval evidence.", body), PageBreak()]

    story += [para("9. Priority remediation plan", h1), para("Objective: preserve the audit value of the static JSON handoff while enabling GDPR accuracy, rectification, restriction, erasure, and storage limitation.", body)]
    rem_rows = [("Days 1-3", "Inventory every store, replica, identifier, retention rule, and legal hold."), ("Days 4-7", "Approve a lineage, correction, restriction, retention, and erasure specification."), ("Weeks 2-3", "Implement source IDs, correction events, restriction flags, erasure propagation, and destination receipts."), ("Week 4", "Run synthetic access, correction, restriction, and deletion tests; remediate and obtain DPO approval.")]
    story += [table(["Timeline", "Work"], rem_rows, [34 * mm, doc.width - 34 * mm], small), Spacer(1, 6 * mm), para("Required artifact", h2), para("A Record Lineage, Correction, Retention, and Erasure Specification covering JSON, Pinecone, prompts/logs, reports, email, Jira, ServiceNow, and Teams. It should define stable identifiers, tamper evidence, correction events, restriction enforcement, retention, legal holds, deletion, retries, exceptions, and evidence receipts.", body), para("Closure evidence", h2), para("Approved specification, Article 30 record, DPIA screen, synthetic test dataset, execution receipts, exception logs, vendor confirmations, sign-off, and a scheduled re-test date.", body), PageBreak()]

    story += [para("10. Phase 5 debrief and joint closing note", h1), callout("<b>Status: Pending live debrief with Nuno Almeida.</b> Builder responses, agreed lawful basis, agreed DPIA conclusion, changed findings, joint actions, and final wording have not been fabricated.", AMBER_BG, AMBER), Spacer(1, 6 * mm)]
    debrief_rows = [("1", "Auditor presents report without interruption", "Pending"), ("2", "Builder responds with context and evidence", "Pending"), ("3", "Compare lawful-basis selections", "Pending"), ("4", "Compare DPIA conclusions against EDPB criteria", "Pending"), ("5", "Compare gap lists and changed findings", "Pending"), ("6", "Write and approve two-to-three-sentence joint closing note", "Pending")]
    story += [table(["Step", "Debrief activity", "Status"], debrief_rows, [14 * mm, doc.width - 48 * mm, 34 * mm], small), Spacer(1, 8 * mm), para("Joint closing note", h2), callout("Pending joint drafting by Walid Barakat and Nuno Almeida after the live debrief."), PageBreak()]

    story += [para("11. Official sources and disclaimer", h1)]
    for i, (name, url) in enumerate(SOURCES, 1):
        story.append(para(f"{i}. <a href='{url}' color='#0F67B1'>{name}</a>", source_style))
    story += [Spacer(1, 5 * mm), para(f"Project source: <a href='{PROJECT_URL}' color='#0F67B1'>XPD-Nuno/business-central-support-intelligence-agent</a>", source_style), Spacer(1, 8 * mm), callout("<b>What this report is not.</b> This report is not a legal opinion, not a DPIA, and not a certification of compliance. The controller should obtain qualified legal or DPO review before relying on it for production processing.", PALE, BLUE)]
    doc.build(story)
    print(PDF_PATH)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--html", action="store_true")
    parser.add_argument("--pdf", action="store_true")
    args = parser.parse_args()
    if not args.html and not args.pdf:
        args.html = args.pdf = True
    if args.html:
        render_html()
    if args.pdf:
        render_pdf()
