# Windows Investigation: Repeated PowerShell Execution

## 1. Investigation Overview

| Field | Details |
|---|---|
| Investigation Name | Repeated PowerShell Execution |
| Telemetry Source | Microsoft Sysmon |
| Event ID | 1 – Process Creation |
| Investigation Date | December 2026 |
| Hostname | WORKSTATION-01 (Anonymized) |
| Investigation Type | Endpoint Threat Hunting |

## 2. Observed Activity

Multiple PowerShell process creation events were identified in Sysmon Event ID 1.

The observed parent process was:

`asus_framework.exe`

The PowerShell process executed a WMI query to retrieve information about running Windows processes.

Similar executions were observed at approximately 30-second intervals.

## 3. Process Analysis

| Field | Observed Value |
|---|---|
| Parent Process | asus_framework.exe |
| Child Process | powershell.exe |
| User | REDACTED |
| Integrity Level | High |
| PowerShell Version | Windows PowerShell 5.1 |
| Process IDs | Redacted |

### Observed Command-Line Pattern

`powershell.exe -c gwmi win32_process -Filter ...`

The original command contained process identifiers and system-specific details. These have been omitted from this public report.

## 4. Command-Line Analysis

- `gwmi`: Alias for Get-WmiObject.
- `win32_process`: WMI class containing information about running processes.
- `ProcessId`: Used to filter selected processes.
- `select`: Selects specific process properties.
- `format-table`: Formats the output as a table.

The command appears consistent with process monitoring activity.

## 5. Parent Executable Verification

| Attribute | Result |
|---|---|
| Executable | asus_framework.exe |
| Publisher | ASUSTeK COMPUTER INC. |
| Digital Signature | Valid |
| Certificate Issuer | DigiCert Trusted G4 |
| Signature Verification | Successful |
| File Hash | Redacted |

The executable's Authenticode signature was successfully verified.

## 6. Timeline

Repeated PowerShell executions were observed at approximately 30-second intervals.

Exact timestamps have been omitted to protect endpoint activity information.

## 7. Investigation Findings

1. ASUS Armoury-related software launched Windows PowerShell.
2. PowerShell executed WMI queries to retrieve process information.
3. The parent executable had a valid ASUS digital signature.
4. Similar executions occurred at regular intervals.
5. No confirmed malicious activity was established from the examined events.

## 8. Investigation Conclusion

The observed activity is consistent with legitimate ASUS Armoury-related system monitoring.

The parent executable's digital signature was verified successfully.

Based on the available telemetry, no confirmed malicious activity was identified.

**Classification:** Likely legitimate activity – no confirmed malicious indicators.

## 9. Investigation Limitations

- A valid digital signature does not independently guarantee that a file is safe.
- The file hash was collected locally but was not checked against an external reputation source.
- The investigation covered a limited number of Sysmon events.
- The complete ASUS process execution chain was not independently verified.

## 10. Detection Engineering Learning

This investigation demonstrates practical application of:

- Sysmon Event ID 1
- Process creation analysis
- Parent-child process relationships
- PowerShell command-line investigation
- WMI activity analysis
- Authenticode signature verification
- SHA256 hash collection
- False-positive assessment
- Endpoint investigation documentation

## 11. Data Privacy

This report uses anonymized endpoint information.

Host identifiers, usernames, process GUIDs, process IDs, exact timestamps, personal file paths, and device-specific hashes have been excluded from the public report.