# Windows Registry Run Keys Persistence Detection Validation

## 1. Overview

This project implements a detection rule for modifications to Windows Registry Run and RunOnce locations, which may be abused to establish persistence.

- **Detection Name:** Windows Registry Run Keys Persistence
- **Detection Platform:** Sysmon
- **Event ID:** 13 - Registry value set
- **MITRE ATT&CK:** T1547.001 - Registry Run Keys / Startup Folder
- **Severity:** Medium
- **Rule Status:** Experimental

## 2. Detection Objective

Identify modifications to the following Windows Registry locations:

- `HKCU\Software\Microsoft\Windows\CurrentVersion\Run`
- `HKCU\Software\Microsoft\Windows\CurrentVersion\RunOnce`
- `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\Run`
- `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\RunOnce`

These locations can be abused to configure applications or commands to execute automatically during user logon or system startup.

## 3. Telemetry Source

The detection uses Sysmon Event ID 13 (Registry value set).

Relevant field:

- **TargetObject:** Identifies the registry value being modified.

The Sigma rule uses the Windows `registry_set` log source.

## 4. Detection Implementation

- Sigma: `sigma/windows/win_registry_run_key_persistence.yml`
- Python test script: `scripts/test_registry_run_key_sigma.py`
- Synthetic dataset: `datasets/registry_run_key_test_events.json`
- Splunk query: `queries/splunk/win_registry_run_key_persistence.spl`

## 5. Synthetic Test Methodology

Eight synthetic events were created to test the detection logic.

| Test ID | Scenario | Expected Result |
|---|---|---|
| R01 | HKCU Run modification | Match |
| R02 | HKCU RunOnce modification | Match |
| R03 | HKLM Run modification | Match |
| R04 | HKLM RunOnce modification | Match |
| R05 | Ordinary registry modification | No match |
| R06 | Explorer registry modification | No match |
| R07 | Services registry modification | No match |
| R08 | Unrelated Event ID 12 | No match |

### Python Test Results

**Result: 8/8 tests passed**

All four positive test cases matched the expected detection logic. All four negative test cases were correctly rejected.

Note: These tests simulate the detection logic using synthetic JSON events. They are not a full Sigma engine execution or live endpoint detection test.

## 6. Sigma Validation

Sigma CLI validation completed successfully:

- Parsing errors: 0
- Condition errors: 0
- Validation issues: 0

The rule was also converted to Splunk search syntax using the Sysmon processing pipeline.

## 7. Splunk Integration

Generated search fragment:

```spl
EventID=13 TargetObject IN ("*\\Software\\Microsoft\\Windows\\CurrentVersion\\Run\\*", "*\\Software\\Microsoft\\Windows\\CurrentVersion\\RunOnce\\*")
```

The generated query is a search fragment. An appropriate index, sourcetype, and field mapping must be configured for the target Splunk environment.

Live Splunk execution has not been performed.

## 8. False Positives

Potential legitimate activity includes:

- Software installation and updates.
- Approved application startup configuration changes.
- Legitimate applications modifying their own startup entries.

Analysts should validate the registry value, associated executable, signer, process lineage, user context, and change authorization before determining whether activity is malicious.

## 9. Limitations

- Testing used synthetic JSON events.
- Live Run and RunOnce persistence detection has not been validated on an endpoint.
- Live Splunk execution has not been performed.
- The rule identifies registry modifications but does not independently establish malicious intent.
- Additional tuning may be required to reduce false positives in production environments.

## 10. Security and Data Handling

The public test dataset contains synthetic registry paths and a redacted SID placeholder.

No raw endpoint logs, personal usernames, hostnames, credentials, client information, or private machine identifiers are included in this report.

## 11. Conclusion

The Windows Registry Run Keys Persistence detection rule passed eight synthetic Python test cases and Sigma CLI validation.

The implementation provides a foundation for detecting potential registry-based persistence activity. Further validation using controlled endpoint telemetry and a live SIEM environment is required before production deployment.