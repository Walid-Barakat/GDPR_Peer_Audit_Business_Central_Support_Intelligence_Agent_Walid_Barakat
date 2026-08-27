# Clarifying Questions Log

These questions are part of the audit trail. They should be sent before the final opinion, without discussing the provisional audit conclusions.

| No. | What I need to know | Why it matters | Provisional assumption without an answer |
|---:|---|---|---|
| 1 | Which exact fields, attachments, identifiers, conversation content, logs, and inferred values are collected at each stage, and at what scale? Are real customer records used in development or demonstration? | Articles 5(1)(c), 9, 13/14, 30, and 35; determines minimisation, transparency, special-category risk, records of processing, and DPIA threshold | Free text can contain any personal or special-category data. Development should use synthetic or properly de-identified records until the inventory is confirmed |
| 2 | Who is the controller; does Nuno's team host or support the system; and which exact vendors, regions, subprocessors, retention settings, training settings, and DPAs apply to Dynamics 365, Pinecone, the LLM/embedding service, n8n, Jira, ServiceNow, email, and Teams? | Articles 24, 26, 28, 32, and 44-49; fixes roles, processor terms, security responsibility, and international-transfer mechanism | The deploying customer is controller. Every external service handling case content is treated as a processor candidate. No transfer mechanism is assumed to be evidenced |
| 3 | What lawful basis applies to each purpose: account administration, support resolution, AI structuring, RAG investigation, security logging, analytics, and any reuse for model improvement? How is Article 9 data handled? | Articles 5(1)(a)-(b), 6, 9, 13/14, and 21; one basis cannot be presumed to cover every secondary use | Contract may support necessary case handling, while legitimate interests may support proportionate operational processing after an LIA. Model training and unrelated analytics are prohibited unless separately assessed |
| 4 | What decisions can the agents or n8n make automatically? Can the system change priority, deny support, close a case, suspend access, issue a refund, evaluate a person, or trigger another consequential action? What can the consultant review and override? | Articles 22 and 35; meaningful human involvement must occur before a legal or similarly significant effect | The system only structures and investigates. A trained consultant independently verifies evidence and decides every consequential action |
| 5 | How can a person obtain access, correct a false extraction, restrict processing, object, or request deletion across Dynamics, JSON files, prompts/logs, Pinecone vectors/backups, reports, email, Jira, ServiceNow, and Teams? What are the retention periods and legal holds? | Articles 5(1)(d)-(e), 12-21, 25, and 32; tests whether rights can be operationalised across replicas | “Immutable” means tamper-evident and versioned, not permanently undeletable. A correction event supersedes inaccurate content, and an authorised deletion workflow removes or irreversibly de-links eligible data across every store |

## Response log

| No. | Teammate response | Evidence supplied | Does the provisional position change? |
|---:|---|---|---|
| 1 | Pending | Pending | Pending |
| 2 | Pending | Pending | Pending |
| 3 | Pending | Pending | Pending |
| 4 | Pending | Pending | Pending |
| 5 | Pending | Pending | Pending |

