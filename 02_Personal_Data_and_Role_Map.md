# Personal Data and Role Map

## 1. Personal-data summary

`Cross-border status` means the evidence needed to determine a GDPR Chapter V transfer, not merely the vendor's headquarters.

| Data category | Source | Purpose | Cross-border status | Special category? | Evidence status |
|---|---|---|---|---|---|
| Customer identity and account/contact identifiers | Dynamics 365 account and support portal | Authenticate, associate, and manage the case | Cannot determine | Normally no | Likely, not field-level confirmed |
| Support request and follow-up conversation | Customer free text and Agent 1 dialogue | Understand and structure the request | Cannot determine | Possible or inferable | Confirmed category, exact fields unknown |
| Attachments, logs, error details, and transaction references | Customer or connected business system | Diagnose the problem | Cannot determine | Possible | Cannot determine from supplied brief |
| Structured ticket fields and extracted entities | Agent 1 output | Validate and hand off the case | Cannot determine | Inherits source sensitivity | Confirmed by video |
| Static intake JSON | Agent 1 / local or hosted file store | Audit trail and Agent 2 input | Cannot determine | Inherits source sensitivity | Confirmed design, storage controls unknown |
| Enterprise knowledge documents, chunks, embeddings, and metadata | Gradio upload to RAG/Pinecone | Ground Agent 2 in approved information | Pinecone region and access unknown | Possible if documents contain personal data | Upload and Pinecone confirmed; content unknown |
| Tool queries, prompts, responses, and model logs | Agents, LLM, retrieval tools | Investigation and troubleshooting | LLM and tool regions unknown | Possible | Processing likely; provider/settings unknown |
| Investigation report and inferred conclusions | Agent 2 | Advise a human consultant | Destination regions unknown | Possible | Confirmed by video |
| Delivery and collaboration records | n8n, email, Jira, ServiceNow, Teams | Notify, assign, and document support work | Tenant and hosting regions unknown | Inherits report content | Potential destinations confirmed |
| Operational telemetry | Dynamics, agents, n8n, vendors | Security, debugging, and service operation | Cannot determine | Usually no, but prompt logs may inherit sensitivity | Not documented |

## 2. Role map

Roles depend on who determines purposes and essential means. Contract labels alone do not decide the GDPR role.

| Entity | Provisional GDPR role | Processing activity | DPA needed? | Evidence status |
|---|---|---|---|---|
| Organisation deploying the support system for its customers | Controller | Determines why support data is collected, investigated, retained, and disclosed | N/A as controller, but must appoint processors under Article 28 | Client identity and governance not supplied |
| Nuno or builder team | Processor if hosting, operating, or accessing live data under client instructions; otherwise software supplier outside the live processing chain | Development, maintenance, support access, or managed operation | Yes if processing personal data on the controller's behalf | Cannot determine |
| Microsoft for Dynamics 365 / Business Central and Teams cloud services | Processor or subprocessor for customer data, subject to service terms and configuration | Intake, customer records, collaboration, and system logs | Yes, normally through Microsoft contractual terms/DPA | Services evidenced; contract and tenant configuration not supplied |
| Pinecone | Processor or subprocessor if personal data is indexed | Vector storage, embedding-related functions, retrieval, metadata | Yes | Service evidenced; DPA, region, subprocessor, and deletion settings not supplied |
| LLM and embedding provider | Processor or subprocessor, unless it determines an independent reuse purpose | Prompt, response, inference, embedding, logging | Yes; separate role assessment if training/reuse occurs | Provider and terms not identified |
| n8n operator/host | Processor or subprocessor if workflow data passes through hosted infrastructure | Orchestration, logs, credentials, and delivery | Yes unless wholly self-hosted and controlled by the controller | Hosting model not identified |
| Atlassian Jira, ServiceNow, email provider | Processor/subprocessor when enabled | Case delivery, storage, notifications, audit logs | Yes | Shown as potential destinations; activation and terms unknown |
| Human support consultant and authorised client staff | Persons acting under controller authority | Review evidence and decide support action | No separate DPA if employees; confidentiality and access authorisation required | Human consultant role supported by presentation |

## 3. International-transfer map

| Service | Question to resolve | Mechanism if data leaves the EEA | Current conclusion |
|---|---|---|---|
| Microsoft services | Tenant region, EU Data Boundary coverage, remote access, selected connected services | Adequacy where available; otherwise SCCs plus transfer assessment and safeguards | Cannot determine from brief |
| Pinecone | Index cloud/region, support access, subprocessors, backup location | Adequacy or SCCs plus transfer assessment and safeguards | Cannot determine from brief |
| LLM/embedding provider | Provider, endpoint type, region, retention, abuse monitoring, training, subprocessors | Adequacy or SCCs plus transfer assessment and safeguards | Cannot determine from brief |
| Jira, ServiceNow, email | Whether enabled; tenant location; recipient countries; subprocessors | Adequacy or SCCs plus transfer assessment and safeguards | Cannot determine from brief |
| n8n | Self-hosted or cloud; execution-data storage and support access | Adequacy or SCCs plus transfer assessment and safeguards | Cannot determine from brief |

The controller should maintain a transfer register that records data categories, recipient, country, remote-access country, purpose, legal mechanism, DPA, subprocessor list, retention, encryption, and key control. Vendor marketing claims alone are not evidence that a specific deployment is compliant.

