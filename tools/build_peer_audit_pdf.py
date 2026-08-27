from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.pdf"

NAVY = colors.HexColor("#0B2E59")
BLUE = colors.HexColor("#1167B1")
CYAN = colors.HexColor("#DDEFFC")
PALE = colors.HexColor("#F3F8FC")
INK = colors.HexColor("#172335")
MUTED = colors.HexColor("#526579")
RED = colors.HexColor("#A1292F")
AMBER = colors.HexColor("#9A6200")
WHITE = colors.white
LINE = colors.HexColor("#AFC7DA")


def p(text, style):
    return Paragraph(text, style)


styles = getSampleStyleSheet()
body = ParagraphStyle(
    "body", parent=styles["BodyText"], fontName="Helvetica", fontSize=8.85,
    leading=10.75, textColor=INK, spaceAfter=2.6,
)
small = ParagraphStyle(
    "small", parent=body, fontSize=7.65, leading=9.15, textColor=INK, spaceAfter=0,
)
tiny = ParagraphStyle(
    "tiny", parent=body, fontSize=7.05, leading=8.35, textColor=INK, spaceAfter=0,
)
h1 = ParagraphStyle(
    "h1", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16,
    leading=18, textColor=NAVY, spaceAfter=4,
)
h2 = ParagraphStyle(
    "h2", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=9.6,
    leading=11.5, textColor=BLUE, spaceBefore=3.5, spaceAfter=2.4,
)
finding_title = ParagraphStyle(
    "finding_title", parent=body, fontName="Helvetica-Bold", fontSize=8.55,
    leading=10.1, textColor=NAVY, spaceAfter=1,
)
meta = ParagraphStyle(
    "meta", parent=body, fontSize=7.5, leading=8.8, textColor=MUTED,
)
callout = ParagraphStyle(
    "callout", parent=body, fontSize=8.05, leading=9.7, textColor=NAVY,
)
source = ParagraphStyle(
    "source", parent=body, fontSize=6.65, leading=7.9, textColor=MUTED,
)


def header_footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, h - 15 * mm, w, 15 * mm, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica-Bold", 7.5)
    canvas.drawString(15 * mm, h - 9.5 * mm, "GDPR PEER AUDIT | BUSINESS CENTRAL SUPPORT INTELLIGENCE AGENT")
    canvas.setFillColor(BLUE)
    canvas.rect(0, 0, w, 8 * mm, fill=1, stroke=0)
    canvas.setFillColor(WHITE)
    canvas.setFont("Helvetica", 6.5)
    canvas.drawString(15 * mm, 3.1 * mm, "Independent reviewer: Walid Barakat | Teammate: Nuno (XPD-Nuno)")
    canvas.drawRightString(w - 15 * mm, 3.1 * mm, f"Page {doc.page}")
    canvas.restoreState()


doc = BaseDocTemplate(
    str(OUT), pagesize=A4, leftMargin=14 * mm, rightMargin=14 * mm,
    topMargin=20 * mm, bottomMargin=12 * mm, title="GDPR Peer Audit Report",
    author="Walid Barakat",
)
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates([PageTemplate(id="audit", frames=frame, onPage=header_footer)])


def label(text, color=AMBER):
    return Table(
        [[p(text, ParagraphStyle("badge", parent=small, fontName="Helvetica-Bold", textColor=color))]],
        style=TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#FFF4D8") if color == AMBER else colors.HexColor("#FCE8E8")),
            ("BOX", (0, 0), (-1, -1), 0.5, color),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
        ]),
    )


def finding(number, title, description, action, escalation):
    severity = label("SIGNIFICANT")
    data = [
        [p(f"Finding {number}: {title}", finding_title), severity],
        [p(f"<b>Description:</b> {description}<br/><b>Recommended action:</b> {action}<br/><b>Escalation:</b> {escalation}", small), ""],
    ]
    table = Table(data, colWidths=[doc.width - 31 * mm, 31 * mm], hAlign="LEFT")
    table.setStyle(TableStyle([
        ("SPAN", (0, 1), (1, 1)),
        ("BACKGROUND", (0, 0), (-1, 0), CYAN),
        ("BOX", (0, 0), (-1, -1), 0.55, LINE),
        ("LINEBELOW", (0, 0), (-1, 0), 0.4, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return table


story = []
story.append(p("GDPR Peer Audit Report", h1))
story.append(p("Business Central Support Intelligence Agent", ParagraphStyle("subtitle", parent=h2, fontSize=11.2, leading=13, spaceBefore=0, textColor=INK)))
metadata = [
    [p("Builder", meta), p("Nuno (XPD-Nuno)", meta), p("Auditor", meta), p("Walid Barakat", meta)],
    [p("Evidence date", meta), p("27 August 2026", meta), p("Position", meta), p("Proceed with conditions", meta)],
]
mt = Table(metadata, colWidths=[20 * mm, 52 * mm, 22 * mm, doc.width - 94 * mm])
mt.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), PALE),
    ("BOX", (0, 0), (-1, -1), 0.5, LINE),
    ("INNERGRID", (0, 0), (-1, -1), 0.25, LINE),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 2.5),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
]))
story.extend([mt, Spacer(1, 2 * mm)])

