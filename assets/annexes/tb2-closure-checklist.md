# TB2 closure checklist

This checklist separates technical evidence already recorded from team-owned materials that must still be supplied before the final release review.

| Item | Status | Evidence or dependency |
| --- | --- | --- |
| S4-T13 SMTP recovery | In Process | Azure settings, received recovery email and successful reset are recorded in `assets/evidence/tb2/`. Team review and an authorized commercial-contact delivery test remain open. |
| S4-T14 Trello traceability | In Process | `assets/evidence/tb2/trello-sprint4.json` records the public board, card URLs, identifiers, estimates and observed statuses. A dated board capture still needs to be attached to the report. |
| S4-T15 autonomous validation | To-do | Requires authentic sessions, correct profiles, participant consent and completed validation forms. |
| S4-T16 About-the-Product | To-do | Requires the final published video URL and permission verification. |
| S4-T17 About-the-Team | To-do | Requires the real meeting, retrospective, member testimonies and published video URL. |
| S4-T18 TB2 presentation | To-do | Requires the final presentation, recorded exposition and participation evidence. |
| S4-T19 Team Leader evaluation | To-do | Requires Alexander's real evaluation and date. |
| S4-T20 final package | To-do | Requires the final report export, complementary files, permissions and final URL review. |

## Technical checks already recorded

- Public Scalar and OpenAPI endpoints are linked in the API documentation.
- Published frontend, landing and API URLs are recorded in the deployment evidence.
- Account isolation, analytics and report evidence already have annex files.
- SMTP secrets are kept in private Azure App Service settings and are not stored in Git.

The report must not claim final closure until the team-owned dependencies above are supplied and reviewed.
