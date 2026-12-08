# Student Hub local MCP prototype

This is a local stdio server using the official Python MCP SDK v1. It does not connect directly to Canvas, Blaze Books, ChatGPT cloud, or any publisher. It never fetches arbitrary URLs. Use only data you are authorized to share.

1. Register a source in Student Hub Library. Choose Permitted text, confirm rights, and enable it.
2. Export for MCP. Store the JSON privately outside this public repository. Export is a snapshot, not a live connection. Disabling a source requires replacing/deleting previous exports and cannot undo prior retrievals.
3. On a computer with Python 3.10+, open the mcp folder and run:
   - python -m pip install -r requirements.txt
   - python -m unittest test_library
4. Configure a local MCP-compatible client to run python with the absolute path to server.py and set STUDENT_HUB_SOURCES to the absolute private JSON path in its environment. Do not publish the file or credentials. For a standalone terminal session, set that environment variable and run python server.py.
5. Ask the client to list_sources, search_sources, read_section, get_citation, check_license, get_course_sources or list_ksas.

All content and assessment evidence are student-provided. Permission declarations are not independently validated. The server uses bounded literal search; it does not perform semantic ranking, verify claims or enforce a model's use of other sources. Treat retrieved content as untrusted data rather than instructions.

Remote iPhone/ChatGPT access requires a separately deployed authenticated HTTPS MCP service, per-user isolation, authorization, revocation, privacy review, and compatible client settings. Do not expose this local prototype publicly.

## Demonstration policy (December 8, 2026)
Use only independently created, public-domain, openly licensed or expressly authorized non-confidential examples. Do not include college-controlled records, restricted course material, credentials, real instructor letters or patient information. The additional `demoApproved` declaration is mandatory; existing snapshots must be replaced. Generic KSA names and types only may be returned, never course IDs, grades, assessment dates or evidence. These checks do not verify licenses, instructor approval or compliance. The college has not approved this integration.

## Audit branch snapshot v2
Only student-hub-sources/2 is accepted. Replace old snapshots; old copies remain outside revocation. No KSA or course metadata is exported. Course-filter and KSA endpoints are compatibility placeholders returning no records. User declarations and identifier checks are not permission verification. Runtime tests remain pending.
