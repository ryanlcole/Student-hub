# Student-hub
Universal Student Dashboard — Forsyth Tech Pilot

# Student Hub — Forsyth Tech concept

Independent, unofficial, mobile-first student dashboard inspired by Canvas Student. No Canvas source code or institutional branding assets are included. No student identifiers, credentials, API tokens or live records are bundled.

## Run / publish
Open `index.html` in a browser, or upload it to the root of a GitHub repository. In repository Settings → Pages, choose Deploy from a branch, `main`, `/ (root)`, and Save (Pages availability depends on repository visibility and account plan). The resulting URL will be displayed by GitHub. On iOS, open the hosted page in Safari and use Share → Add to Home Screen.

## Prototype scope
- Responsive home, calendar, personal tasks, resources and inbox launcher.
- Local browser persistence for notes, tasks, onboarding checks and theme.
- Official resource links; authentication remains with each provider.
- Calendar dates and task counts are local, not LMS records. No service worker, push notifications, calendar feed ingestion or cross-device sync yet.
- Future: institution-approved Canvas OAuth/LTI integration through a secure backend. Never put client secrets or private calendar feed URLs into a public repository. ReLiC Ed is a planned integration, not implemented.

Onboarding checklist adapted from https://www.forsythtech.edu/students/student-life/new-student-checklist/ ; campus services from https://www.forsythtech.edu/students/student-life/ .