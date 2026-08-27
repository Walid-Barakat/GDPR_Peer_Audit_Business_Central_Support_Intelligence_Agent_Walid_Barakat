# Stretch Remediation Plan: Immutable Handoff and Data-Subject Rights

## Significant finding

The one-way static JSON handoff protects the original customer account from downstream model modification. However, “immutable” must not mean permanently inaccurate, unrestricted, or undeletable. Without a lifecycle design, the JSON, Pinecone vectors, prompts, investigation reports, and delivered copies may frustrate GDPR accuracy, rectification, restriction, erasure, and storage-limitation duties.

## Artifact that closes the gap

Produce a **Record Lineage, Correction, Retention, and Erasure Specification** containing:

1. A stable case ID and source-record ID propagated to JSON, vector metadata, prompts/logs, reports, Jira, ServiceNow, email, and Teams.
2. A signed or hashed original event that remains tamper-evident.
3. A correction event that supersedes inaccurate content without silently rewriting history.
4. A restriction flag enforced before retrieval, model calls, publication, or consultant action.
5. A retention schedule by record type, purpose, and legal-hold basis.
6. An authorised erasure job that deletes eligible live data, vectors, metadata, derived reports, and delivery copies, or irreversibly de-links audit material that must legally remain.
7. A propagation receipt showing success, failure, retry, owner, timestamp, and every destination.
8. A data-subject request test using synthetic records, including access, correction, restriction, and deletion.

## Ownership

- **Accountable:** Controller's product owner
- **Legal approval:** Controller's DPO or privacy counsel
- **Technical implementation:** System architect and integration owner
- **Verification:** Security/privacy tester independent of the implementation
- **Vendor evidence:** Procurement/vendor-management owner

## Timeline

- Days 1-3: inventory stores, replicas, identifiers, and retention/legal-hold rules.
- Days 4-7: approve the lifecycle specification and role responsibilities.
- Weeks 2-3: implement lineage, correction, restriction, erasure, and delivery receipts.
- Week 4: run synthetic rights tests, remediate failures, and obtain DPO sign-off before live-data use.

## Closure evidence

A regulator-facing evidence pack should include the approved specification, Article 30 record, DPIA screen, test dataset, execution logs, screenshots or API receipts from every destination, exception records, vendor deletion confirmations, sign-off, and a scheduled re-test date. A diagram or policy alone does not close the gap; the controller must demonstrate that the workflow works end to end.

