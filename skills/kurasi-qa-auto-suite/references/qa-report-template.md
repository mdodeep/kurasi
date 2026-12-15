# QA/QC report: [project or release]

## 1. Summary

- **Overall result:** [PASS / PASS WITH LIMITATIONS / FAIL / BLOCKED]
- **Project:** [name]
- **Branch / commit:** [branch and commit SHA]
- **Execution date:** [date and timezone]
- **Environment:** [verified test environment]
- **Test tools:** [tools and versions]

Summarize the verified outcome and the most important limitations. Do not use
this section to make claims that are not supported by the evidence below.

## 2. Scope and limitations

- In scope:
- Out of scope:
- Inspected areas:
- Uninspected areas:
- Assumptions:
- External services mocked or sandboxed:
- Safety limitations:

## 3. Feature inventory and traceability

- Features identified:
- Features in scope:
- Features excluded, with reasons:
- Features mapped to tests:
- Coverage matrix: `[path or link]`

## 4. UI, UX, visual, and element-level QA

- Screens discovered / in scope / inspected:
- Regions discovered / inspected:
- Rendered element instances discovered / inspected:
- Interactive element instances discovered / individually exercised:
- States and viewport configurations tested:
- UX task flows tested:
- Stylesheet / style-rule groups inventoried:
- UI-affecting scripts / handlers inventoried and exercised:
- Screenshots, traces, visual diffs, DOM snapshots, computed-style artifacts:
- UI exclusions, blocked items, and not-inspected elements:
- UI inventory: `[path or link]`
- Interaction matrix: `[path or link]`
- Visual audit: `[path or link]`
- Style/script inventory: `[path or link]`

### UI result by dimension

| Dimension | Discovered / planned | Inspected / executed | PASS | FAIL | BLOCKED / NOT INSPECTED | Evidence |
|---|---:|---:|---:|---:|---:|---|
| Screen and region inventory | [n] | [n] | [n] | [n] | [n] | [artifact] |
| Rendered element instances | [n] | [n] | [n] | [n] | [n] | [artifact] |
| Interactive element instances | [n] | [n] | [n] | [n] | [n] | [artifact] |
| Visual state checks | [n] | [n] | [n] | [n] | [n] | [artifact] |
| Responsive viewport checks | [n] | [n] | [n] | [n] | [n] | [artifact] |
| Accessibility checks | [n] | [n] | [n] | [n] | [n] | [artifact] |
| UX task flows | [n] | [n] | [n] | [n] | [n] | [artifact] |
| Styles / computed-style checks | [n] | [n] | [n] | [n] | [n] | [artifact] |
| UI script / runtime checks | [n] | [n] | [n] | [n] | [n] | [artifact] |
| Micro-interaction contracts and state transitions | [n] | [n] | [n] | [n] | [n] | [interaction matrix / trace] |
| Reduced-motion and input-method equivalence | [n] | [n] | [n] | [n] | [n] | [accessibility evidence] |
| Screenshot / visual regression reviews | [n] | [n] | [n] | [n] | [n] | [artifact] |

Do not state "all UI tested" unless the relevant inventory is complete for the
declared scope and every required instance/state has an evidence-backed result.
Sampling must be labeled as sampling. Automated scans do not replace visual or
manual review.

## 5. Execution summary

| Measure | Actual result | Evidence |
|---|---:|---|
| Test cases discovered | [count] | [runner output] |
| Test cases executed | [count] | [runner output] |
| Passed | [count] | [runner output] |
| Failed | [count] | [runner output] |
| Skipped | [count] | [runner output] |
| Blocked | [count] | [execution record] |
| Flaky | [count] | [rerun evidence] |
| Not run | [count] | [plan / runner output] |

## 6. Coverage metrics

| Metric | Numerator | Denominator | Result | Scope / exclusions |
|---|---:|---:|---:|---|
| Feature mapping coverage | [count] | [count] | [calculated result] | [definition] |
| Feature pass rate | [count] | [count] | [calculated result] | [definition] |
| Test execution rate | [count] | [count] | [calculated result] | [definition] |
| Code coverage | [tool result] | [tool scope] | [measured result] | [tool and configuration] |

Do not fill a metric when no trustworthy measurement exists. State `Not
measured` and explain why.

## 7. Commands and evidence

| Command | Exit code | Duration | Result / artifact |
|---|---:|---:|---|
| `[exact command]` | [code] | [duration] | `[actual summary or artifact path]` |

Include only commands that were actually executed. Attach or link complete
reports where available. Redact secrets and personal data.

## 8. Findings

| ID | Severity | Feature / module | Evidence | Root cause | Impact | Remediation | Status |
|---|---|---|---|---|---|---|---|
| BUG-001 | [Critical/High/Medium/Low/Informational] | [area] | [log, test, or reproduction] | [confirmed / suspected cause] | [impact] | [action] | [Open/Fixed/Blocked] |

## 9. Changes made

- Product code changed:
- Test code changed:
- Configuration changed:
- Documentation or artifacts added:
- Reason for each material change:

## 10. Regression verification

- Previously failing tests rerun:
- Related tests run:
- Full relevant suite run:
- Remaining regression risks:

## 11. Conclusion

State what the evidence supports, what remains unresolved, and why the overall
result is `PASS`, `PASS WITH LIMITATIONS`, `FAIL`, or `BLOCKED`. Do not claim the
application is defect-free or secure solely because the listed tests passed.
