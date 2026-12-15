# Security demonstration boundaries

The file `app.py` is an intentionally vulnerable training fixture used to demonstrate SAST detection of hard-coded values, weak password hashing, SQL injection and unsafe debug configuration. It is not a deployable application and must never be exposed to a network or used with real credentials or data.

For a safer implementation pattern, see `secure_app.py` and its tests. The companion implementation demonstrates parameterised SQL, Werkzeug password hashing, input validation and the deliberate absence of an improvised bearer token. It is still a teaching example, not a production identity system.

The CI pipeline should treat findings in the vulnerable fixture as expected training findings and should not package or deploy that fixture. Production release gates must scan the deployable application separately.


## CI interpretation

The `secure-pipeline.yml` workflow deliberately scans `app.py` and is expected to return a failed security-gate result when Semgrep detects the seeded weaknesses. This is a negative security test, not a reason to suppress the finding. The independent repository-quality workflow must remain green. The container build uses only `secure_app.py` through `wsgi.py`; the vulnerable fixture is not copied into the image. Container scanning runs even after the expected SAST failure so its result is still collected.
