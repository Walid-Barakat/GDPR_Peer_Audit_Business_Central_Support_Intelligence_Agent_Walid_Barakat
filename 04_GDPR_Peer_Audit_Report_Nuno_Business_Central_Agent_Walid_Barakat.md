# GDPR Peer Audit Report

**System:** Business Central Support Intelligence Agent  
**Builder:** Nuno (`XPD-Nuno`)  
**Independent auditor:** Walid Barakat  
**Evidence date:** 27 August 2026  
**Controlling paginated version:** `04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.pdf` (two pages)

## 1. System summary

The project is a multi-agent customer-support system connected to a Microsoft Dynamics 365 Business Central support portal. Agent 1 asks follow-up questions and converts a customer's free-text request into a structured ticket. A static JSON “one-way glass wall” hands that record to Agent 2, which uses Pinecone-backed RAG and enterprise documents to investigate the case and generate an investigation report. n8n can distribute that report to email, Jira, ServiceNow, and Microsoft Teams for human-consultant use.

**Evidence boundary:** The supplied README is an architectural scaffold, not the one-page processing brief required by the lab. Exact fields, scale, lawful bases, service regions, vendor terms, retention, and rights procedures were not supplied. All conclusions below are therefore provisional and evidence-bounded.

## 2. Data and role map

The system likely processes customer identity and account data, support conversation and attachments, structured ticket fields, static JSON records, RAG documents/chunks/embeddings, prompts and tool logs, generated inferences, investigation reports, delivery records, and operational telemetry. Free text can reveal Article 9 data even where no sensitive field is intentionally collected. The deploying organisation is provisionally the controller. Nuno's team is a processor only if it hosts, operates, or accesses live data under instructions. Microsoft, Pinecone, the LLM/embedding provider, n8n host, Jira, ServiceNow, and email services are processor or subprocessor candidates. The evidence does not establish service regions, DPAs, transfer mechanisms, or remote-access countries.

## 3. Compliance findings

### Finding 1 - Lawfulness, purpose limitation, and transparency

**Severity:** Significant  
**Description:** GDPR Articles 5, 6, 9, 13, and 14 require a specific purpose and lawful basis for each processing operation, an additional Article 9 condition where sensitive data is processed, and clear information to data subjects. The brief does not distinguish necessary support handling from AI structuring, RAG investigation, logging, analytics, or model improvement.  
**Recommended action:** Create a purpose-by-purpose record, lawful-basis assessment, Article 9 handling rule, and privacy notice. Prohibit training or unrelated reuse by default.  
**Escalation:** Yes, to the controller's DPO or legal counsel.

### Finding 2 - Processor governance and international transfers

**Severity:** Significant  
**Description:** Articles 28 and 44-49 require processor terms and a valid transfer route where Chapter V applies. Vendors and destinations are visible, but contracts, subprocessors, regions, retention settings, and transfer evidence are absent.  
**Recommended action:** Complete a vendor/transfer register; execute DPAs; verify adequacy or SCCs; perform transfer assessments where required; document encryption, access, and key controls.  
**Escalation:** Yes, to procurement, security, and the DPO.

### Finding 3 - DPIA screening and special-category safeguards

**Severity:** Significant  
**Description:** AI-supported evaluation, innovative technology, potentially sensitive free text, dataset combination, and scale may satisfy multiple EDPB high-risk criteria. The evidence does not show a DPIA screen or the facts needed for a final Article 35 conclusion.  
**Recommended action:** Complete and approve a documented DPIA screen before real-data deployment. Conduct a full DPIA if high risk is likely, especially at scale or where sensitive/vulnerable-person data or consequential decisions are involved.  
**Escalation:** Yes, to the controller and DPO.

### Finding 4 - Immutability, retention, accuracy, and rights

**Severity:** Significant  
**Description:** A static JSON audit record improves traceability but can conflict with Articles 5(1)(d)-(e), 16-18, 25, and 32 if inaccurate data cannot be corrected, eligible data cannot be erased or restricted, or replicas persist indefinitely across vectors and reports.  
**Recommended action:** Use tamper-evident versioning, correction events, legal-hold-aware deletion, source-to-vector lineage, and automated propagation across all destinations. Define retention by record type.  
**Escalation:** Yes, to architecture, security, and the DPO.

### Finding 5 - Automated decisions and meaningful human review

**Severity:** Significant implementation condition  
**Description:** The presentation and discussion support an intended human-in-the-loop design: the investigation report is routed to a consultant, and no direct automated consequential action was demonstrated. This appears consistent with avoiding a solely automated Article 22 decision. However, the evidence does not show an authenticated accept/reject gate, an override record, or a technical block preventing downstream action before review.  
**Recommended action:** Preserve the advisory design; require a trained reviewer to inspect sources, correct data, reject recommendations, and record the final action. Test that no downstream connector bypasses approval.  
**Escalation:** Yes, to product owner and DPO.

## 4. Specific GDPR obligations checklist

| Obligation | Assessment | Note |
|---|---|---|
| Lawful basis for each purpose | Gap identified | Neither the presentation nor discussion documents an Article 6 basis by purpose or an Article 9 condition |
| Purpose limitation | Appears met at design level | Intake, investigation, approved-corpus RAG, and delivery serve support resolution; model training and unrelated analytics must remain excluded |
| Data minimisation | Appears met at prototype level | Intake rejects passwords, card data, social-security numbers, tokens, and similar secrets; examples use fictional or replaced identifiers; production field necessity remains to be tested |
| Roles and DPAs | Gap identified | Controller and processor candidates can be mapped, but signed Article 28 terms and subprocessor approvals are not evidenced |
| International transfers | Gap identified | Microsoft, Pinecone, and delivery vendors are identified, but regions, remote access, adequacy/SCCs, and transfer assessments are not evidenced |
| DPIA if required | Gap identified | Multiple high-risk indicators require a documented screen; none is shown or discussed |
| Article 22 safeguard | Appears met at design level, implementation incomplete | Report routes to a consultant and no direct automated consequential action is shown; enforceable approval and override logging remain absent |
| Privacy notice covers AI | Gap identified | No Article 13/14 notice explaining AI-supported intake, investigation, recipients, retention, or rights is shown |
| Rights within deadlines | Gap identified | Cross-store correction/deletion path not shown |

## 5. Overall recommendation

**Proceed with conditions.** Continue architecture work and synthetic-data testing, but do not process real customer-support data in production until the controller documents the purposes and lawful bases, approves a DPIA screening decision, contracts every processor, verifies transfers and regions, sets retention, implements rights propagation, filters unnecessary and sensitive content, and proves meaningful human approval before consequential action. The separation between intake and investigation is a useful security pattern, but it is not compliance evidence by itself.

## 6. What this report is not

This report is not a legal opinion, not a DPIA, and not a certification of compliance. The client should obtain qualified legal or DPO review before relying on it.

## Principal sources

- [GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)
- [EDPB automated decision-making guidance](https://www.edpb.europa.eu/documents/guideline/automated-decision-making-and-profiling_en)
- [EDPB DPIA guidance](https://www.edpb.europa.eu/documents/guideline/data-protection-impact-assessments-high-risk-processing_en)
- [EDPB international-transfer guide](https://www.edpb.europa.eu/sme/be-compliant/international-data-transfers_en)
