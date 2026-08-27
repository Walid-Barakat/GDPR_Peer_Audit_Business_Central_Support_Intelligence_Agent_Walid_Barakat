#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$repo_dir"

required=(
  "README.md"
  "01_Audit_Evidence_and_Annotations.md"
  "02_Personal_Data_and_Role_Map.md"
  "03_Clarifying_Questions_Log.md"
  "04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.md"
  "04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.pdf"
  "04A_Revised_Specific_GDPR_Obligations_Checklist.md"
  "Complete_GDPR_Peer_Audit_Report_Nuno_Almeida_Business_Central_Support_Agent_Walid_Barakat.pdf"
  "Complete_GDPR_Peer_Audit_Report_Nuno_Almeida_Business_Central_Support_Agent_Walid_Barakat.html"
  "05_Debrief_Record_and_Joint_Closing_Note.md"
  "06_Remediation_Plan_Immutable_Handoff_and_Data_Subject_Rights.md"
  "07_Submission_Workflow_GitHub.md"
  "references/Official_Legal_and_Technical_Sources.md"
  "tools/build_peer_audit_pdf.py"
  "tools/build_complete_audit_report.py"
  "tools/validate_submission.sh"
)

for path in "${required[@]}"; do
  [[ -s "$path" ]] || { echo "FAIL: missing or empty $path"; exit 1; }
done

pages="$(pdfinfo 04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.pdf | awk '/^Pages:/ {print $2}')"
[[ "$pages" == "2" ]] || { echo "FAIL: audit PDF must be exactly 2 pages, found $pages"; exit 1; }

complete_pages="$(pdfinfo Complete_GDPR_Peer_Audit_Report_Nuno_Almeida_Business_Central_Support_Agent_Walid_Barakat.pdf | awk '/^Pages:/ {print $2}')"
[[ "$complete_pages" -ge 8 ]] || { echo "FAIL: complete audit PDF is unexpectedly short: $complete_pages pages"; exit 1; }

grep -q "Teammate:.*Nuno" README.md || { echo "FAIL: README must name the teammate"; exit 1; }
grep -q "Business Central Support Intelligence Agent" README.md || { echo "FAIL: README must name the audited project"; exit 1; }
grep -q "Proceed with conditions" 04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.md || { echo "FAIL: overall recommendation missing"; exit 1; }
grep -q "Appears met at prototype level" 04A_Revised_Specific_GDPR_Obligations_Checklist.md || { echo "FAIL: revised video-evidence checklist missing"; exit 1; }
grep -q "function expandAll" Complete_GDPR_Peer_Audit_Report_Nuno_Almeida_Business_Central_Support_Agent_Walid_Barakat.html || { echo "FAIL: interactive HTML controls missing"; exit 1; }
grep -q "aria-label=\"Search audit report\"" Complete_GDPR_Peer_Audit_Report_Nuno_Almeida_Business_Central_Support_Agent_Walid_Barakat.html || { echo "FAIL: interactive HTML search missing"; exit 1; }
grep -q "not a legal opinion, not a DPIA, and not a certification" 04_GDPR_Peer_Audit_Report_Nuno_Business_Central_Agent_Walid_Barakat.md || { echo "FAIL: disclaimer missing"; exit 1; }
grep -q "Pending joint drafting" 05_Debrief_Record_and_Joint_Closing_Note.md && echo "NOTICE: Phase 5 joint note is still pending. Complete it with Nuno before final submission."

if find . -type f \( -name '.env' -o -name '*.mov' -o -name '*.zip' -o -name '*.log' \) | grep -q .; then
  echo "FAIL: repository contains a secret-prone, oversized, or unrelated file type"
  exit 1
fi

echo "PASS: structure, scope, required content, and two-page report validated."
