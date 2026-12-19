
# Windows Scheduled Task Creation Detection Validation

## 1. Overview

This project implements a detection rule for Windows scheduled task creation using Windows Security Event ID 4698.

- **Detection Name:** Windows Scheduled Task Creation
- **Detection Platform:** Windows Security
- **Event ID:** 4698
- **MITRE ATT&CK:** T1053.005 - Scheduled Task/Job: Scheduled Task
- **Severity:** Low
- **Rule Status:** Experimental

## 2. Detection Objective

Identify the creation of scheduled tasks that could potentially be abused for persistence or automated execution.

## 3. Telemetry Source

The detection uses Windows Security Event ID 4698.

- **Provider:** Microsoft-Windows-Security-Auditing
- **Log:** Security
- **Event ID:** 4698 - A scheduled task was created.

A controlled, benign scheduled task was created in a local lab environment. Event ID 4698 was successfully observed in the Windows Security log.

The temporary test task was subsequently removed.

## 4. Detection Implementation

- Sigma rule: `sigma/windows/win_scheduled_task_creation.yml`
- Python test script: `scripts/test_scheduled_task_sigma.py`
- Synthetic dataset: `datasets/scheduled_task_test_events.json`
- Splunk query: `queries/splunk/win_scheduled_task_creation.spl`

## 5. Synthetic Test Methodology

Eight synthetic events were created to test the Event ID filtering logic.

| Test ID | Scenario | Expected Result |
|---|---|---|
| ST01 | Scheduled task creation | Match |
| ST02 | Another scheduled task creation | Match |
| ST03 | Administrator scheduled task creation | Match |
| ST04 | Software installer scheduled task creation | Match |
| ST05 | Scheduled task deletion | No match |
| ST06 | Scheduled task update | No match |
| ST07 | Process creation | No match |
| ST08 | Unrelated Security event | No match |

### Python Test Results

**Result: 8/8 tests passed**

All four positive test cases and four negative test cases matched the expected Event ID filtering logic.

Note: These tests simulate the rule's Event ID condition using synthetic JSON data. They are not full Sigma engine execution or live SIEM tests.

## 6. Sigma Validation

Sigma CLI validation completed successfully:

- Parsing errors: 0
- Condition errors: 0
- Validation issues: 0

## 7. Splunk Integration

The Sigma rule was converted using the `splunk_windows` processing pipeline.

Generated search:

```spl
source="WinEventLog:Security" EventCode=4698
```

A Splunk search query was prepared in:

`queries/splunk/win_scheduled_task_creation.spl`

The query assumes the Windows Security events are ingested with the specified source and field names.

Live Splunk execution has not been performed.

## 8. False Positives

Potential legitimate activity includes:

- Software installation and updates.
- Scheduled tasks created by Windows components.
- Approved administrative automation.
- Legitimate application maintenance tasks.

Analysts should review the task name, task definition, executable path, command arguments, creator account, process context, and authorization before determining whether activity is malicious.

## 9. Limitations

- The Python tests use synthetic JSON events.
- The live endpoint test confirmed Event ID 4698 generation but did not validate malicious behavior.
- Live Splunk execution has not been performed.
- Event ID 4698 alone does not establish malicious intent.
- Additional tuning and contextual analysis are required for production use.

## 10. Security and Data Handling

Only synthetic test events are included in the public dataset.

No raw Windows Security logs, personal usernames, hostnames, SIDs, credentials, client information, or private machine identifiers are included in this report.

## 11. Conclusion

The Windows Scheduled Task Creation detection rule passed Sigma CLI validation and eight synthetic Python test cases.

A controlled lab test also confirmed that Windows Security Event ID 4698 was generated when a scheduled task was created.

The implementation provides a foundation for identifying scheduled task creation activity. Further validation with a live SIEM and contextual investigation is required before production deployment.
