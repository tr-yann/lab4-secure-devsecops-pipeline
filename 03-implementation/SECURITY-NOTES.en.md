# Security demonstration boundaries

The file `app.py` is an intentionally vulnerable training fixture used to demonstrate SAST detection of hard-coded values, weak password hashing, SQL injection and unsafe debug configuration. It is not a deployable application and must never be exposed to a network or used with real credentials or data.

For a safer implementation pattern, see `secure_app.py` and its tests. The companion implementation demonstrates parameterised SQL, Werkzeug password hashing, input validation and the deliberate absence of an improvised bearer token. It is still a teaching example, not a production identity system.

The CI pipeline should treat findings in the vulnerable fixture as expected training findings and should not package or deploy that fixture. Production release gates must scan the deployable application separately.


## CI interpretation

The `secure-pipeline.yml` workflow deliberately scans `app.py` and is expected to return a failed security-gate result when Semgrep detects the seeded weaknesses. This is a negative security test, not a reason to suppress the finding. The independent repository-quality workflow must remain green. The container build uses only `secure_app.py` through `wsgi.py`; the vulnerable fixture is not copied into the image. Container scanning runs even after the expected SAST failure so its result is still collected.


## Expected SAST evidence

The 15 December 2026 run detected seven findings in the seeded fixture, including these rule families:

- `python.django.security.injection.tainted-sql-string.tainted-sql-string`
- `python.flask.security.injection.tainted-sql-string.tainted-sql-string`
- `python.sqlalchemy.security.sqlalchemy-execute-raw-query.sqlalchemy-execute-raw-query`

The workflow now repeats the scan in JSON mode and asserts that all three expected rule IDs are present. This verification step must pass; the original blocking Semgrep step remains failed by design. If the expected findings disappear, the verification step fails because the negative test is no longer exercising the intended weaknesses.

The secure companion is built as a multi-stage image. Its final runtime stage excludes build tooling, runs as UID 10001, passes an HTTP health smoke test, and is scanned by Trivy. A successful Trivy result applies to that exact image tag and scan run only.


## Additional authentication regression assurance

The secure companion test suite now includes SQL-injection authentication-bypass regression, verification that stored credentials are one-way password hashes, confirmation that the teaching endpoint does not issue an improvised bearer token, and checks that the health endpoint discloses no environment or database details.

These tests strengthen the demonstration's regression evidence. They do not convert the sample Flask/SQLite application into a production identity service. Production still requires a managed identity provider, rate limiting, session lifecycle controls, secure deployment configuration, monitoring and independent security review.
