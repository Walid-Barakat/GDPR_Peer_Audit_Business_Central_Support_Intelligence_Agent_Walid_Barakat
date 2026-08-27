# GitHub Submission Workflow

## Recommended repository name

`GDPR_Peer_Audit_Business_Central_Support_Intelligence_Agent_Walid_Barakat`

The repository should contain the contents of this folder at its root, not an additional nested folder.

## Before the debrief

1. Send `03_Clarifying_Questions_Log.md` to Nuno without sharing the provisional conclusions first.
2. Record his factual responses and evidence in the response table.
3. Update only findings that the new evidence genuinely changes.
4. Rebuild the PDF with `python3 tools/build_peer_audit_pdf.py`.

## Complete Phase 5

1. Present the report without interruption.
2. Give Nuno five minutes to respond.
3. Compare lawful-basis selections.
4. Compare DPIA conclusions against the EDPB criteria.
5. Compare gap lists.
6. Complete and jointly confirm the two-to-three-sentence closing note in `05_Debrief_Record_and_Joint_Closing_Note.md`.

## Validate the package

From the repository root:

```bash
bash tools/validate_submission.sh
```

The validator should report `PASS`. Before the debrief it will also state that the joint note is pending. That pending status is legitimate during independent review but must be resolved before final submission.

## Create or update GitHub repository

```bash
git init
git branch -M main
git add README.md *.md *.pdf references tools
git commit -m "Complete independent GDPR peer audit of Nuno's support agent"
git remote add origin https://github.com/Walid-Barakat/GDPR_Peer_Audit_Business_Central_Support_Intelligence_Agent_Walid_Barakat.git
git push -u origin main
```

If the remote already exists:

```bash
git remote set-url origin https://github.com/Walid-Barakat/GDPR_Peer_Audit_Business_Central_Support_Intelligence_Agent_Walid_Barakat.git
git add -A
git commit -m "Update GDPR peer audit after debrief"
git push
```

## Final hygiene check

- Repository contains only this lab.
- README names Nuno and the audited project.
- Filenames are descriptive.
- The main audit PDF is exactly two pages.
- No `.env`, secrets, raw tickets, customer data, personal notes, or unrelated project files are present.
- The joint closing note is completed by both participants.
- The submitted URL opens while signed out or has the access level required by the course.

