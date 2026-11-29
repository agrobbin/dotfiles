---
paths:
  - "**/{test,spec}/**"
  - "**/*_{test,spec}.rb"
  - "**/test_*.py"
---

# Writing tests

- **NEVER** write a test that mocks every collaborator and asserts the code's own query text, params or metric names back. It proves nothing about behavior. When the only logic is the query, say there is no meaningful unit test and how the change will be verified instead (e.g. job metrics, a real run).
- **PREFER** stubbing an external service at the HTTP boundary (e.g. WebMock `stub_request(...).to_raise(...)` / `.to_return(...)`) over a hand-built test double class. A double hard-codes assumptions about the library's internals; the real client exercises them. Reach for a double only when there is no HTTP boundary.
- **ALWAYS** inline string literals at each assertion, stub and fixture. Don't extract `FOO = 'value'` constants to DRY up repeated literals; a test should read on its own.
