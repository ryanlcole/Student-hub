# Data classification and boundaries

| Classification | Examples | Demo boundary |
|---|---|---|
| Public | Official public links, fictional listings, original public study examples | Static links or permitted source snapshot |
| Restricted | Licensed course content, instructor materials, moderation evidence | Only specifically authorized fictional/nonconfidential examples; no restricted real material |
| Private | GPA, notes, schedules, resumes, assessment/portfolio data | Fictional local state only; never ordinary AI exports |
| Highly restricted | Credentials, actual student identifiers, real patient or financial records | Prohibited in demo; no storage or export |

Current storage: student-hub-v1 localStorage and student-hub-portfolio IndexedDB; neither encrypted by app. Changes do not delete or rewrite stored user records. Source snapshot v2 is an intentionally incompatible external format; replace older exported copies manually. KSA and course fields omitted; local KSA UI data remains intact. MCP accepts declared sources only; metadata and text can still contain sensitive content, so review and permission are mandatory. Deleting local content does not revoke previous downloads or AI retrieval. Production requires schema migrations, explicit consent, data lineage, deletion/backup policies, tenant isolation and recovery tests.
