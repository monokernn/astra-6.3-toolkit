---
name: tool-fixture
description: "Test an agent tool offline. Use when the requested deliverable is fixtures and replay command."
---

# Test an agent tool offline

Inspect the available source and establish a reproducible baseline. Work on a copy. Ask for the missing input if the result depends on it.

Record sanitized example arguments and responses. Stub network I/O. Include timeout and malformed payload cases.

Return fixtures and replay command. Include the exact command or interaction to reproduce it.

**Acceptance** — Confirm zero live calls and bounded retries. Attach evidence, mark unavailable checks and preserve the original.
