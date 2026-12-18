# Pipeline Metrics

## Purpose

Use these measures to understand whether the CI/CD security controls provide useful assurance without creating avoidable delivery friction. Record the measurement period, pipeline version, repository scope and data source whenever results are reported.

## Core measures

| Measure | Definition | Evidence source |
|---|---|---|
| Pipeline duration | Elapsed time from workflow start to completion; report median and 95th percentile over a stated period. | GitHub Actions run metadata |
| Security-gate outcome | Number of runs that pass, fail or are blocked by a security gate, with the reason recorded. | Workflow conclusions and job logs |
| Findings by severity | Findings detected by each scanner, grouped by severity and scanner; deduplicate before aggregating. | Semgrep, dependency and container scan reports |
| Remediation lead time | Time between a finding being accepted and its verified closure. | Issue or remediation register |
| Reopened findings | Findings previously marked resolved that recur in a later scan. | Consecutive scan reports |
| Exception age | Time an approved security exception remains active, including owner and expiry date. | Exception register |

## Interpretation

- Establish a baseline before setting performance targets.
- Compare like-for-like workflow versions and equivalent scan scopes.
- Separate intentionally seeded findings in the training fixture from findings in the secure runtime application.
- Do not interpret a successful workflow as proof that the deployed service is secure or compliant.
- Report false-positive rates only when findings have been reviewed and classified by an accountable person.

## Reporting cadence

Review pipeline performance and open exceptions at least monthly, and after material changes to scanners, build images or release controls. Retain the source run identifiers and report date so results can be reproduced.

## Current evidence status

This repository defines the measures and their evidence sources. It does not publish measured production baselines or claim a verified reduction in vulnerabilities or delivery time. Populate results only from retained workflow evidence.