story.append(p("1. System summary", h2))
story.append(p(
    "The project is a multi-agent customer-support system connected to a Microsoft Dynamics 365 Business Central support portal. Agent 1 asks follow-up questions and converts free text into a structured ticket. A static JSON one-way handoff supplies Agent 2, which uses Pinecone-backed RAG and enterprise documents to generate an investigation report. n8n can route the report to email, Jira, ServiceNow, and Microsoft Teams for human-consultant use.", body))
call = Table([[p("<b>Evidence boundary:</b> The supplied README is an architectural scaffold, not the lab's one-page processing brief. Exact fields, scale, lawful bases, service regions, vendor terms, retention, and rights procedures were not supplied. Missing information is marked as provisional or cannot determine.", callout)]], colWidths=[doc.width])
call.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), CYAN),
    ("BOX", (0, 0), (-1, -1), 0.65, BLUE),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.extend([call, Spacer(1, 1.2 * mm)])

story.append(p("2. Data and role map", h2))
map_data = [
    [p("Personal data", small), p("Roles and transfers", small)],
    [p("Customer identity/account data; support dialogue and attachments; structured ticket and JSON; RAG documents, chunks, embeddings, and metadata; prompts, tool/model logs; generated inferences; reports; delivery records; telemetry. Free text can reveal Article 9 data.", tiny),
     p("Deploying organisation: provisional controller. Builder: processor only if operating/accessing live data under instructions. Microsoft, Pinecone, LLM/embedding provider, n8n host, Jira, ServiceNow, and email: processor candidates. Regions, DPAs, subprocessors, and transfer mechanisms are not evidenced.", tiny)],
]
map_t = Table(map_data, colWidths=[doc.width / 2, doc.width / 2])
map_t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("BOX", (0, 0), (-1, -1), 0.5, LINE),
    ("INNERGRID", (0, 0), (-1, -1), 0.3, LINE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ("TOPPADDING", (0, 0), (-1, -1), 3),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
]))
story.extend([map_t, Spacer(1, 1.5 * mm)])

story.append(p("3. Compliance findings", h2))
story.append(finding(
    1, "Lawfulness, purpose limitation, and transparency",
    "Articles 5, 6, 9, 13, and 14 require a defined purpose and lawful basis for each operation, an Article 9 condition where relevant, and clear notice. The evidence does not separate support handling from AI structuring, RAG, logging, analytics, or model improvement.",
    "Create a purpose and lawful-basis register, Article 9 rule, and AI privacy notice. Prohibit training and unrelated reuse by default.",
    "Yes, controller's DPO or legal counsel."))
story.append(Spacer(1, 1.3 * mm))
story.append(finding(
    2, "Processor governance and international transfers",
    "Articles 28 and 44-49 require processor terms and a valid transfer route where Chapter V applies. Vendors are visible, but contracts, regions, subprocessors, retention settings, and transfer evidence are absent.",
    "Complete a vendor and transfer register; execute DPAs; verify adequacy or SCCs; perform transfer assessments where required; document safeguards.",
    "Yes, procurement, security, and DPO."))
story.append(Spacer(1, 1.3 * mm))
story.append(finding(
    3, "DPIA screening and sensitive-data safeguards",
    "AI evaluation, innovative technology, potentially sensitive free text, data combination, and scale may satisfy multiple EDPB high-risk criteria. No DPIA screen or decisive facts were supplied.",
    "Complete a documented screen before real-data use. Conduct a full DPIA where high risk is likely, especially at scale or with sensitive, vulnerable-person, or consequential-decision data.",
    "Yes, controller and DPO."))

