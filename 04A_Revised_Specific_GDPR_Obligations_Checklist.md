# Revised Specific GDPR Obligations Checklist

## Evidence basis

This revision uses the presentation video and its discussion content, including the demonstrated architecture, intake guardrails, fictional or replaced demonstration identifiers, consultant-review routing, and reported repository tests. The classification distinguishes:

- **Appears met at design or prototype level:** the video or discussion supplies positive evidence, but production verification may remain.
- **Gap identified:** the required legal, contractual, operational, or technical evidence was not presented.

## Revised checklist

| GDPR obligation | Revised assessment | Evidence from presentation and discussion | Remaining action |
|---|---|---|---|
| Lawful basis identified for each processing purpose | **Gap identified** | The presentation explains the operational purpose but does not identify an Article 6 basis for intake, AI structuring, RAG investigation, logging, or delivery. It does not identify an Article 9 condition for sensitive free text | Produce a purpose-by-purpose lawful-basis register, LIA where legitimate interests is used, and Article 9 handling rule |
| Purpose limitation respected | **Appears met at design level** | Agent 1 structures support intake, Agent 2 investigates using an approved enterprise corpus, and n8n delivers the resulting report for support handling. Knowledge ingestion is separated from ticket intake, and no model-training purpose is demonstrated | Document that live tickets, reports, and embeddings will not be reused for model training, marketing, employee evaluation, or unrelated analytics without a separate assessment |
| Data minimisation | **Appears met at prototype level** | The questioning logic rejects requests for passwords, payment-card data, social-security numbers, tokens, and similar secrets. Demonstration examples use fictional or replaced names, organisations, and identifiers | Complete a field-by-field necessity test; filter special-category content and credentials before LLM/RAG calls; test production attachments, logs, prompts, and outputs |
| Controller/processor roles mapped and DPAs in place | **Gap identified** | The deploying organisation can be provisionally mapped as controller; the builder is a processor only when operating or accessing live data under instructions; Microsoft, Pinecone, the model provider, n8n host, and delivery services are processor candidates | Confirm roles in writing; execute Article 28 DPAs; approve subprocessors; document controller instructions and builder access |
| International-transfer mechanism documented | **Gap identified** | The presentation identifies Microsoft, Pinecone, email, Jira, ServiceNow, and Teams destinations, but does not show tenant regions, remote-access countries, adequacy status, SCCs, or transfer-impact assessments | Build a transfer register and verify the mechanism, service region, subprocessor chain, supplementary safeguards, and key control for each enabled service |
| DPIA conducted if required | **Gap identified** | The system combines innovative AI, customer free text, inferred ticket data, RAG, multiple destinations, and possible sensitive information. Neither a DPIA screen nor a completed DPIA is presented | Complete and approve an Article 35 screening before real-data deployment; conduct a full DPIA if the final facts indicate likely high risk |
| Article 22 safeguard in place if automated decisions affect people | **Appears met at design level, implementation incomplete** | The system is presented as empowering human consultants; investigation reports are routed for consultant review, and no automatic denial, closure, refund, access restriction, or similar consequential action is demonstrated | Add an authenticated accept/reject gate, source review, correction and override controls, decision logging, and a technical block preventing downstream consequential action before approval |
| Privacy notice covers AI processing | **Gap identified** | No customer-facing privacy notice is shown in the Dynamics 365 intake flow or discussed as a completed artifact | Add Articles 13/14 information covering purposes, legal bases, AI involvement, recipients, transfers, retention, rights, complaint route, and any consequential automated processing |
| Data-subject rights can be operationalised within deadlines | **Gap identified** | The one-way immutable JSON handoff supports traceability, but no correction, restriction, erasure, access, objection, or deletion-propagation workflow is demonstrated across JSON, Pinecone, logs, reports, email, Jira, ServiceNow, and Teams | Implement case-level lineage, correction events, restriction flags, retention, erasure propagation, destination receipts, exception handling, and synthetic end-to-end rights tests |

## Corrected conclusion

The presentation provides enough evidence to remove every undifferentiated `Cannot determine` entry. It does not make every obligation compliant. Instead, it supports three conditional positive findings and confirms six documentary or implementation gaps:

- **Conditional positive evidence:** purpose limitation, data minimisation, and human review.
- **Confirmed gaps:** lawful-basis documentation, DPAs and role confirmation, international-transfer documentation, DPIA screening, AI privacy information, and operational data-subject rights.

The overall recommendation remains **Proceed with conditions for development and synthetic-data testing. Do not use real customer data in production until the identified gaps are closed and evidenced.**

## Legal references

- [GDPR, Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)
- [EDPB automated decision-making and profiling guidance](https://www.edpb.europa.eu/documents/guideline/automated-decision-making-and-profiling_en)
- [EDPB DPIA guidance](https://www.edpb.europa.eu/documents/guideline/data-protection-impact-assessments-high-risk-processing_en)
- [EDPB international-transfer guidance](https://www.edpb.europa.eu/sme/be-compliant/international-data-transfers_en)
