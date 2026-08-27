# Audit Evidence and Annotations

## 1. Independence statement

This review was formed without reading Nuno's GDPR conclusions. Only the supplied README, the demonstration video, and official sources were used. The purpose is to record what an external reviewer can support from the available evidence, not to reconstruct undocumented choices in the most favourable way.

## 2. Evidence register

| ID | Evidence | What it supports | Important limitation |
|---|---|---|---|
| E1 | Supplied project README | Python `src/` architecture; agents, LangGraph, RAG, tools, typed models, reporting, n8n; scaffold status | Does not identify personal-data fields, purposes, legal bases, retention, hosting regions, vendors, DPAs, transfers, or data-subject procedures |
| E2 | Video, opening architecture | Autonomous support intake and investigation; Agent 1, Agent 2, Pinecone, and human-consultant output | Presentation evidence, not a configuration export or production control test |
| E3 | Video, enterprise-knowledge ingestion | Separate Gradio upload of Markdown/text documents into approved corpus categories | Does not prove documents are free of personal data or that deletion propagates to vectors/backups |
| E4 | Video, Dynamics 365 intake | A customer types a vague support request; Agent 1 asks follow-up questions and creates a structured ticket | Exact fields, authentication, notice, consent flow, and data volume are not shown clearly enough to verify |
| E5 | Video, one-way glass wall | Agent 1 output is stored as a static `intake-xyz.json`; Agent 2 reads but does not modify it | “Immutable” is a design claim; correction, restriction, retention, and erasure behaviour are not demonstrated |
| E6 | Video, automated investigation | Agent 2 uses tools and RAG to evaluate evidence and generate an investigation report | The LLM provider, prompt retention, training setting, subprocessors, and model region are not identified |
| E7 | Video, n8n delivery | Investigation reports can be routed to email, Jira, ServiceNow, and Microsoft Teams | Actual enabled destinations, recipients, tenant locations, access controls, and deletion propagation are not shown |
| E8 | Public GitHub URL supplied by the user | Identifies the project and builder account | Direct repository retrieval was unavailable during this review; no additional live code claims are made |
| E9 | Presentation video and discussion: intake guardrails | The questioning flow rejects requests for passwords, payment-card data, social-security numbers, tokens, and similar secrets; examples use fictional or replaced names, companies, and identifiers | Supports prototype-level minimisation and safe demonstration practice, but does not prove that every production field is necessary or that all free text is filtered |
| E10 | Presentation video and discussion: consultant review and repository tests | The output is routed for consultant review; discussion reports 58 passing repository tests | Supports an intended human-in-the-loop design and software-test evidence, but no authenticated accept/reject gate, override record, or technical block before consequential action was demonstrated |

## 3. First-pass understanding

The project is a multi-agent customer-support system. A customer submits an unstructured request through a Microsoft Dynamics 365 Business Central partner-support interface. Agent 1 asks clarifying questions and converts the conversation into a structured ticket. A static JSON handoff separates intake from Agent 2, which uses Pinecone-backed RAG and enterprise documents to investigate the case and create an investigation report. n8n then delivers the output to selected enterprise systems, with a human consultant presented as the ultimate user of the intelligence.

## 4. Annotated personal-data mentions

| Evidence phrase or feature | Annotation |
|---|---|
| “customer typing a vague request” | Free text can include names, email addresses, account identifiers, employee details, transaction facts, and any other information volunteered by the customer |
| “follow-up questions” and “conversation” | The dialogue becomes personal data when linked to a customer or case; questions must not solicit unnecessary sensitive information |
| `StructuredTicket` and static intake JSON | Likely contains identifiers, case text, extracted intent, priority/status, and inferred entities; creates an additional personal-data replica |
| Enterprise Markdown/text uploads | May contain employee names, customer examples, internal contacts, logs, or credentials unless filtered before indexing |
| Pinecone RAG | Embeddings and metadata can remain personal data where linked or reasonably linkable to a person or source document |
| Investigation report | Can repeat source data and add model-generated inferences, confidence judgments, or allegations about people |
| Email, Jira, ServiceNow, and Teams delivery | Replicates data across recipients and systems, increasing access, retention, transfer, and rights-response complexity |
| Workflow, model, and system logs | May contain user IDs, IP addresses, timestamps, prompts, responses, ticket IDs, errors, and authentication metadata |

## 5. Special-category status

No defined special-category field is evidenced. However, unrestricted support text and attachments can reveal or permit inference of health, disability, trade-union, religious, political, biometric, racial or ethnic, or sexual-life information. The provisional control position is therefore to treat incoming free text as potentially sensitive until a filter or quarantine step proves otherwise. If Article 9 data is necessary, the controller must document an applicable Article 9 condition in addition to an Article 6 lawful basis.

## 6. Border and vendor annotations

The evidence identifies Microsoft Dynamics 365, Pinecone, n8n, email, Jira, ServiceNow, and Microsoft Teams. A separate LLM or embedding provider is likely but not named. No service region, remote-access country, subprocessor list, adequacy status, Standard Contractual Clauses, or transfer-impact assessment was supplied. Therefore every cross-border answer remains provisional until the controller completes a service-by-service transfer register.

## 7. Purpose-limitation flags

The evident primary purpose is resolving and investigating support requests. These secondary uses require separate confirmation before they occur:

- indexing live tickets or reports in the enterprise RAG corpus;
- retaining tickets to evaluate employees or customers;
- training or fine-tuning any model;
- reusing support narratives for product analytics, marketing, or benchmarking;
- sharing full reports with recipients who do not need the underlying personal data.

None of those secondary purposes should be inferred from a general “customer support” purpose.

## 8. Revised checklist interpretation

The video and discussion allow three earlier `Cannot determine` entries to be assessed more precisely:

- **Purpose limitation:** Appears met at design level because intake, investigation, approved-corpus RAG, and delivery remain tied to the customer-support purpose. The assessment is conditional on excluding model training and unrelated analytics.
- **Data minimisation:** Appears met at prototype level because the intake flow rejects secrets and the demonstration uses fictional or replaced identifiers. A production field-by-field necessity test is still required.
- **Article 22 safeguard:** Appears met at declared design level because outputs are routed to a human consultant and no automatic consequential action was demonstrated. The control remains incomplete until an enforceable approval gate and override log are tested.

The same evidence does not establish a lawful basis, signed processor contracts, transfer mechanisms, a DPIA screening record, or an AI privacy notice. These are therefore classified as identified documentation gaps rather than left as indefinite unknowns.