story.append(PageBreak())
story.append(p("3. Compliance findings, continued", h2))
story.append(finding(
    4, "Immutability, retention, accuracy, and rights",
    "A static JSON record improves traceability but can conflict with Articles 5(1)(d)-(e), 16-18, 25, and 32 if inaccurate data cannot be corrected, eligible data cannot be erased/restricted, or replicas persist across vectors and reports.",
    "Use tamper-evident versioning, correction events, restriction flags, legal-hold-aware deletion, source-to-vector lineage, propagation receipts, and retention by record type.",
    "Yes, architecture, security, and DPO."))
story.append(Spacer(1, 1.5 * mm))
story.append(finding(
    5, "Automated decisions and meaningful human review",
    "The presentation and discussion support an intended human-in-the-loop design: reports route to a consultant and no direct automated consequential action is demonstrated. This appears consistent with avoiding a solely automated Article 22 decision, but no authenticated approval gate, override record, or technical block is shown.",
    "Preserve the advisory design; require a trained reviewer to inspect sources, correct data, reject recommendations, and record final action. Test that no connector bypasses approval.",
    "Yes, product owner and DPO."))

story.append(p("4. Specific GDPR obligations checklist", h2))
rows = [
    ["Obligation", "Assessment", "Evidence note"],
    ["Lawful basis for each purpose", "Gap identified", "No Article 6/9 register is presented"],
    ["Purpose limitation", "Appears met: design", "Support intake, approved RAG, and delivery; exclude secondary reuse"],
    ["Data minimisation", "Appears met: prototype", "Secret-data rejection and fictional examples; production test pending"],
    ["Roles and DPAs", "Gap identified", "Role candidates mapped; Article 28 evidence absent"],
    ["International transfers", "Gap identified", "Vendors named; regions and mechanisms absent"],
    ["DPIA if required", "Gap identified", "Risk indicators exist; DPIA screen absent"],
    ["Article 22 safeguard", "Appears met: design", "Consultant review intended; enforceable gate and override log absent"],
    ["AI privacy notice", "Gap identified", "No Articles 13/14 notice shown"],
    ["Rights within deadlines", "Gap identified", "Cross-store correction/deletion path not shown"],
]
table_rows = [[p(c, tiny if i else ParagraphStyle("th", parent=tiny, fontName="Helvetica-Bold", textColor=WHITE)) for c in row] for i, row in enumerate(rows)]
check = Table(table_rows, colWidths=[57 * mm, 33 * mm, doc.width - 90 * mm], repeatRows=1)
check.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), NAVY),
    ("BACKGROUND", (0, 1), (-1, -1), PALE),
    ("BOX", (0, 0), (-1, -1), 0.5, LINE),
    ("INNERGRID", (0, 0), (-1, -1), 0.25, LINE),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("LEFTPADDING", (0, 0), (-1, -1), 4),
    ("RIGHTPADDING", (0, 0), (-1, -1), 4),
    ("TOPPADDING", (0, 0), (-1, -1), 2.2),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
]))
story.append(check)

story.append(p("5. Overall recommendation", h2))
rec = Table([[p("<b>PROCEED WITH CONDITIONS.</b> Continue architecture work and synthetic-data testing, but do not process real customer-support data in production until the controller documents purposes and lawful bases, approves a DPIA-screening decision, contracts every processor, verifies transfers/regions, sets retention, implements rights propagation, filters unnecessary and sensitive content, and proves meaningful human approval before consequential action. The intake-investigation separation is a useful security pattern, but it is not compliance evidence by itself.", callout)]], colWidths=[doc.width])
rec.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#E7F5EC")),
    ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#2A7B4F")),
    ("LEFTPADDING", (0, 0), (-1, -1), 6),
    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
    ("TOPPADDING", (0, 0), (-1, -1), 4),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
]))
story.append(rec)

story.append(p("6. What this report is not", h2))
story.append(p("This report is not a legal opinion, not a DPIA, and not a certification of compliance. The client should obtain qualified legal or DPO review before relying on it.", body))
story.append(p(
    "<b>Principal sources:</b> <a href='https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng'>GDPR</a> | "
    "<a href='https://www.edpb.europa.eu/documents/guideline/automated-decision-making-and-profiling_en'>EDPB Article 22 guidance</a> | "
    "<a href='https://www.edpb.europa.eu/documents/guideline/data-protection-impact-assessments-high-risk-processing_en'>EDPB DPIA guidance</a> | "
    "<a href='https://www.edpb.europa.eu/sme/be-compliant/international-data-transfers_en'>EDPB transfer guide</a>. Full source map is included in the repository.", source))

doc.build(story)
print(OUT)
