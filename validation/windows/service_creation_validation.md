# Windows Service Creation Detection Validation

## 1. Overview

This detection identifies newly installed Windows services using Windows System Event ID 7045.

- **MITRE ATT&CK:** T1543.003 - Windows Service
- **Tactic:** Persistence
- **Log Source:** Windows System
- **Event ID:** 7045
- **Detection Rule:** `sigma/windows/win_service_creation.yml`
- **Severity:** Low

## 2. Telemetry Observation

Windows System Event ID 7045 was observed in the local lab environment.

Event ID 7045 is generated when a new service is installed on a Windows system. The event provides service installation details that can support further investigation.

The actual endpoint event values were not included in this public report.

## 3. Sigma Rule Validation

The Sigma rule was validated using Sigma CLI.

**Result:**
- Errors: 0
- Condition errors: 0
- Issues: 0

## 4. Splunk Query Conversion

The Sigma rule was successfully converted using the `splunk_windows` processing pipeline.

Generated query:

```spl
source="WinEventLog:System" EventCode=7045
```

A Splunk search query was also prepared in:

`queries/splunk/win_service_creation.spl`

Live execution in Splunk has not been performed.

## 5. Synthetic Dataset Testing

A synthetic dataset containing 8 test cases was created:

`datasets/service_creation_test_events.json`

Test results:

| Metric | Result |
|---|---:|
| Total test cases | 8 |
| Passed | 8 |
| Failed | 0 |

The Python test script is available at:

`scripts/test_service_creation_sigma.py`

All 8 test cases passed. These tests validate the Event ID matching logic and do not represent full Sigma engine testing.

## 6. Detection Limitations

- Event ID 7045 identifies service installation but does not establish malicious intent.
- Legitimate software installations, Windows updates, and administrator activity may generate alerts.
- Additional investigation of service name, image path, service account, start type, and binary reputation may be required.
- Detection coverage depends on the availability and collection of Windows System logs.

## 7. Conclusion

The Windows Service Creation detection was successfully authored and validated using Sigma CLI, Splunk query conversion, and synthetic test cases.

The local lab environment also provided Event ID 7045 telemetry for this detection. Further testing in a live SIEM environment is required to assess operational detection performance.
